"""mUGGINFACE, document « Maquettage » (FR | EN)."""
from socle_pdf import *

d = Doc("maquettage", ("Document de maquettage", "Mockup document"), "cover-maquettage.jpg")
d.cover(("Le design Flat Mat de mUGGINFACE : palette, composants, règles d'alignement, écrans et volet Audit.",
         "mUGGINFACE's Flat Mat design: palette, components, alignment rules, screens and the Audit pane."))
d.toc()

# 1 -------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Le design Flat Mat", "The Flat Mat design"),
         ("Des cartes à plat, des aplats de couleur et un seul accent. Clair sable ou sombre, au choix.",
          "Flat cards, flat colour and a single accent. Sand light or dark, your choice."),
         "mq-design.jpg", ("Design", "Design"))

d.add(title(("Palette", "Palette")  , ("Les jetons de couleur", "The colour tokens")) +
      text(["Les captures de ce document viennent de l'appli réelle (version de développement, thème sombre, données d'exemple). Les maquettes comparatives sont dans <code>maquettes/</code> ; le design retenu est Flat Mat, en clair sable et en sombre."],
           ["The captures in this document come from the real app (development copy, dark theme, sample data). The comparison mockups are in <code>maquettes/</code>; the chosen design is Flat Mat, in sand light and dark."], tags=True) +
      table((["Jeton", "Clair (sable)", "Sombre", "Usage"], ["Token", "Light (sand)", "Dark", "Use"]),
            [(["bg · win", "#ECE3D0", "#131316 · #1C1C1F", "Fond de fenêtre, zone de contenu"], ["bg · win", "#ECE3D0", "#131316 · #1C1C1F", "Window background, content area"]),
             (["card · chrome", "#F7F1E3", "#232327 · #131316", "Cartes, barre du haut"], ["card · chrome", "#F7F1E3", "#232327 · #131316", "Cards, top bar"]),
             (["ctl", "#E1D6BD", "#2C2C31", "Boutons, champs, puces"], ["ctl", "#E1D6BD", "#2C2C31", "Buttons, fields, chips"]),
             (["text · text2", "#2B2619 · #5C533D", "#F5F5F7 · #98989F", "Texte, texte secondaire"], ["text · text2", "#2B2619 · #5C533D", "#F5F5F7 · #98989F", "Text, secondary text"]),
             (["acc", "#0369A1", "#0A84FF", "Action principale"], ["acc", "#0369A1", "#0A84FF", "Primary action"]),
             (["brand", "#D9622B", "#F08A52", "« m » du nom, badges Nouveau, liens de candidat"], ["brand", "#D9622B", "#F08A52", "The name's “m”, New badges, candidate links"]),
             (["ok", "#276038", "#30D158", "Fluide, À jour"], ["ok", "#276038", "#30D158", "Smooth, Up to date"]),
             (["warn", "#764B06", "#FF9F0A", "Limite, Mieux disponible"], ["warn", "#764B06", "#FF9F0A", "Borderline, Better available"]),
             (["danger", "#9E2C1B", "#FF453A", "Erreur"], ["danger", "#9E2C1B", "#FF453A", "Error"]),
             (["border", "#D6C9AB", "#303035", "Liserés de 0,5 pt"], ["border", "#D6C9AB", "#303035", "0.5 pt hairlines"])]),
      ("Design", "Design"))

