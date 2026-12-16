// Essais de la recherche des modèles déjà présents (fichiers temporaires uniquement).
// swiftc -swift-version 5 -parse-as-library Sources/Locate.swift Sources/Models.swift Tests/locate_tests.swift -o /tmp/locate_tests && /tmp/locate_tests
import Foundation
import CryptoKit

@main
struct LocateTests {
    static var failures = 0
    static func check(_ ok: Bool, _ name: String) { print((ok ? "ok    " : "ÉCHEC ") + name); if !ok { failures += 1 } }

    static func main() throws {
        let fm = FileManager.default
        // Dossier laissé au système : les essais n’effacent rien.
        let tmp = fm.temporaryDirectory.appendingPathComponent("mugg-locate-\(UUID().uuidString)").resolvingSymlinksInPath().path
        func put(_ rel: String, _ d: Data) throws -> String {
            let p = tmp + "/" + rel
            try fm.createDirectory(atPath: (p as NSString).deletingLastPathComponent, withIntermediateDirectories: true)
            try d.write(to: URL(fileURLWithPath: p)); return p
        }
        func sha256(_ d: Data) -> String { SHA256.hash(data: d).map { String(format: "%02x", $0) }.joined() }
        let big = Data(repeating: 7, count: 2 << 20), wrong = Data(repeating: 8, count: 2 << 20)
        let config = Data("hello\n".utf8)
        let files = [RepoFile(path: "model.safetensors", size: Int64(big.count), sha256: sha256(big)),
                     // « git hash-object » de « hello\n »
                     RepoFile(path: "config.json", size: 6, sha256: nil, gitSha1: "ce013625030ba8dba906f756967f9e9ca394464a")]
        let cache = HashCache()

        _ = try put("comfy/autre.safetensors", wrong)
        var plan = Locate.find(files, roots: [tmp + "/comfy"], cache: cache)
        check(plan.completeDir == nil && plan.sources.isEmpty, "même taille, contenu différent : refusé")

        let renamed = try put("comfy/sous/renomme.bin", big)
        plan = Locate.find(files, roots: [tmp + "/comfy"], cache: cache)
        check(plan.sources["model.safetensors"] == renamed && plan.completeDir == nil, "trouvé par le contenu, sous un autre nom")

        _ = try put("hf/blobs/x", big); _ = try put("hf/blobs/y", config)
        try fm.createDirectory(atPath: tmp + "/hf/snapshots/rev", withIntermediateDirectories: true)
        try fm.createSymbolicLink(atPath: tmp + "/hf/snapshots/rev/model.safetensors", withDestinationPath: tmp + "/hf/blobs/x")
        try fm.createSymbolicLink(atPath: tmp + "/hf/snapshots/rev/config.json", withDestinationPath: tmp + "/hf/blobs/y")
        plan = Locate.find(files, roots: [tmp + "/hf"], cache: cache)
        check(plan.completeDir == tmp + "/hf/snapshots/rev", "modèle complet dans un cache Hugging Face")

        let other = try put("shared/Mon-Modele/model.safetensors", wrong)
        let dest = Locate.destination(root: tmp + "/shared", name: "Mon-Modele", author: "moi", files: files, cache: cache)
        check(dest == tmp + "/shared/Mon-Modele (moi)", "dossier voisin si un fichier différent porte le même nom")
        check(!Locate.link(renamed, to: other) && fm.contents(atPath: other) == wrong, "un fichier existant n'est jamais remplacé")
        check(Locate.link(renamed, to: dest + "/model.safetensors") && Locate.matches(dest + "/model.safetensors", files[0], cache), "lien vers la copie existante")

        check(Locate.downloadDir(chosen: "", own: "~/Modèles", home: tmp + "/home") == "~/Modèles", "sans dossier partagé : celui de l'appli")
        try fm.createDirectory(atPath: tmp + "/home/Modèles IA", withIntermediateDirectories: true)
        check(Locate.downloadDir(chosen: "", own: "~/Modèles", home: tmp + "/home") == "~/Modèles IA", "dossier partagé détecté")
        check(Locate.downloadDir(chosen: tmp + "/comfy", own: "~/Modèles", home: tmp + "/home") == tmp + "/comfy", "dossier choisi prioritaire")

        check(Locate.isInside(tmp + "/shared/Mon-Modele", tmp + "/shared") && !Locate.isInside(tmp + "/shared", tmp + "/shared")
              && !Locate.isInside(tmp + "/shared/../comfy", tmp + "/shared"), "retrait limité à l'intérieur du dossier")

        print(failures == 0 ? "Tout passe." : "\(failures) échec(s)"); exit(failures == 0 ? 0 : 1)
    }
}
