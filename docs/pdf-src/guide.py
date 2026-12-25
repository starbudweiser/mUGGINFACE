"""mUGGINFACE, document « Guide » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-guide.jpg")
d.cover(("Installer, choisir un modèle, le télécharger, suivre les nouveautés, auditer ses modèles et travailler avec un agent.",
         "Install, choose a model, download it, follow what is new, audit your models and work with an agent."))
d.toc()

S1, S2, S3, S4, S5 = ("Démarrer", "Start"), ("Choisir", "Choose"), ("Télécharger", "Download"), ("Auditer", "Audit"), ("Régler", "Settings")

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Prise en main", "Getting started"), ("Installer l'appli et comprendre sa fenêtre.", "Install the app and get to know its window."), "gd-start.jpg", S1)

d.add(title(("Installation", "Installation"), ("Installer et lancer", "Install and launch")) +
      steps([("Télécharger la dernière version sur <b>github.com/starbudweiser/mUGGINFACE/releases</b> (macOS 15 ou plus récent, Apple Silicon).",
              "Download the latest version from <b>github.com/starbudweiser/mUGGINFACE/releases</b> (macOS 15 or later, Apple Silicon)."),
             ("Décompresser l'archive et déplacer <b>mUGGINFACE</b> dans le dossier Applications.", "Unzip the archive and move <b>mUGGINFACE</b> to the Applications folder."),
             ("Ouvrir l'appli. Au premier lancement, elle détecte le Mac et interroge Hugging Face pour les domaines Texte, Code et Voix.",
              "Open the app. On first launch it detects your Mac and queries Hugging Face for the Text, Code and Voice domains."),
             ("Cocher d'autres domaines en haut de Recommandations : un domaine encore vide est aussitôt chargé.",
              "Tick other domains at the top of Recommendations: an empty domain is loaded right away.")]) +
      note(("Aucun compte n'est nécessaire. Un jeton Hugging Face n'est utile que pour les modèles à accès restreint.",
            "No account is needed. A Hugging Face token is only useful for restricted models.")) +
      h3(("La barre de menus", "The menu bar")) +
      text(["L'icône « m » affiche la progression d'un téléchargement ou le nombre de nouveautés. Son menu propose Ouvrir, Actualiser maintenant, Réglages, À propos et Quitter. Fermer la fenêtre ne quitte pas l'appli."],
           ["The “m” icon shows a download's progress or the number of unread updates. Its menu offers Open, Refresh now, Settings, About and Quit. Closing the window does not quit the app."]),
      S1)

d.add(title(("La fenêtre", "The window"), ("Les huit volets", "The eight panes")) +
      shot("reco", ("La barre latérale à gauche, l'état de la veille et « Actualiser » en haut.", "The sidebar on the left, the watch status and “Refresh” at the top.")) +
      table((["Volet", "À quoi il sert"], ["Pane", "What it is for"]),
            [(["Recommandations", "liste classée et fiches"], ["Recommendations", "ranked list and model pages"]),
             (["Favoris · Veille", "modèles suivis, changements du top 10"], ["Favorites · Watch", "followed models, top 10 changes"]),
             (["Audit · Téléchargements", "vos modèles installés, la file"], ["Audit · Downloads", "your installed models, the queue"]),
             (["Agent IA · Mon matériel · Réglages", "discussion, mémoire, préférences"], ["AI agent · My hardware · Settings", "chat, memory, preferences"])]),
      S1)

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Choisir un modèle", "Choosing a model"), ("Filtrer, lire le score, ouvrir la fiche.", "Filter, read the score, open the page."), "gd-choose.jpg", S2, right=True)

d.add(title(("Recommandations", "Recommendations"), ("Filtrer et trier", "Filter and sort")) +
      bullets([("<b>Rechercher</b> par nom de modèle.", "<b>Search</b> by model name."),
               ("<b>Poids</b> : 5, 10, 20 (par défaut), 40, 80 Go ou sans limite.", "<b>Size</b>: 5, 10, 20 (default), 40, 80 GB or no limit."),
               ("<b>Licences</b> : toutes, ou libres seulement.", "<b>Licenses</b>: all, or open ones only."),
               ("<b>Formats</b> : MLX, GGUF, safetensors.", "<b>Formats</b>: MLX, GGUF, safetensors."),
               ("<b>Tri</b> : meilleur compromis, performance, légèreté, plus récents, popularité.", "<b>Sort</b>: best trade-off, performance, lightness, newest, popularity.")]) +
      h3(("L'adéquation", "The fit")) +
      table((["Mention", "Mémoire nécessaire / mémoire utilisable"], ["Label", "Memory needed / usable memory"]),
            [(["Fluide", "jusqu'à 60 %"], ["Smooth", "up to 60%"]),
             (["Compatible", "jusqu'à 85 %"], ["Compatible", "up to 85%"]),
             (["Limite", "jusqu'à 100 %"], ["Borderline", "up to 100%"]),
             (["Trop lourd", "au-delà, masqué de la liste"], ["Too heavy", "above that, hidden from the list"])]) +
      note(("La mémoire utilisable est la mémoire totale moins la réserve laissée au système (16 Go par défaut). Le score global compte 62 % de performance estimée et 38 % de légèreté.",
            "Usable memory is total memory minus what is reserved for the system (16 GB by default). The overall score is 62% estimated performance and 38% lightness.")),
      S2)

d.add(title(("La fiche", "The model page"), ("Variantes et commande", "Variants and command")) +
      shot("fiche", ("Score, adéquation, caractéristiques, variantes et commande d'installation.", "Score, fit, details, variants and install command.")) +
      text(["Chaque variante peut être <b>copiée</b> (commande <code>hf download</code>), <b>envoyée à l'agent</b> ou <b>téléchargée</b>. La mention « Recommandée » désigne la plus grosse variante qui tient dans 85 % de la mémoire utilisable."],
           ["Each variant can be <b>copied</b> (<code>hf download</code> command), <b>sent to the agent</b> or <b>downloaded</b>. “Recommended” marks the largest variant that fits within 85% of usable memory."], tags=True),
      S2)

d.add(title(("Favoris", "Favorites"), ("Garder un modèle sous la main", "Keep a model at hand")) +
      shot("favoris", ("L'étoile « Favori » d'une fiche ajoute le modèle à ce volet.", "The “Favorite” star on a model page adds the model to this pane.")),
      S2)

d.add(title(("Veille", "Watch"), ("Ce qui a changé", "What changed")) +
      shot("veille", ("Nouveau, Entre, Monte (au moins deux rangs) et Retiré, par domaine.", "New, Enters, Rises (two ranks or more) and Removed, per domain.")) +
      text(["Un scan a lieu chaque jour à l'heure choisie (9 h par défaut), ou dès que l'appli tourne à nouveau si le Mac dormait. « Seulement mes domaines » décoché, la veille couvre les huit domaines ; « Seulement si compatible » décoché, les modèles trop lourds entrent aussi dans le top 10."],
           ["A scan runs every day at the chosen time (9 a.m. by default), or as soon as the app runs again if the Mac was asleep. With “Only my domains” off, the watch covers all eight domains; with “Only if compatible” off, too-heavy models can enter the top 10 as well."], tags=True),
      S2)

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Télécharger", "Downloading"), ("La file d'attente, les modèles déjà présents et le dossier de rangement.", "The queue, models already on the Mac and the storage folder."), "gd-download.jpg", S3)

d.add(title(("Téléchargements", "Downloads"), ("La file d'attente", "The queue")) +
      shot("telechargements", ("Un téléchargement en pause et deux terminés (données de démonstration).", "One paused download and two finished ones (demo data).")) +
      text(["Les téléchargements passent un à la fois. <b>Pause</b> puis <b>Reprendre</b> continue là où le fichier s'était arrêté. La croix retire la ligne ; pour un téléchargement inachevé, elle efface aussi les fichiers partiels."],
           ["Downloads run one at a time. <b>Pause</b> then <b>Resume</b> picks the file up where it stopped. The cross removes the row; for an unfinished download it also deletes the partial files."], tags=True),
      S3)

d.add(title(("Avant et après", "Before and after"), ("Rien en double, rien d'écrasé", "No duplicates, nothing overwritten")) +
      steps([("L'appli cherche chaque fichier sur le Mac (dossier choisi, « Modèles IA », cache Hugging Face, ComfyUI, LM Studio, dossiers de l'audit) et compare taille puis empreinte.",
              "The app looks for each file on the Mac (chosen folder, “AI Models”, Hugging Face cache, ComfyUI, LM Studio, audit folders) and compares size then checksum."),
             ("Modèle complet déjà là : rien n'est téléchargé. Sinon les gros fichiers trouvés sont liés et seul le reste arrive.",
              "If the full model is already there, nothing is downloaded. Otherwise large files found are linked and only the rest is fetched."),
             ("L'espace disque est vérifié avant, et chaque fichier est contrôlé par SHA-256 après (réglable).",
              "Disk space is checked beforehand, and each file is verified with SHA-256 afterwards (can be turned off)."),
             ("Un fichier différent qui porte le même nom est conservé ; « Reprendre » range alors le modèle dans un autre sous-dossier.",
              "A different file with the same name is kept; “Resume” then stores the model in another subfolder.")]) +
      note(("Le dossier de rangement est celui choisi dans Réglages, sinon un dossier partagé détecté (par exemple « Modèles IA »), sinon le dossier de l'appli.",
            "The storage folder is the one chosen in Settings, otherwise a detected shared folder (such as “AI Models”), otherwise the app's own folder.")) +
      note(("L'appli ne bloque pas un téléchargement trop lourd pour le Mac : regarder l'adéquation de la variante avant de cliquer.",
            "The app does not block a download that is too heavy for your Mac: check the variant's fit before clicking.")),
      S3)

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Auditer et agir", "Audit and act"), ("Comparer ses modèles, demander une analyse, préparer une mise à jour annulable.", "Compare your models, ask for an analysis, prepare an update you can undo."), "gd-audit.jpg", S4, right=True)

d.add(title(("Audit", "Audit"), ("Ce qui est installé", "What is installed")) +
      shot("audit", ("« Lancer l'audit » relit les modèles de ce Mac (données de démonstration).", "“Run audit” reads the models on this Mac again (demo data).")) +
      text(["Sont analysés : le cache Hugging Face, le dossier des modèles, Ollama, LM Studio et vos dossiers ajoutés. Verdict : <b>À jour</b>, <b>Mieux disponible</b> (au moins 15 % de gain estimé) ou <b>Hors catalogue</b>. L'<b>indice d'atelier</b> vaut 100 % quand rien de mieux n'est connu."],
           ["Scanned: the Hugging Face cache, the models folder, Ollama, LM Studio and the folders you added. Verdict: <b>Up to date</b>, <b>Better available</b> (15% estimated gain or more) or <b>Not in catalog</b>. The <b>workshop index</b> is 100% when nothing better is known."], tags=True),
      S4)

d.add(title(("Analyse", "Analysis"), ("Demander l'avis de l'agent", "Ask the agent's opinion")) +
      shot("audit-analyse", ("« Analyser avec l'agent » rédige un bilan. Le texte montré est un exemple.", "“Analyze with the agent” writes a review. The text shown is an example.")) +
      text(["L'agent reçoit la liste des modèles, les tailles, les scores et le matériel. Aucune commande n'est exécutée. Le bilan est rédigé dans la langue de l'appli et conservé avec sa date."],
           ["The agent receives the list of models, sizes, scores and hardware. No command is run. The review is written in the app's language and kept with its date."], tags=True),
      S4)

d.add(title(("Plan de mise à jour", "Update plan"), ("Préparer, relire, exécuter", "Prepare, review, run")) +
      shot("audit-plan", ("Cocher les modèles à remplacer, puis « Préparer le plan ».", "Tick the models to replace, then “Prepare the plan”.")) +
      text(["Vous relisez et modifiez le plan avant de l'exécuter. L'appli sauvegarde d'abord les fichiers d'instructions que vous avez ajoutés ; les nouveaux modèles s'installent à côté des anciens. L'exécution demande Claude Code ou une commande personnalisée."],
           ["You review and edit the plan before running it. The app first backs up the instruction files you added; new models are installed next to the old ones. Running it requires Claude Code or a custom command."], tags=True),
      S4)

d.add(title(("Retour arrière", "Rollback"), ("Annuler une mise à jour", "Undo an update")) +
      steps([("Dans l'historique des mises à jour, choisir <b>Annuler cette mise à jour</b> et confirmer.", "In the update history, choose <b>Undo this update</b> and confirm."),
             ("Les fichiers d'instructions sont restaurés ; la version modifiée reste à côté, dans le dossier du plan.", "The instruction files are restored; the modified version stays next to them, in the plan's folder."),
             ("Les modèles téléchargés par le plan <b>dans le dossier propre à l'appli</b> vont à la corbeille. Ceux d'un dossier partagé ou d'un cache sont conservés.",
              "Models the plan downloaded <b>into the app's own folder</b> go to the Trash. Those in a shared folder or a cache are kept.")]) +
      note(("Seul ce qui est sauvegardé ou noté dans le journal du plan peut être annulé.", "Only what is backed up or written in the plan's journal can be undone.")),
      S4)

d.add(title(("Agent IA", "AI agent"), ("Discuter et installer", "Chat and install")) +
      shot("agent", ("À gauche la discussion, à droite l'invite d'installation à relire.", "Chat on the left, the install prompt to review on the right.")) +
      text(["« Envoyer à l'agent » sur une variante prépare l'invite. Quand vous l'envoyez, l'appli met le modèle dans sa file de téléchargement et l'agent reçoit l'invite, avec ses propres autorisations. Trois agents : Claude Code, Claude par l'API (clé à saisir dans Réglages) ou une commande personnalisée."],
           ["“Send to agent” on a variant prepares the prompt. When you send it, the app queues the model for download and the agent receives the prompt, with its own permissions. Three agents: Claude Code, Claude through the API (key entered in Settings) or a custom command."], tags=True),
      S4)

# 5 -------------------------------------------------------------------------------------------------------------------------------
d.chapter("5", ("Réglages et dépannage", "Settings and troubleshooting"))
d.add(title(("Mon matériel", "My hardware"), ("La mémoire compte", "Memory matters")) +
      shot("materiel", ("Puce, mémoire totale, débit estimé, disque libre et mémoire utilisable par un modèle.", "Chip, total memory, estimated bandwidth, free disk and memory usable by a model.")) +
      text(["La <b>réserve système</b> va de 4 à 64 Go. La <b>mémoire saisie à la main</b> permet de voir ce qu'un autre Mac pourrait faire tourner."],
           ["The <b>system reserve</b> goes from 4 to 64 GB. <b>Manual memory</b> lets you see what another Mac could run."], tags=True),
      S5)

d.add(title(("Réglages", "Settings"), ("Adapter l'appli", "Make it yours")) +
      shot("reglages", ("Apparence, présence dans le Dock ou la barre de menus, dossier des modèles, jeton, agent, mises à jour.", "Appearance, Dock or menu bar presence, models folder, token, agent, updates.")) +
      text(["La langue suit celle du système. Le jeton Hugging Face et la clé Claude sont gardés dans le Trousseau. Les mises à jour sont cherchées une fois par jour et ne s'installent jamais pendant un téléchargement."],
           ["The language follows the system. The Hugging Face token and the Claude key are kept in the Keychain. Updates are checked once a day and never install during a download."], tags=True),
      S5)

d.add(title(("Dépannage", "Troubleshooting"), ("Questions courantes", "Common questions")) +
      table((["Problème", "À faire"], ["Problem", "What to do"]),
            [(["Liste vide", "élargir le poids, les formats, la licence, puis « Actualiser »"], ["Empty list", "widen size, formats, license, then “Refresh”"]),
             (["« Accès refusé » au téléchargement", "accepter les conditions sur la page du modèle et saisir un jeton"], ["Download access denied", "accept the terms on the model page and enter a token"]),
             (["Claude Code introuvable", "installer la commande <code>claude</code> ou changer d'agent"], ["Claude Code not found", "install the <code>claude</code> command or switch agent"]),
             (["Empreinte incorrecte", "le fichier partiel est supprimé ; « Reprendre »"], ["Checksum mismatch", "the partial file is removed; “Resume”"])]) +
      h3(("Vos données", "Your data")) +
      text(["Catalogue, favoris, téléchargements, audits et plans restent dans <code>~/Library/Application Support/fr.stephan.mugginface</code>. Seules des requêtes publiques partent vers le Hub ; avec un agent, ce que vous lui envoyez suit ses propres règles."],
           ["Catalogue, favorites, downloads, audits and plans stay in <code>~/Library/Application Support/fr.stephan.mugginface</code>. Only public requests go to the Hub; with an agent, what you send it follows that agent's own rules."], tags=True),
      S5)

d.chapter("6", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mUGGINFACE fait partie du DESKTOP MAC TOOLKIT.", "mUGGINFACE is part of the DESKTOP MAC TOOLKIT.") +
      text(["Publié sous <b>licence MIT</b>, en l'état et sans garantie. Code source : <b>github.com/starbudweiser/mUGGINFACE</b>."],
           ["Released under the <b>MIT license</b>, as is and without warranty. Source code: <b>github.com/starbudweiser/mUGGINFACE</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, aucune fonction bloquée : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no feature locked: github.com/sponsors/starbudweiser.")),
      ("Licence", "License"))