d.add(title(("Composants", "Components"), ("Ce qu'on assemble", "What gets assembled")) +
      table((["Composant", "Spécification"], ["Component", "Specification"]),
            [(["Carte", "Marge interne 14 pt, rayon 12 (continu), liseré 0,5 pt, fond card. Le cadre de largeur se pose avant la carte, pour que le fond couvre toute la largeur."], ["Card", "14 pt padding, radius 12 (continuous), 0.5 pt hairline, card fill. The width frame goes before the card so the fill covers the full width."]),
             (["Bouton", "12,5 pt semi-gras, marges 12 × 6, rayon 9. Le primaire a le fond acc et le texte onAcc ; le secondaire a le fond ctl."], ["Button", "12.5 pt semibold, 12 × 6 padding, radius 9. Primary has the acc fill and onAcc text; secondary has the ctl fill."]),
             (["Étiquette", "10,5 pt semi-gras, capsule, marges 8 × 2. Variantes plain, new (brand), ok, warn, danger (fond à 20 % de la couleur)."], ["Tag", "10.5 pt semibold, capsule, 8 × 2 padding. Variants plain, new (brand), ok, warn, danger (fill at 20% of the colour)."]),
             (["Puce de filtre", "Capsule 12,5 pt, coche à gauche quand elle est active, fond acc."], ["Filter chip", "12.5 pt capsule, tick on the left when active, acc fill."]),
             (["Titres", "Section : 11 pt semi-gras, majuscules, espacement 0,5, texte secondaire. Volet : 18 pt gras, bouton d'action à droite."], ["Headings", "Section: 11 pt semibold, capitals, 0.5 spacing, secondary text. Pane: 18 pt bold, action button on the right."]),
             (["Interrupteur", "36 × 20, pastille de 16, fond acc quand il est actif."], ["Switch", "36 × 20, 16 pt knob, acc fill when on."]),
             (["Nom de l'appli", "« m » en couleur brand, le reste en texte. Jamais coloré dans un menu déroulant."], ["App name", "“m” in the brand colour, the rest in text colour. Never coloured in a drop-down menu."])]),
      ("Design", "Design"))

d.add(title(("Composition", "Layout"), ("Règles d'alignement", "Alignment rules")) +
      cards([("Fenêtre", "Taille par défaut 1000 × 733, minimum 1000 × 660, centrée à chaque lancement. Barre du haut de 52 pt sur la ligne des boutons de fenêtre (retrait gauche de 104). Barre latérale de 214 pt en carte arrondie ; contenu en carte arrondie à droite.",
              "Window", "Default size 1000 × 733, minimum 1000 × 660, centred at every launch. 52 pt top bar on the window buttons' line (104 left inset). 214 pt sidebar as a rounded card; content in a rounded card on the right."),
             ("Centrage", "Rien n'est collé à gauche : le contenu se centre dans sa zone, avec une largeur de lecture limitée. Recommandations 900, Favoris, Veille et Téléchargements 820, Agent 1000, Audit 900 ; Matériel et Réglages prennent toute la zone.",
              "Centring", "Nothing is stuck to the left: content is centred in its area, with a limited reading width. Recommendations 900, Favorites, Watch and Downloads 820, Agent 1000, Audit 900; Hardware and Settings fill the area."),
             ("Cartes", "Les cartes d'une même rangée ont la même largeur et la même hauteur. Marges de 16 pt autour du contenu, 12 pt entre les cartes. Aucune carte n'est plus étroite que sa rangée.",
              "Cards", "Cards in one row share width and height. 16 pt margins around the content, 12 pt between cards. No card is narrower than its row."),
             ("Colonnes", "Dans une liste, les colonnes ont une largeur fixe et les valeurs sont à droite. Les noms longs sont tronqués au milieu, pour que les traductions ne poussent rien.",
              "Columns", "In a list, columns have a fixed width and values sit on the right. Long names are truncated in the middle so translations push nothing.")]) +
      note(("Clair et sombre suivent le système, et se règlent à la main. Tous les textes existent en français, anglais, espagnol et italien : la place doit absorber les traductions.",
            "Light and dark follow the system and can be set by hand. Every text exists in French, English, Spanish and Italian: the space has to absorb translations.")),
      ("Design", "Design"))

# 2 -------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Les écrans", "The screens"),
         ("Huit entrées dans la barre latérale, une fiche détaillée et une fenêtre unique.",
          "Eight entries in the sidebar, a detail card and a single window."),
         "mq-ecrans.jpg", ("Écrans", "Screens"), right=True)

