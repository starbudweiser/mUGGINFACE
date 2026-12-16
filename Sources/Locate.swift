// mUGGINFACE — modèles déjà présents sur le Mac : dossiers fouillés, identification par contenu, dossier de rangement.
// Ne supprime et n'écrase jamais rien : au plus, un lien vers un fichier existant.
import Foundation
import CryptoKit

/// Empreintes déjà calculées : chemin → taille, date, valeur. Évite de relire des gigaoctets à chaque recherche.
final class HashCache: @unchecked Sendable {
    private struct Entry: Codable { var size: Int64; var date: Double; var hash: String }
    private var entries: [String: Entry] = [:]
    private let lock = NSLock()
    private let file: URL?

    init(file: URL? = nil) {
        self.file = file
        if let file, let d = try? Data(contentsOf: file), let e = try? JSONDecoder().decode([String: Entry].self, from: d) { entries = e }
    }

    func save() {
        lock.lock(); let snapshot = entries; lock.unlock()
        if let file, let d = try? JSONEncoder().encode(snapshot) { try? d.write(to: file, options: .atomic) }
    }

    /// SHA-256 (fichiers LFS) ou SHA-1 « objet git » (petits fichiers), comme publiés par le Hub.
    func hash(of url: URL, git: Bool) -> String? {
        guard let info = Locate.info(url.path) else { return nil }
        let key = (git ? "git:" : "sha:") + url.path
        lock.lock(); let known = entries[key]; lock.unlock()
        if let known, known.size == info.size, known.date == info.date { return known.hash }
        guard let h = try? FileHandle(forReadingFrom: url) else { return nil }
        defer { try? h.close() }
        let value: String
        if git {
            var hasher = Insecure.SHA1()
            hasher.update(data: Data("blob \(info.size)\0".utf8))
            while let d = try? h.read(upToCount: 8 << 20), !d.isEmpty { hasher.update(data: d) }
            value = hasher.finalize().map { String(format: "%02x", $0) }.joined()
        } else {
            var hasher = SHA256()
            while let d = try? h.read(upToCount: 8 << 20), !d.isEmpty { hasher.update(data: d) }
            value = hasher.finalize().map { String(format: "%02x", $0) }.joined()
        }
        lock.lock(); entries[key] = Entry(size: info.size, date: info.date, hash: value); lock.unlock()
        return value
    }
}

enum Locate {
    /// Noms usuels d'un dossier central de modèles, cherchés dans le dossier personnel.
    static let centralNames = ["Modèles IA", "AI Models", "Modelos IA", "Modelli IA", "Models", "AI-Models"]
    private static let skipped: Set<String> = ["node_modules", "site-packages", "venv", "__pycache__"]
    private static let maxDepth = 7
    /// Sous ce poids, un fichier isolé est retéléchargé plutôt que lié (configurations, vocabulaires).
    static let linkThreshold: Int64 = 1 << 20

    struct Plan: Equatable {
        /// Dossier contenant déjà tous les fichiers, sous les bons noms.
        var completeDir: String?
        /// Fichier attendu (chemin dans le dépôt) → fichier existant de même contenu.
        var sources: [String: String] = [:]
    }

    static func expand(_ p: String) -> String { (p as NSString).expandingTildeInPath }

    static func isDir(_ p: String) -> Bool {
        var d: ObjCBool = false
        return FileManager.default.fileExists(atPath: p, isDirectory: &d) && d.boolValue
    }

    /// Taille et date du fichier, liens suivis ; nil si absent ou si ce n'est pas un fichier.
    static func info(_ path: String) -> (size: Int64, date: Double)? {
        let real = URL(fileURLWithPath: path).resolvingSymlinksInPath().path
        guard let a = try? FileManager.default.attributesOfItem(atPath: real), (a[.type] as? FileAttributeType) == .typeRegular,
              let size = (a[.size] as? NSNumber)?.int64Value else { return nil }
        return (size, (a[.modificationDate] as? Date)?.timeIntervalSince1970 ?? 0)
    }

    /// Quelque chose occupe ce chemin (y compris un lien cassé).
    static func occupied(_ path: String) -> Bool { (try? FileManager.default.attributesOfItem(atPath: path)) != nil }

    static func centralDirs(home: String = NSHomeDirectory()) -> [String] {
        centralNames.map { (home as NSString).appendingPathComponent($0) }.filter(isDir)
    }

    /// Caches d'autres outils : on y lit, on n'y écrit jamais.
    static func toolCaches(home: String = NSHomeDirectory(), env: [String: String] = ProcessInfo.processInfo.environment) -> [String] {
        let hf = [env["HF_HUB_CACHE"], env["HUGGINGFACE_HUB_CACHE"], env["HF_HOME"].map { $0 + "/hub" }, home + "/.cache/huggingface/hub"].compactMap { $0 }
        return hf + [home + "/ComfyUI/models", home + "/Documents/ComfyUI/models", home + "/.lmstudio/models"]
    }

