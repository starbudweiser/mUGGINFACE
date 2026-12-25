"""mUGGINFACE, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Les modèles d'IA de Hugging Face qui tiennent sur votre Mac, classés, surveillés et téléchargés depuis une seule fenêtre.",
         "The Hugging Face AI models that fit on your Mac, ranked, watched and downloaded from a single window."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Pourquoi mUGGINFACE", "Why mUGGINFACE"),
         ("Hugging Face propose des milliers de modèles. Savoir lequel tient dans la mémoire de son Mac demande de lire des fiches et de faire des calculs.",
          "Hugging Face offers thousands of models. Knowing which one fits in your Mac's memory means reading model cards and doing sums."),
         "pr-why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait l'appli", "What the app does")) +
      cards([("Un classement pour votre Mac", "L'appli détecte la puce, la mémoire et le disque, puis donne à chaque modèle un score sur 10 et une adéquation : Fluide, Compatible, Limite ou Trop lourd.",
              "A ranking for your Mac", "The app detects your chip, memory and disk, then gives each model a score out of 10 and a fit: Smooth, Compatible, Borderline or Too heavy."),
             ("Une veille chaque jour", "Le top 10 de chaque domaine suivi est comparé à celui de la veille : nouveaux venus, montées et retraits, avec une notification si vous le souhaitez.",
              "A daily watch", "The top 10 of each domain you follow is compared with the previous one: newcomers, rises and removals, with a notification if you like."),
             ("Le téléchargement intégré", "File d'attente, pause, reprise et vérification SHA-256. Un modèle déjà présent sur le Mac est réutilisé au lieu d'être téléchargé deux fois.",
              "Built-in downloads", "Queue, pause, resume and SHA-256 check. A model already on the Mac is reused instead of being downloaded twice."),
             ("Un agent si vous voulez", "Claude Code, Claude par l'API ou votre propre commande peut répondre à vos questions, installer, tester et analyser vos modèles.",
              "An agent if you want one", "Claude Code, Claude through the API or your own command can answer questions, install, test and analyse your models.")]),
      ("Présentation", "Overview"))

d.add(title(("La fenêtre", "The window"), ("Recommandations", "Recommendations")) +
      shot("reco", ("Les domaines choisis, le Mac détecté, les filtres, puis la liste classée. Scores et chiffres du Hub sont ceux du jour de la capture.",
                    "The chosen domains, the detected Mac, the filters, then the ranked list. Scores and Hub figures are those of the day of the capture.")),
      ("Présentation", "Overview"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Comment ça marche", "How it works"),
         ("Choisir ses domaines, comparer, télécharger, puis suivre l'évolution de ses modèles.",
          "Pick your domains, compare, download, then follow how your models age."),
         "pr-how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Choisir les domaines.</b> Texte, code, image, vidéo, voix, vision, embeddings, traduction : plusieurs choix possibles.",
              "<b>Pick the domains.</b> Text, code, image, video, voice, vision, embeddings, translation: pick as many as you like."),
             ("<b>Ouvrir une fiche.</b> Elle donne le score, la place prise en mémoire et les variantes installables avec leur taille réelle.",
              "<b>Open a model page.</b> It gives the score, the memory it needs and the installable variants with their real size."),
             ("<b>Télécharger.</b> L'appli vérifie l'espace disque, cherche une copie existante, puis contrôle chaque fichier.",
              "<b>Download.</b> The app checks disk space, looks for an existing copy, then checks every file."),
             ("<b>Auditer.</b> Le volet Audit compare vos modèles installés aux meilleurs candidats et garde l'historique.",
              "<b>Audit.</b> The Audit pane compares your installed models with the best candidates and keeps the history.")]) +
      note(("Le score est une estimation (taille, popularité, tendance, fraîcheur, légèreté), pas un benchmark officiel.",
            "The score is an estimate (size, popularity, trend, freshness, lightness), not an official benchmark.")),
      ("Fonctionnement", "How it works"))

d.add(title(("Audit", "Audit"), ("Vos modèles face aux meilleurs", "Your models against the best")) +
      shot("audit", ("Modèles installés, indice d'atelier, évolution et verdict modèle par modèle (données de démonstration).",
                     "Installed models, workshop index, evolution and a verdict per model (demo data).")),
      ("Fonctionnement", "How it works"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.chapter("3", ("En bref", "At a glance"))
d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.0.14 · licence MIT"], ["Version", "1.0.14 · MIT license"]),
             (["Système", "macOS 15 ou plus récent · Apple Silicon"], ["System", "macOS 15 or later · Apple Silicon"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Source des modèles", "API publique de Hugging Face"], ["Model source", "Hugging Face public API"]),
             (["Données", "locales ; jetons dans le Trousseau"], ["Data", "local; tokens in the Keychain"])]) +
      h3(("Ce que mUGGINFACE ne fait pas", "What mUGGINFACE does not do")) +
      bullets([("Il n'exécute pas les modèles : il les trouve, les télécharge et peut confier un test à un agent.", "It does not run models: it finds them, downloads them and can hand a test to an agent."),
               ("Il ne mesure pas lui-même la qualité ; les benchmarks affichés sont ceux publiés dans les fiches.", "It does not measure quality itself; the benchmarks shown are those published in model cards."),
               ("Il ne crée aucun compte et n'envoie aucune télémétrie.", "It creates no account and sends no telemetry."),
               ("Un agent IA ne reçoit rien tant que vous n'avez rien demandé.", "An AI agent receives nothing until you ask for it.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mUGGINFACE fait partie du DESKTOP MAC TOOLKIT.", "mUGGINFACE is part of the DESKTOP MAC TOOLKIT.") +
      text(["mUGGINFACE est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mUGGINFACE</b>."],
           ["mUGGINFACE is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/mUGGINFACE</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : entièrement facultatif, aucune fonction bloquée : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no feature locked: github.com/sponsors/starbudweiser.")) +
      stats([("8", ("domaines", "domains")), ("4", ("langues", "languages")), ("1", ("scan par jour", "scan a day")), ("1.0.14", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