d.add(title(("Navigation", "Navigation"), ("La carte de l'appli", "The app map")) +
      table((["Entrée", "Contenu", "Actions principales"], ["Entry", "Content", "Main actions"]),
            [(["Recommandations", "Domaines, Mon Mac, filtres, liste, fiche détaillée", "Filtrer, trier, ouvrir une fiche, télécharger, envoyer à l'agent, mettre en favori"], ["Recommendations", "Domains, My Mac, filters, list, detail card", "Filter, sort, open a card, download, send to the agent, favorite"]),
             (["Favoris", "Modèles suivis", "Ouvrir la fiche"], ["Favorites", "Followed models", "Open the card"]),
             (["Veille (compteur)", "Nouveau, Entre, Monte, Retiré, fréquence, alertes", "Tout marquer comme lu, ouvrir une fiche"], ["Watch (counter)", "New, Enters, Rises, Removed, frequency, alerts", "Mark all as read, open a card"]),
             (["Audit", "Résumé, évolution, modèles installés par domaine, dossiers analysés", "Lancer l'audit, ouvrir le meilleur candidat, ajouter un dossier"], ["Audit", "Summary, evolution, installed models by domain, analysed folders", "Run the audit, open the best candidate, add a folder"]),
             (["Téléchargements (compteur)", "File, progression, vérifications", "Pause, reprise, afficher, tester par l'agent"], ["Downloads (counter)", "Queue, progress, checks", "Pause, resume, reveal, test through the agent"]),
             (["Agent IA", "Discussion et instructions à relire", "Envoyer, changer d'agent"], ["AI agent", "Chat and instructions to review", "Send, change agent"]),
             (["Mon matériel", "Puce, mémoire, disque, débit", "Réserve système, mémoire manuelle"], ["My hardware", "Chip, memory, disk, bandwidth", "System reserve, manual memory"]),
             (["Réglages · À propos", "Préférences, jeton, mises à jour", ""], ["Settings · About", "Preferences, token, updates", ""])]),
      ("Écrans", "Screens"))

d.add(title(("Recommandations", "Recommendations"), ("L'écran d'accueil", "The home screen")) +
      shot_marked("reco", [(24.6, 12.5), (68.5, 11), (24.6, 27.5), (24.6, 37), (90, 35.5), (24.6, 94)],
            [("Les domaines : on en coche plusieurs.", "The domains: tick as many as you like."),
             ("Mon Mac : puce, mémoire utilisable, disque libre.", "My Mac: chip, usable memory, free disk."),
             ("Recherche, poids maximal, licences, formats et tri.", "Search, maximum weight, licenses, formats and sort."),
             ("Une ligne par modèle : nom, auteur, licence, étiquettes, poids et RAM estimée.", "One row per model: name, author, license, tags, weight and estimated RAM."),
             ("Le score sur 10 et l'adéquation : Fluide, Compatible, Limite.", "The score out of 10 and the fit: Smooth, Compatible, Borderline."),
             ("Le nombre de modèles affichés et le rappel que le score est estimé.", "The number of models shown and the reminder that the score is estimated.")]),
      ("Écrans", "Screens"))

d.add(title(("Fiche", "Card"), ("Le détail d'un modèle", "A model in detail")) +
      shot_marked("fiche", [(24.6, 12.5), (24.6, 27), (24.6, 49), (56, 14.5)],
            [("Le nom, l'auteur et le score global.", "The name, the author and the overall score."),
             ("L'adéquation sur ce Mac : RAM sur mémoire utilisable, débit estimé pour un modèle de texte.", "Fit on this Mac: RAM over usable memory, estimated speed for a text model."),
             ("Les caractéristiques et les variantes installables, avec leur taille réelle.", "The characteristics and the installable variants, with their real size."),
             ("Les actions : Télécharger, Envoyer à l'agent, Demander à l'agent, favori.", "The actions: Download, Send to the agent, Ask the agent, favorite.")]),
      ("Écrans", "Screens"))

d.add(title(("Suivre", "Follow"), ("Veille, téléchargements, agent", "Watch, downloads, agent")) +
      shot_side("veille", "<h4>Veille</h4><p>Les modèles qui entrent dans le top 10 d'un domaine, ceux qui montent, ceux qui en sortent. Le compteur de la barre latérale compte les non-lus.</p>",
                "<h4>Watch</h4><p>Models entering a domain's top 10, rising ones and those leaving it. The sidebar counter shows what is unread.</p>", width="70mm") +
      shot_side("telechargements", "<h4>Téléchargements</h4><p>La file avec sa progression, pause et reprise, la vérification SHA-256 et le test par l'agent une fois le modèle reçu.</p>",
                "<h4>Downloads</h4><p>The queue with progress, pause and resume, the SHA-256 check and a test through the agent once the model has arrived.</p>", width="70mm") +
      shot_side("agent", "<h4>Agent IA</h4><p>Une discussion avec l'agent choisi. Les instructions d'installation sont à relire avant l'envoi.</p>",
                "<h4>AI agent</h4><p>A chat with the chosen agent. Installation instructions are there to review before sending.</p>", width="70mm"),
      ("Écrans", "Screens"))

