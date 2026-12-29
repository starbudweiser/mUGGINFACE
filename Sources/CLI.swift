// mUGGINFACE — recherche en ligne de commande, sans interface (pour les scripts et les agents).
//   mUGGINFACE --search "dereverb" [--pipeline audio-to-audio] [--limit 15]
import Foundation

@MainActor
enum CLI {
    static func runIfAsked() {
        let args = Array(CommandLine.arguments.dropFirst())
        func value(_ flag: String) -> String? {
            guard let i = args.firstIndex(of: flag), i + 1 < args.count else { return nil }
            return args[i + 1]
        }
        let query = value("--search"), pipeline = value("--pipeline")
        guard query != nil || pipeline != nil else {
            if args.contains("--search") || args.contains("--pipeline") || args.contains("--help") { usage(2) }
            return
        }
        let limit = max(1, min(50, value("--limit").flatMap(Int.init) ?? 15))
        Task {
            do {
                let models = try await Hub.search(query, pipeline: pipeline, limit: limit)
                print("modèle | Go | licence | téléchargements | j’aime | modifié")
                for m in models {
                    let gb = await (try? Hub.files(of: m.id, token: nil)).flatMap(Hub.referenceGB)
                    let size = gb.map { String(format: "%.2f", $0) } ?? "?"
                    let date = m.lastModified.map { Hub.isoPlain.string(from: $0).prefix(10) }.map(String.init) ?? "?"
                    print("\(m.id) | \(size) | \(m.license ?? "?") | \(m.downloads) | \(m.likes) | \(date)")
                }
                exit(0)
            } catch {
                FileHandle.standardError.write(Data("\(error.localizedDescription)\n".utf8))
                exit(1)
            }
        }
        dispatchMain()
    }

    private static func usage(_ code: Int32) -> Never {
        print("Usage : mUGGINFACE --search <texte> [--pipeline <étiquette>] [--limit 15]")
        exit(code)
    }
}