    /// Dossier où télécharger : choix de l'utilisateur, sinon dossier partagé détecté, sinon dossier de l'appli.
    static func downloadDir(chosen: String, own: String, home: String = NSHomeDirectory()) -> String {
        if !chosen.isEmpty, isDir(expand(chosen)) { return chosen }
        if let c = centralDirs(home: home).first { return c.hasPrefix(home + "/") ? "~" + c.dropFirst(home.count) : c }
        return own
    }

    static func unique(_ roots: [String]) -> [String] {
        var seen = Set<String>()
        return roots.filter { !$0.isEmpty }.map { URL(fileURLWithPath: expand($0)).resolvingSymlinksInPath().path }.filter { seen.insert($0).inserted }
    }

    /// Fichiers dont la taille correspond à l'un des fichiers attendus. Les dossiers liés ne sont pas suivis (boucles) ; les fichiers liés le sont.
    private static func collect(_ dir: String, sizes: Set<Int64>, depth: Int, into out: inout [Int64: [String]]) {
        guard let names = try? FileManager.default.contentsOfDirectory(atPath: dir) else { return }
        for name in names.sorted() {
            let path = (dir as NSString).appendingPathComponent(name)
            if (try? FileManager.default.attributesOfItem(atPath: path))?[.type] as? FileAttributeType == .typeDirectory {
                if depth < maxDepth, !name.hasPrefix("."), !skipped.contains(name) { collect(path, sizes: sizes, depth: depth + 1, into: &out) }
            } else if let i = info(path), sizes.contains(i.size) {
                out[i.size, default: []].append(path)
            }
        }
    }

    static func verifiable(_ f: RepoFile) -> Bool { f.sha256 != nil || f.gitSha1 != nil }

    /// Le fichier à ce chemin a exactement le contenu attendu (taille puis empreinte).
    static func matches(_ path: String, _ f: RepoFile, _ cache: HashCache) -> Bool {
        guard verifiable(f), info(path)?.size == f.size else { return false }
        let url = URL(fileURLWithPath: path).resolvingSymlinksInPath()
        if let sha = f.sha256 { return cache.hash(of: url, git: false) == sha.lowercased() }
        return cache.hash(of: url, git: true) == f.gitSha1?.lowercased()
    }

    /// Recherche les fichiers attendus dans les dossiers donnés (ordre = priorité).
    static func find(_ files: [RepoFile], roots: [String], cache: HashCache) -> Plan {
        var plan = Plan()
        let wanted = files.filter { verifiable($0) && $0.size > 0 }
        guard let primary = wanted.max(by: { $0.size < $1.size }) else { return plan }
        let sizes = Set(wanted.map(\.size))
        var bySize: [Int64: [String]] = [:]
        for root in unique(roots) { collect(root, sizes: sizes, depth: 0, into: &bySize) }
        // Installation complète : partir du plus gros fichier et vérifier les autres à côté.
        for c in bySize[primary.size] ?? [] where c.hasSuffix("/" + primary.path) && matches(c, primary, cache) {
            let base = String(c.dropLast(primary.path.count + 1))
            if files.allSatisfy({ matches((base as NSString).appendingPathComponent($0.path), $0, cache) }) {
                plan.completeDir = base
                return plan
            }
        }
        // Sinon, fichier par fichier, quel que soit son nom.
        for f in wanted where f.size >= linkThreshold {
            if let c = (bySize[f.size] ?? []).first(where: { matches($0, f, cache) }) { plan.sources[f.path] = c }
        }
        return plan
    }

    /// Dossier de rangement d'un modèle : un sous-dossier où aucun fichier différent ne porte déjà le nom d'un fichier attendu.
    static func destination(root: String, name: String, author: String, files: [RepoFile], cache: HashCache) -> String {
        let alt = author.isEmpty ? name : "\(name) (\(author))"
        var n = 1
        while true {
            let folder = n == 1 ? name : n == 2 ? alt : "\(alt) \(n - 1)"
            let dir = (root as NSString).appendingPathComponent(folder)
            let free = !occupied(dir) || (isDir(dir) && files.allSatisfy {
                let p = (dir as NSString).appendingPathComponent($0.path)
                return !occupied(p) || matches(p, $0, cache)
            })
            if free { return dir }
            n += 1
        }
    }

    /// Lie un fichier existant à l'emplacement voulu ; ne remplace jamais rien.
    @discardableResult
    static func link(_ source: String, to path: String) -> Bool {
        guard !occupied(path) else { return false }
        let fm = FileManager.default
        try? fm.createDirectory(atPath: (path as NSString).deletingLastPathComponent, withIntermediateDirectories: true)
        let real = URL(fileURLWithPath: source).resolvingSymlinksInPath().path
        return (try? fm.createSymbolicLink(atPath: path, withDestinationPath: real)) != nil
    }

    /// Chemin strictement à l'intérieur d'un dossier (le dossier lui-même exclu), liens des dossiers parents résolus.
    static func isInside(_ path: String, _ root: String) -> Bool {
        let u = URL(fileURLWithPath: path).standardized
        let p = u.deletingLastPathComponent().resolvingSymlinksInPath().appendingPathComponent(u.lastPathComponent).path
        return p.hasPrefix(URL(fileURLWithPath: root).resolvingSymlinksInPath().path + "/")
    }
}