d.add(title(("Mac et réglages", "Mac and settings"), ("Matériel, réglages, favoris", "Hardware, settings, favorites")) +
      shot_side("materiel", "<h4>Mon matériel</h4><p>La puce, la mémoire, le disque et le débit mémoire estimé. La réserve système et une mémoire manuelle se règlent ici.</p>",
                "<h4>My hardware</h4><p>The chip, memory, disk and estimated memory bandwidth. The system reserve and a manual memory value are set here.</p>", width="70mm") +
      shot_side("reglages", "<h4>Réglages</h4><p>Affichage, notifications, dossier des modèles, jeton Hugging Face, agent, mises à jour automatiques.</p>",
                "<h4>Settings</h4><p>Display, notifications, models folder, Hugging Face token, agent, automatic updates.</p>", width="70mm") +
      shot_side("favoris", "<h4>Favoris</h4><p>Les modèles suivis, avec les mêmes informations d'adéquation que la liste.</p>",
                "<h4>Favorites</h4><p>Followed models, with the same fit information as the list.</p>", width="70mm"),
      ("Écrans", "Screens"))

# 3 -------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Le volet Audit", "The Audit pane"),
         ("Comparer les modèles installés sur ce Mac aux meilleurs candidats du catalogue, et suivre l'évolution de l'atelier.",
          "Compare the models installed on this Mac with the best catalogue candidates, and follow how the workshop evolves."),
         "mq-audit.jpg", ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Anatomie du volet", "Anatomy of the pane")) +
      shot_marked("audit", [(45, 8.5), (24.6, 15.5), (24.6, 33.5), (24.6, 58), (96, 62)],
            [("Titre « Audit de mes modèles » et bouton « Lancer l'audit ». Pendant l'analyse, un indicateur d'activité le remplace.", "Title “Audit of my models” and the “Run the audit” button. During analysis an activity indicator replaces it."),
             ("Trois cartes égales : modèles installés (nombre, taille), indice d'atelier (écart avec l'audit précédent), mises à niveau possibles.", "Three equal cards: installed models (count, size), workshop index (gap since the previous audit), possible upgrades."),
             ("Évolution : barres des 14 derniers audits, le dernier en couleur de marque. Lignes « Installés depuis » (vert) et « Retirés depuis ».", "Evolution: bars for the last 14 audits, the latest in the brand colour. “Installed since” (green) and “Removed since” lines."),
             ("Une carte par domaine, lignes séparées par un filet, puis « Autres / hors catalogue ».", "One card per domain, rows separated by a hairline, then “Other / not in catalogue”."),
             ("Le verdict : À jour, Mieux disponible ou Hors catalogue.", "The verdict: Up to date, Better available or Not in catalogue.")]),
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Lignes, colonnes et états", "Rows, columns and states")) +
      table((["Colonne", "Largeur", "Alignement", "Contenu"], ["Column", "Width", "Alignment", "Content"]),
            [(["Nom", "flexible", "gauche, tronqué au milieu", "Nom court, semi-gras"], ["Name", "flexible", "left, truncated in the middle", "Short name, semibold"]),
             (["Source", "140", "gauche", "Étiquette : Cache Hugging Face, mUGGINFACE, Ollama, LM Studio, Dossier"], ["Source", "140", "left", "Tag: Hugging Face cache, mUGGINFACE, Ollama, LM Studio, Folder"]),
             (["Taille", "64", "droite", "« 2.9 Go »"], ["Size", "64", "right", "“2.9 GB”"]),
             (["Score", "104", "droite", "« 5.4 · estimé »"], ["Score", "104", "right", "“5.4 · estimated”"]),
             (["Verdict", "120", "droite", "À jour (vert), Mieux disponible (orange), Hors catalogue (neutre)"], ["Verdict", "120", "right", "Up to date (green), Better available (orange), Not in catalogue (neutral)"])]) +
      text(["Sous une ligne « Mieux disponible » : une flèche, le nom du candidat en couleur de marque (un clic ouvre sa fiche), le gain en vert, l'adéquation et la RAM. Une ligne grise facultative donne « Mesuré · benchmark : valeur contre valeur », ou « n benchmarks publics publiés ».",
            ],
           ["Under a “Better available” row: an arrow, the candidate's name in the brand colour (a click opens its card), the gain in green, the fit and the RAM. An optional grey line gives “Measured · benchmark: value against value”, or “n public benchmarks published”."]) ,
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Les états du volet", "The pane's states")) +
      table((["État", "Affichage"], ["State", "Display"]),
            [(["Jamais lancé, liste vide", "Carte d'explication et date du dernier audit. L'audit se lance seul à l'ouverture."], ["Never run, empty list", "Explanation card and date of the last audit. The audit starts by itself on opening."]),
             (["En cours", "Indicateur d'activité et « Analyse en cours… » à côté du bouton, qui est désactivé."], ["Running", "Activity indicator and “Analysis in progress…” beside the disabled button."]),
             (["Un seul audit", "« Un deuxième audit, un autre jour, fera apparaître la courbe d'évolution. »"], ["A single audit", "“A second audit, on another day, will show the evolution curve.”"]),
             (["Aucun meilleur candidat", "Étiquette « À jour », pas de sous-ligne."], ["No better candidate", "“Up to date” tag, no sub-row."]),
             (["Modèle inconnu", "Rangé dans « Autres / hors catalogue », étiquette neutre, pas de score."], ["Unknown model", "Filed under “Other / not in catalogue”, neutral tag, no score."])]),
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Analyse de l'agent", "Agent analysis")) +
      shot_side("audit-analyse", "<h4>Analyse de l'agent</h4><p>Titre de section à gauche, indicateur d'activité et bouton « Analyser avec l'agent » à droite (« Relancer l'analyse » ensuite). Le texte est de la prose avec des titres en gras, sélectionnable ; le pied indique la date et l'agent.</p>",
                "<h4>Agent analysis</h4><p>Section title on the left, activity indicator and an “Analyse with the agent” button on the right (“Run the analysis again” afterwards). The text is prose with bold headings, selectable; the footer shows the date and the agent.</p>", width="70mm") ,
      ("Audit", "Audit"))

