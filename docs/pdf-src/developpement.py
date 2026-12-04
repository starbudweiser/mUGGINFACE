"""mUGGINFACE, document « Développement » (FR | EN)."""
from socle_pdf import *

d = Doc("developpement", ("Document de développement", "Development document"), "cover-developpement.jpg")
d.cover(("Architecture, modules, flux de données, calculs, volet Audit, construction, signature et publication. De quoi reprendre le code ou y ajouter une fonction.",
         "Architecture, modules, data flow, calculations, the Audit pane, build, signing and release. Enough to pick up the code or add a feature."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Vue d'ensemble", "Overview"),
         ("Une appli Swift sans dépendance : tous les fichiers de Sources sont compilés d'un coup par swiftc.",
          "A Swift app with no dependency: every file in Sources is compiled in one go by swiftc."),
         "ov-vue.jpg", ("Vue d'ensemble", "Overview"))

d.add(title(("Architecture", "Architecture"), ("Les choix de départ", "The starting choices")) +
      text(["mUGGINFACE est une appli macOS native en Swift 5 et SwiftUI, pour <code>arm64-apple-macos15</code>. Elle n'a ni dépendance externe ni gestionnaire de paquets. Le réseau passe par URLSession seul, les données sont des fichiers JSON dans Application Support, les préférences sont dans UserDefaults et les jetons dans le Trousseau.",
            "Le design est le Flat Mat de Socle (<code>Theme.swift</code>), en clair sable et en sombre. Les textes existent en 4 langues, avec les mêmes clés partout."],
           ["mUGGINFACE is a native macOS app in Swift 5 and SwiftUI, for <code>arm64-apple-macos15</code>. It has no external dependency and no package manager. Networking uses URLSession alone, data lives in JSON files in Application Support, preferences in UserDefaults and tokens in the Keychain.",
            "The design is Socle's Flat Mat (<code>Theme.swift</code>), in sand light and dark. Texts exist in 4 languages, with the same keys everywhere."], tags=True) +
      cards([("Langage", "Swift 5, SwiftUI, cible <code>arm64-apple-macos15</code>.", "Language", "Swift 5, SwiftUI, target <code>arm64-apple-macos15</code>."),
             ("Compilation", "Un seul appel à swiftc pour tout <code>Sources/</code>.", "Build", "A single swiftc call for all of <code>Sources/</code>."),
             ("Stockage", "JSON dans Application Support, UserDefaults, Trousseau.", "Storage", "JSON in Application Support, UserDefaults, Keychain."),
             ("Réseau", "URLSession seul, aucune dépendance.", "Network", "URLSession only, no dependency.")]),
      ("Vue d'ensemble", "Overview"))

d.add(title(("Architecture", "Architecture"), ("Les fichiers et leur rôle", "The files and what they do")) +
      table((["Fichier", "Rôle"], ["File", "Role"]),
            [(["App.swift", "Point d'entrée, icône de barre de menus (menu ouvert à la main sous l'icône), fenêtre, volets"], ["App.swift", "Entry point, menu bar icon (menu opened by hand under the icon), window, panes"]),
             (["AppModel.swift", "Préférences, catalogue, favoris, événements, scan, classement, notifications"], ["AppModel.swift", "Preferences, catalogue, favorites, events, scan, ranking, notifications"]),
             (["Models.swift", "Model, Variant, FitResult, Scoring, WatchEvent, HardwareInfo"], ["Models.swift", "Model, Variant, FitResult, Scoring, WatchEvent, HardwareInfo"]),
             (["Hub.swift", "Client de l'API Hugging Face : listes, fichiers, fiche, benchmarks publiés"], ["Hub.swift", "Hugging Face API client: lists, files, model card, published benchmarks"]),
             (["Hardware.swift", "Puce, mémoire, disque libre, débit mémoire estimé, Trousseau"], ["Hardware.swift", "Chip, memory, free disk, estimated memory bandwidth, Keychain"]),
             (["Downloads.swift", "File, pause et reprise, SHA-256, jeton jamais envoyé hors du Hub"], ["Downloads.swift", "Queue, pause and resume, SHA-256, token never sent outside the Hub"]),
             (["Agent.swift · AuditAgent.swift", "Discussion, invites d'installation et de test, analyse, plan, sauvegarde, retour arrière"], ["Agent.swift · AuditAgent.swift", "Chat, install and test prompts, analysis, plan, backup, rollback"]),
             (["Audit.swift", "InstalledScanner, AuditEntry, AuditSnapshot, AuditStore"], ["Audit.swift", "InstalledScanner, AuditEntry, AuditSnapshot, AuditStore"]),
             (["Vues et thème", "ContentView, RecoViews, OtherViews, SettingsView, AuditView, About, Theme, WindowSable, WindowPresent"], ["Views and theme", "ContentView, RecoViews, OtherViews, SettingsView, AuditView, About, Theme, WindowSable, WindowPresent"]),
             (["Updater.swift", "Mise à jour automatique depuis les releases GitHub (signature Developer ID vérifiée)"], ["Updater.swift", "Automatic update from GitHub releases (Developer ID signature checked)"])]),
      ("Vue d'ensemble", "Overview"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Données et flux", "Data and flow"),
         ("Un catalogue local, mis à jour chaque jour par un scan des domaines que vous suivez.",
          "A local catalogue, refreshed every day by a scan of the domains you follow."),
         "ov-donnees.jpg", ("Données", "Data"), right=True)

d.add(title(("Données", "Data"), ("Ce qui est stocké, comment ça circule", "What is stored, how it flows")) +
      h3(("Modèle de données", "Data model")) +
      bi2("<pre>Model { id, domains[], downloads, likes, trending, lastModified,\n  created, tags[], gated, paramsB?, license?, weightsGB?, realGB?,\n  format (mlx|gguf|safetensors), bits }\nRow { model, fit: FitResult{level, ramGB?, tokensPerSec?}, score }\ncatalog.json { models, firstSeen, favorites, events[], lastScan, snapshot }\naudit.json { history[ AuditSnapshot ] }\ndownloads.json [ DownloadItem ]</pre>",
          "<pre>Model { id, domains[], downloads, likes, trending, lastModified,\n  created, tags[], gated, paramsB?, license?, weightsGB?, realGB?,\n  format (mlx|gguf|safetensors), bits }\nRow { model, fit: FitResult{level, ramGB?, tokensPerSec?}, score }\ncatalog.json { models, firstSeen, favorites, events[], lastScan, snapshot }\naudit.json { history[ AuditSnapshot ] }\ndownloads.json [ DownloadItem ]</pre>") +
      h3(("Réseau", "Network")) +
      text(["Liste : <code>GET /api/models?pipeline_tag=…&amp;sort=trendingScore|downloads&amp;limit=40</code>. Fiche : <code>/api/models/{id}</code> avec <code>evalResults</code>. Fichiers : <code>/tree/main?recursive=true</code>. Le User-Agent est générique et aucune donnée personnelle ne part. Le jeton du Trousseau est envoyé en Bearer au Hub seulement.",
            ],
           ["List: <code>GET /api/models?pipeline_tag=…&amp;sort=trendingScore|downloads&amp;limit=40</code>. Card: <code>/api/models/{id}</code> with <code>evalResults</code>. Files: <code>/tree/main?recursive=true</code>. The User-Agent is generic and no personal data leaves the Mac. The Keychain token is sent as a Bearer to the Hub only."]),
      ("Données", "Data"))

d.add(title(("Données", "Data"), ("Flux d'un scan", "Flow of a scan")) +
      steps([("Au lancement : détection du matériel, lecture de <code>catalog.json</code> (affichage immédiat), minuterie de 10 minutes.", "At launch: hardware detection, reading <code>catalog.json</code> (shown at once), 10-minute timer."),
             ("Scan : pour chaque domaine, 40 modèles en tendance et 40 les plus téléchargés, fusionnés dans le catalogue.", "Scan: for each domain, the 40 trending and the 40 most downloaded models, merged into the catalogue."),
             ("Le top 10 de chaque domaine est comparé à l'instantané précédent. Il en sort des événements Nouveau, Entre, Monte ou Retiré, puis une notification.", "Each domain's top 10 is compared with the previous snapshot. That gives New, Enters, Rises or Removed events, then a notification."),
             ("Les poids réels sont lus sur les fichiers des dépôts (150 modèles au plus, 4 requêtes en parallèle). Si l'audit automatique est actif, il suit.", "Real weights are read from the repositories' files (150 models at most, 4 requests in parallel). If automatic audit is on, it follows.")]) ,
      ("Données", "Data"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Les calculs", "The calculations"),
         ("Poids, mémoire, adéquation, performance et score : toutes des estimations, jamais des benchmarks officiels.",
          "Weight, memory, fit, performance and score: all estimates, never official benchmarks."),
         "ov-algo.jpg", ("Calculs", "Calculations"))

d.add(title(("Scoring", "Scoring"), ("De la taille au score", "From size to score")) +
      table((["Grandeur", "Formule"], ["Quantity", "Formula"]),
            [(["Poids", "paramètres × bits ÷ 8 × 1,05. Les paramètres viennent du nom du dépôt, sinon des métadonnées safetensors ou GGUF. Remplacé par la taille réelle des fichiers (<code>realGB</code>) dès qu'elle est lue."],
              ["Weight", "parameters × bits ÷ 8 × 1.05. Parameters come from the repository name, otherwise from safetensors or GGUF metadata. Replaced by the real file size (<code>realGB</code>) once it is read."]),
             (["RAM nécessaire", "poids × 1,10 + 1,5 Go"], ["RAM needed", "weight × 1.10 + 1.5 GB"]),
             (["Mémoire utilisable", "mémoire totale moins la réserve système (16 Go par défaut)"], ["Usable memory", "total memory minus the system reserve (16 GB by default)"]),
             (["Adéquation", "RAM ≤ 60 % de la mémoire utilisable : Fluide ; ≤ 85 % : Compatible ; ≤ 100 % : Limite ; au-delà : Trop lourd"], ["Fit", "RAM ≤ 60% of usable memory: Smooth; ≤ 85%: Compatible; ≤ 100%: Borderline; above: Too heavy"]),
             (["Débit (texte)", "min(400, bande passante × 0,7 ÷ poids), en jetons par seconde"], ["Speed (text)", "min(400, bandwidth × 0.7 ÷ weight), in tokens per second"]),
             (["Performance", "10 × (0,30 taille + 0,28 j'aime + 0,22 téléchargements + 0,10 tendance + 0,10 fraîcheur). Chaque terme est borné à [0, 1] ; échelle logarithmique pour la taille, les j'aime et les téléchargements, linéaire sur 365 jours pour la fraîcheur."],
              ["Performance", "10 × (0.30 size + 0.28 likes + 0.22 downloads + 0.10 trend + 0.10 freshness). Each term is clamped to [0, 1]; logarithmic scale for size, likes and downloads, linear over 365 days for freshness."]),
             (["Score", "0,62 × performance + 0,38 × légèreté, où légèreté = 1 − RAM ÷ mémoire utilisable"], ["Score", "0.62 × performance + 0.38 × lightness, where lightness = 1 − RAM ÷ usable memory"])]) +
      note(("Ces scores orientent le choix, ils ne le prouvent pas. L'appli le répète sous la liste : « Score estimé ».",
            "These scores guide a choice; they do not prove it. The app says so under the list: “Estimated score”.")),
      ("Calculs", "Calculations"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Le volet Audit", "The Audit pane"),
         ("Comparer ce qui est installé sur ce Mac aux meilleurs candidats du catalogue, jour après jour.",
          "Compare what is installed on this Mac with the best catalogue candidates, day after day."),
         "ov-audit.jpg", ("Audit", "Audit"), right=True)

d.add(title(("Audit", "Audit"), ("Détecter et identifier", "Detect and identify")) +
      text(["<b>Détection</b> (<code>InstalledScanner.scan</code>, hors du thread principal) : cinq sources.",
            ],
           ["<b>Detection</b> (<code>InstalledScanner.scan</code>, off the main thread): five sources."]) +
      table((["Source", "Chemin", "Identifiant"], ["Source", "Path", "Identifier"]),
            [(["Cache Hugging Face", "<code>$HUGGINGFACE_HUB_CACHE</code>, <code>$HF_HOME/hub</code>, <code>~/.cache/huggingface/hub</code>", "A/B"], ["Hugging Face cache", "<code>$HUGGINGFACE_HUB_CACHE</code>, <code>$HF_HOME/hub</code>, <code>~/.cache/huggingface/hub</code>", "A/B"]),
             (["Application", "dossier des modèles, un sous-dossier par modèle", "identifiant du téléchargement terminé, sinon nom du dossier"], ["App", "models folder, one subfolder per model", "ID of the finished download, else folder name"]),
             (["LM Studio", "<code>~/.lmstudio/models</code>", "éditeur/dépôt"], ["LM Studio", "<code>~/.lmstudio/models</code>", "publisher/repo"]),
             (["Ollama", "<code>~/.ollama/models/manifests</code> (somme des couches)", "nom:étiquette"], ["Ollama", "<code>~/.ollama/models/manifests</code> (sum of layers)", "name:tag"]),
             (["Dossiers ajoutés", "un sous-dossier = un modèle", "nom du dossier"], ["Added folders", "one subfolder = one model", "folder name"])]) +
      note(("Piège rencontré : dans le cache du Hub, les fichiers de <code>snapshots/</code> sont des liens vers un dossier <code>blobs/</code> partagé. Mesurer le dossier du modèle donne presque zéro. <code>linkedSize</code> suit chaque lien et écarte les doublons.",
            "A trap we hit: in the Hub cache, the files under <code>snapshots/</code> are links to a shared <code>blobs/</code> folder, so measuring the model folder gives almost zero. <code>linkedSize</code> follows each link and drops duplicates.")) ,
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Identifier et comparer", "Identify and compare")) +
      h3(("Identification et domaine", "Identification and domain")) +
      bullets([("<code>AuditStore.match</code> essaie l'identifiant exact, puis sans tenir compte de la casse, puis le même nom de base (suffixes de quantification retirés), en gardant le plus aimé.", "<code>AuditStore.match</code> tries the exact ID, then ignoring case, then the same base name (quantization suffixes removed), keeping the most liked."),
               ("Si l'identifiant ressemble à un dépôt, <code>Hub.info</code> donne le domaine, les métadonnées et les benchmarks (une requête, mise en cache). Sinon le domaine est deviné d'après le nom, ou le modèle est « Hors catalogue ».", "If the ID looks like a repository, <code>Hub.info</code> gives the domain, metadata and benchmarks (one request, cached). Otherwise the domain is guessed from the name, or the model is “Not in catalogue”.")]),
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Verdict, indice, interface", "Verdict, index, interface")) +
      h3(("Candidat et verdict", "Candidate and verdict")) +
      text(["Les candidats sont les lignes du domaine, sans filtre de l'utilisateur, avec ces règles : adéquation différente de Trop lourd, ni le même modèle ni la même famille, aucun mot parasite (uncensored, abliterated, jailbreak…), au moins 100 j'aime, même tâche, et pas de sous-tâche voisine (diarisation, segmentation, VAD…) absente du modèle installé.",
            "Le meilleur est celui de performance maximale. Le gain est <code>perf(meilleur) ÷ perf(installé) − 1</code>. À partir de 0,15 le verdict est Mieux disponible, sinon À jour ; Hors catalogue s'il n'y a pas de données. Pour les benchmarks, <code>commonEval</code> prend le premier couple (jeu de données, tâche) présent dans les deux fiches et affiche les valeurs côte à côte, sans juger le sens (le taux d'erreur de mots baisse en s'améliorant)."],
           ["Candidates are the domain's rows, without the user's filters, with these rules: fit other than Too heavy, not the same model or family, no noise word (uncensored, abliterated, jailbreak…), at least 100 likes, same task, and no neighbouring sub-task (diarization, segmentation, VAD…) missing from the installed model.",
            "The best is the one with the highest performance. Gain is <code>perf(best) ÷ perf(installed) − 1</code>. From 0.15 the verdict is Better available, otherwise Up to date; Not in catalogue when there is no data. For benchmarks, <code>commonEval</code> takes the first (dataset, task) pair present in both cards and shows the values side by side without judging direction (word error rate falls as models improve)."]) ,
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Indice et instantanés", "Index and snapshots")) +
      text(["L'indice est la moyenne, sur les modèles connus, de <code>min(1, perf ÷ max(perf, perf du candidat)) × 100</code>. Un instantané par jour : le dernier remplace le précédent, 120 sont gardés. Le déclencheur est le bouton, l'ouverture du volet si la liste est vide, ou la fin d'un scan quand l'audit automatique est actif et que le dernier a plus de 20 heures."],
           ["The index is the mean, over known models, of <code>min(1, perf ÷ max(perf, candidate perf)) × 100</code>. One snapshot per day: the last replaces the previous one, 120 are kept. It runs from the button, when the pane opens with an empty list, or at the end of a scan when automatic audit is on and the last one is over 20 hours old."]) +
      shot("audit", ("Le volet Audit : trois cartes de résumé, évolution, une carte par domaine.", "The Audit pane: three summary cards, evolution, one card per domain."), width="112mm"),
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Analyse et mise à jour assistées", "Assisted analysis and update")) +
      text(["<code>AuditAgentStore</code> pilote l'agent par <code>AgentBridge.run</code>, étendu avec des règles d'autorisation, des dossiers autorisés (<code>--add-dir</code>) et un délai maximal qui arrête un agent bloqué."],
           ["<code>AuditAgentStore</code> drives the agent through <code>AgentBridge.run</code>, extended with permission rules, allowed folders (<code>--add-dir</code>) and a timeout that stops a stuck agent."]) +
      table((["Étape", "Ce qui se passe"], ["Step", "What happens"]),
            [(["Analyse", "Invite en anglais avec les données de l'audit, sans donnée personnelle. Réponse dans la langue de l'appli, gardée dans <code>audit-agent.json</code>. Pas d'outils, délai de 5 minutes."], ["Analysis", "English prompt with the audit data, no personal data. Reply in the app's language, kept in <code>audit-agent.json</code>. No tools, 5-minute limit."]),
             (["Plan", "Remplacements cochés, fichiers d'instructions et règles imposées. Le texte reste modifiable. Pas d'outils."], ["Plan", "Ticked replacements, instruction files and imposed rules. The text stays editable. No tools."]),
             (["Sauvegarde", "Chaque fichier ou dossier d'instructions et le journal <code>WORKFLOW-EVOLUTION.md</code> sont copiés dans <code>plans/&lt;id&gt;/backup</code>. Un fichier absent est noté, pour être retiré au retour."], ["Backup", "Each instruction file or folder and the <code>WORKFLOW-EVOLUTION.md</code> journal are copied to <code>plans/&lt;id&gt;/backup</code>. A missing file is noted, to be removed on rollback."]),
             (["Exécution", "L'agent reçoit des règles <code>Edit(//chemin)</code> pour les seuls fichiers autorisés, avec 45 minutes au plus. Statut Exécuté ou Échec ; les téléchargements sont lus dans <code>journal.json</code>."], ["Execution", "The agent gets <code>Edit(//path)</code> rules for the allowed files only, with 45 minutes at most. Status Executed or Failed; downloads are read from <code>journal.json</code>."]),
             (["Retour", "Chaque sauvegarde est restaurée (le fichier courant part dans <code>replaced/</code>), ce que le plan a créé est retiré, les téléchargements du journal vont à la corbeille."], ["Rollback", "Each backup is restored (the current file goes to <code>replaced/</code>), what the plan created is removed, the journal's downloads go to the Trash."])]) ,
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Garde-fous", "Safeguards")) +
      note(("Le journal écrit par l'agent n'est pas fiable. L'appli ne l'utilise que pour des chemins situés dans des racines autorisées (dossier des modèles, cache du Hub, dossiers analysés), et jamais pour supprimer définitivement : seulement la corbeille.",
            "The journal the agent writes is untrusted. The app only uses it for paths inside allowed roots (models folder, Hub cache, analysed folders), and never to delete for good: Trash only.")) +
      h3(("Règles imposées à l'agent", "Rules imposed on the agent")) +
      bullets([("Ne faire que le plan, et ne jamais supprimer ni écraser un modèle existant : les nouveaux s'installent à côté.", "Do only the plan, and never delete or overwrite an existing model: new ones are installed beside it."),
               ("Tester avant de changer une référence, et noter chaque téléchargement dans <code>journal.json</code>.", "Test before changing a reference, and note every download in <code>journal.json</code>."),
               ("Ajouter une entrée datée à <code>WORKFLOW-EVOLUTION.md</code> : ce qui change, ancien vers nouveau, retour arrière.", "Add a dated entry to <code>WORKFLOW-EVOLUTION.md</code>: what changes, old to new, how to go back.")]) +
      text(["Pièges rencontrés : Claude Code refuse la règle <code>Write(...)</code> (<code>Edit</code> couvre toute écriture) ; les chemins absolus des règles commencent par <code>//</code> ; un agent sans délai maximal peut bloquer l'interface. Un essai complet a été fait avec un agent réel, des dossiers temporaires et un bundle séparé : exécution, fichier modifié, journal créé, retour arrière entier."],
           ["Traps we hit: Claude Code rejects a <code>Write(...)</code> rule (<code>Edit</code> covers every file write); absolute paths in rules start with <code>//</code>; an agent with no time limit can freeze the interface. A full test ran with a real agent, temporary folders and a separate bundle: execution, a file changed, a journal created, a complete rollback."]),
      ("Audit", "Audit"))

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.opener("5", ("Construire et publier", "Build and release"),
         ("Une version de développement pour tester, la version locale pour contrôler, la notarisation seulement sur demande.",
          "A development copy to test, the local copy to check, notarization only on request."),
         "ov-livraison.jpg", ("Livraison", "Release"))

d.add(title(("Livraison", "Release")  , ("De la compilation à la publication", "From build to release")) +
      h3(("Langues", "Languages")) +
      text(["Une table par langue dans <code>L10n.swift</code>, fusionnée avec <code>auditFr/En/Es/It</code> (<code>L.tables</code>). <code>L.t(clé, arguments…)</code> retombe sur l'anglais, puis sur la clé. Toute nouvelle chaîne s'ajoute dans les 4 langues, avec les mêmes clés."],
           ["One table per language in <code>L10n.swift</code>, merged with <code>auditFr/En/Es/It</code> (<code>L.tables</code>). <code>L.t(key, arguments…)</code> falls back to English, then to the key. Every new string goes into all 4 languages, with the same keys."]) +
      h3(("Compiler et signer", "Build and sign")) +
      bi2("<pre>cd mUGGINFACE\nDEV=1 NO_OPEN=1 ./build_app.sh   # « mUGGINFACE dev.app », fr.stephan.mugginface.dev\n./build_app.sh                   # version installée, signature locale stable\nopen -g -j \"mUGGINFACE dev.app\"   # lancement sans prendre le focus</pre>",
          "<pre>cd mUGGINFACE\nDEV=1 NO_OPEN=1 ./build_app.sh   # “mUGGINFACE dev.app”, fr.stephan.mugginface.dev\n./build_app.sh                   # installed copy, stable local signature\nopen -g -j \"mUGGINFACE dev.app\"   # launch without taking focus</pre>") +
      text(["Le script compile <code>Sources/*.swift</code> avec <code>-O -swift-version 5 -parse-as-library</code>, copie l'icône et les <code>InfoPlist.strings</code> des 4 langues, puis signe avec <code>DEV/_TOOLS/sign_app.sh</code>. Les données de la version de développement sont séparées : le dossier d'Application Support porte son identifiant."],
           ["The script compiles <code>Sources/*.swift</code> with <code>-O -swift-version 5 -parse-as-library</code>, copies the icon and the 4 languages' <code>InfoPlist.strings</code>, then signs with <code>DEV/_TOOLS/sign_app.sh</code>. The development copy's data is separate: its Application Support folder carries its identifier."]) ,
      ("Livraison", "Release"))

d.add(title(("Livraison", "Release"), ("Marche à suivre", "Workflow")) +
      steps([("Modifier, compiler en développement, tester (lancement en arrière-plan, captures par <code>screencapture -l</code>).", "Edit, build the development copy, test (background launch, captures with <code>screencapture -l</code>)."),
             ("Mettre à jour la version installée avec <code>./build_app.sh</code>, puis quitter (⌘Q) et relancer pour voir la nouvelle version.", "Update the installed copy with <code>./build_app.sh</code>, then quit (⌘Q) and relaunch to see the new version."),
             ("Sur demande « compile, notarise et pousse » : tests, <code>release.sh</code> (notarisation par <code>DEV/_TOOLS/notarize_app.sh</code>), commit et push sur <code>main</code>.", "On request (“compile, notarize and push”): tests, <code>release.sh</code> (notarization through <code>DEV/_TOOLS/notarize_app.sh</code>), commit and push to <code>main</code>.")]),
      ("Livraison", "Release"))

d.add(title(("Évolution", "Next steps"), ("Ajouter une fonction, et la suite", "Adding a feature, and what comes next")) +
      h3(("Liste de contrôle", "Checklist")) +
      bullets([("Maquette dans le design de l'appli (voir le document de maquettage), validée avant le code.", "Mockup in the app's design (see the mockup document), approved before the code."),
               ("Textes dans les 4 langues, aucune chaîne visible écrite en dur.", "Texts in the 4 languages, no visible string hard-coded."),
               ("Alignements vérifiés en clair et en sombre : cartes de même largeur, colonnes fixes.", "Alignment checked in light and dark: cards of equal width, fixed columns."),
               ("Aucune donnée personnelle dans les requêtes. Dans l'interface, le nom de l'appli garde son « m » coloré, sauf dans un menu déroulant.", "No personal data in requests. In the interface, the app name keeps its coloured “m”, except in a drop-down menu."),
               ("Test en développement en arrière-plan, puis version installée ; notarisation et publication seulement sur demande.", "Test the development copy in the background, then the installed copy; notarization and release only on request.")]) ,
      ("Évolution", "Next steps"))

d.add(title(("Évolution", "Next steps"), ("Pistes et licence", "Ideas and license")) +
      h3(("Pistes", "Ideas")) +
      bullets([("Un banc d'essai local par domaine (vitesse mesurée, qualité sur un jeu d'exemples) pour compléter l'indice estimé.", "A local benchmark per domain (measured speed, quality on a sample set) to complete the estimated index."),
               ("D'autres classements publics (MTEB, Open ASR, Artificial Analysis) si une API stable existe.", "More public leaderboards (MTEB, Open ASR, Artificial Analysis) if a stable API exists."),
               ("Un classement moins sensible à la popularité, avec le filtre des variantes bricolées étendu à toute l'appli.", "A ranking less sensitive to popularity, with the filter for tinkered variants extended to the whole app."),
               ("Un export CSV de l'historique d'audit pour le suivre dans un tableur.", "A CSV export of the audit history to follow it in a spreadsheet.")]) +
      identity("mUGGINFACE fait partie du DESKTOP MAC TOOLKIT.", "mUGGINFACE is part of the DESKTOP MAC TOOLKIT.") +
      text(["Licence <b>MIT</b>, en l'état et sans garantie. Code : <b>github.com/starbudweiser/mUGGINFACE</b>."],
           ["<b>MIT</b> license, as is and without warranty. Code: <b>github.com/starbudweiser/mUGGINFACE</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, aucune fonction bloquée. Lien dans la fenêtre « À propos » : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no feature locked. Link in the “About” window: github.com/sponsors/starbudweiser.")),
      ("Évolution", "Next steps"))