d.add(title(("Audit", "Audit"), ("Plan de mise à jour et dialogues", "Update plan and dialogs")) +
      shot_side("audit-plan", "<h4>Plan de mise à jour et dossiers</h4><p>Une ligne par mise à niveau possible : interrupteur à droite, ancien nom, flèche, candidat en couleur de marque, gain vert. « Préparer le plan » ouvre un texte modifiable, la liste des fichiers d'instructions et « Exécuter le plan ». Chaque mise à jour exécutée garde son bouton d'annulation.</p>",
                "<h4>Update plan and folders</h4><p>One row per possible upgrade: switch on the right, old name, arrow, candidate in the brand colour, green gain. “Prepare the plan” opens an editable text, the list of instruction files and “Run the plan”. Each executed update keeps its undo button.</p>", width="70mm") +
      table((["Dialogue", "Boutons"], ["Dialog", "Buttons"]),
            [(["Exécuter le plan ? Les éléments sont sauvegardés avant, les anciens modèles gardés, les nouveaux installés à côté. Tout peut être annulé.", "Exécuter le plan · Annuler"], ["Run the plan? Items are backed up first, old models kept, new ones installed beside them. Everything can be undone.", "Run the plan · Cancel"]),
             (["Annuler la mise à jour ? Les fichiers d'instructions sont restaurés (la version actuelle est gardée à côté), les modèles téléchargés par ce plan vont à la corbeille. Les anciens modèles n'ont pas été touchés.", "Annuler cette mise à jour (destructif) · Annuler"], ["Undo the update? Instruction files are restored (the current version is kept beside), models downloaded by this plan go to the Trash. Old models were not touched.", "Undo this update (destructive) · Cancel"])]),
      ("Audit", "Audit"))

# 4 -------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Principes et suite", "Principles and next steps"),
         ("Rien ne s'exécute sans validation, et tout ce qui s'exécute peut s'annuler.",
          "Nothing runs without approval, and anything that runs can be undone."),
         "mq-regles.jpg", ("Principes", "Principles"), right=True)

d.add(title(("Principes", "Principles"), ("Conception de l'Audit et variantes étudiées", "Audit design and the variants studied")) +
      bullets([("Rien ne s'exécute sans validation explicite. Le plan est toujours relu et modifiable.", "Nothing runs without explicit approval. The plan is always reviewed and editable."),
               ("La réversibilité se voit : l'aide dit que tout est réversible, chaque mise à jour exécutée a un bouton d'annulation, et le résultat s'affiche en vert sous la carte.", "Reversibility is visible: the help says everything is reversible, each executed update has an undo button, and the result shows in green under the card.")]) +
      table((["Variante", "Avis"], ["Variant", "Verdict"]),
            [(["A · Cartes par domaine (retenue)", "Lecture par usage (voix, texte, image…), comme le reste de l'appli. Résumé en tête, évolution, puis détail."], ["A · Cards by domain (chosen)", "Read by use (voice, text, image…), like the rest of the app. Summary first, then evolution, then detail."]),
             (["B · Tableau unique triable", "Plus dense, mais perd le regroupement par usage. À garder pour une future option d'export."], ["B · One sortable table", "Denser, but loses the grouping by use. Keep for a future export option."]),
             (["C · Tableau de bord seul", "Indice, courbe et liste des mises à niveau. Plus léger, mais cache les modèles à jour qu'on veut vérifier."], ["C · Dashboard only", "Index, curve and list of upgrades. Lighter, but hides the up-to-date models you want to check."])]) +
      h3(("Évolutions de maquette à prévoir", "Mockup changes to plan")) +
      bullets([("Un filtre par domaine et par verdict en haut de la liste (puces).", "A filter by domain and by verdict above the list (chips)."),
               ("Un bouton « Envoyer à l'agent » sur une ligne « Mieux disponible », pour installer le candidat.", "A “Send to the agent” button on a “Better available” row, to install the candidate."),
               ("Une courbe par domaine en plus de l'indice global, et un export CSV de l'historique.", "A curve per domain besides the global index, and a CSV export of the history."),
               ("Une variante Flat Round, avec des arrondis réglables : mêmes colonnes, rayons pilotés par un curseur.", "A Flat Round variant with adjustable rounding: same columns, radii driven by a slider.")]),
      ("Principes", "Principles"))

d.add(title(("Contrôle", "Check"), ("Validation visuelle avant livraison", "Visual check before delivery")) +
      steps([("Les cartes de résumé ont la même largeur et la même hauteur, et aucune carte n'est plus étroite que sa colonne.", "Summary cards share width and height, and no card is narrower than its column."),
             ("Les colonnes restent alignées d'une ligne à l'autre ; un nom long est tronqué sans pousser les colonnes.", "Columns stay aligned from one row to the next; a long name is truncated without pushing the columns."),
             ("Les contrastes sont lisibles en clair et en sombre, et les étiquettes des 4 langues ne débordent pas.", "Contrast is readable in light and dark, and tags in the 4 languages do not overflow."),
             ("Le volet défile en entier, avec le titre fixe en haut.", "The whole pane scrolls, with the title fixed at the top.")]) +
      identity("mUGGINFACE fait partie du DESKTOP MAC TOOLKIT.", "mUGGINFACE is part of the DESKTOP MAC TOOLKIT.") +
      text(["Licence <b>MIT</b>, en l'état et sans garantie. Code : <b>github.com/starbudweiser/mUGGINFACE</b>."],
           ["<b>MIT</b> license, as is and without warranty. Code: <b>github.com/starbudweiser/mUGGINFACE</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : facultatif, aucune fonction bloquée. Lien dans la fenêtre « À propos » : github.com/sponsors/starbudweiser.",
            "<b>♥ Support the project</b>: optional, no feature locked. Link in the “About” window: github.com/sponsors/starbudweiser.")),
      ("Principes", "Principles"))
