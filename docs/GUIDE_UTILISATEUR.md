# mUGGINFACE : guide de l'utilisateur

mUGGINFACE classe les modèles d'IA de Hugging Face selon ce que votre Mac peut faire tourner, surveille les nouveautés, télécharge les modèles et peut travailler avec un agent IA. Version 1.0.14, macOS 15 ou plus récent, Apple Silicon. Langues : français, anglais, espagnol, italien (celle du système).

## Installer

1. Téléchargez la dernière version sur [github.com/starbudweiser/mUGGINFACE/releases](https://github.com/starbudweiser/mUGGINFACE/releases).
2. Décompressez l'archive et déplacez mUGGINFACE dans Applications.
3. Ouvrez l'appli. Elle détecte le Mac et interroge Hugging Face pour les domaines Texte, Code et Voix. Cochez-en d'autres en haut de Recommandations.

Aucun compte n'est nécessaire. Un jeton Hugging Face ne sert que pour les modèles à accès restreint.

## La fenêtre

La barre latérale donne accès à Recommandations, Favoris, Veille, Audit, Téléchargements, Agent IA, Mon matériel et Réglages. En haut, l'état de la veille et le bouton Actualiser. L'icône « m » de la barre de menus affiche la progression d'un téléchargement ou le nombre de nouveautés ; son menu propose Ouvrir, Actualiser maintenant, Réglages, À propos et Quitter.

## Choisir un modèle

Filtres : recherche par nom, poids (5, 10, 20 par défaut, 40, 80 Go ou sans limite), licences, formats (MLX, GGUF, safetensors). Tri : meilleur compromis, performance, légèreté, plus récents, popularité.

L'adéquation compare la mémoire nécessaire à la mémoire utilisable (mémoire totale moins la réserve système, 16 Go par défaut) :

| Mention | Part de la mémoire utilisable |
| --- | --- |
| Fluide | jusqu'à 60 % |
| Compatible | jusqu'à 85 % |
| Limite | jusqu'à 100 % |
| Trop lourd | au-delà ; masqué de la liste |

Le score sur 10 compte 62 % de performance estimée (taille, popularité, tendance, fraîcheur) et 38 % de légèreté. C'est une estimation, pas un benchmark.

La fiche d'un modèle liste ses variantes avec leur taille réelle. Pour chacune : copier la commande `hf download`, l'envoyer à l'agent ou la télécharger. « Recommandée » désigne la plus grosse variante qui tient dans 85 % de la mémoire utilisable. L'étoile Favori range le modèle dans Favoris.

## Veille

Un scan par jour à l'heure choisie (9 h par défaut), rattrapé si le Mac dormait. Le top 10 de chaque domaine est comparé au précédent : Nouveau, Entre, Monte (au moins deux rangs), Retiré. Notification facultative. Si « Seulement mes domaines » est décoché, la veille couvre les huit domaines. Si « Seulement si compatible » est décoché, les modèles trop lourds entrent aussi dans le top 10.

## Télécharger

Les téléchargements passent un à la fois, avec pause et reprise. La croix retire la ligne et, pour un téléchargement inachevé, efface les fichiers partiels.

Avant de télécharger, l'appli cherche les fichiers sur le Mac (dossier choisi, « Modèles IA », cache Hugging Face, ComfyUI, LM Studio, dossiers de l'audit) et compare taille et empreinte. Un modèle complet n'est pas retéléchargé ; les gros fichiers trouvés sont liés. L'espace disque est vérifié, puis chaque fichier est contrôlé par SHA-256 (réglable). Aucun fichier existant n'est écrasé.

L'appli ne bloque pas un téléchargement trop lourd pour le Mac : regardez l'adéquation de la variante.

Rangement : le dossier choisi dans Réglages, sinon un dossier partagé détecté (par exemple « Modèles IA »), sinon le dossier de l'appli (`~/Modèles`).

## Audit

L'audit liste les modèles du cache Hugging Face, du dossier des modèles, d'Ollama, de LM Studio et des dossiers ajoutés. Chaque modèle connu reçoit un verdict : À jour, Mieux disponible (au moins 15 % de gain estimé) ou Hors catalogue. L'indice d'atelier vaut 100 % quand rien de mieux n'est connu. L'évolution est gardée jour par jour.

Avec « Analyser avec l'agent », l'agent rédige un bilan à partir de la liste et du matériel, sans rien exécuter.

Pour mettre à jour : cochez les modèles, préparez le plan, relisez-le, exécutez-le (Claude Code ou commande personnalisée). L'appli sauvegarde d'abord les fichiers d'instructions que vous avez ajoutés ; les nouveaux modèles s'installent à côté des anciens. « Annuler cette mise à jour » restaure ces fichiers et met à la corbeille les modèles que le plan a téléchargés dans le dossier propre à l'appli. Ceux d'un dossier partagé ou d'un cache sont conservés.

## Agent IA

Trois choix : Claude Code, Claude par l'API (clé saisie dans Réglages) ou une commande personnalisée. Vous pouvez discuter des modèles, ou envoyer une variante à l'agent : relisez l'invite, envoyez-la, l'appli met le modèle en téléchargement et l'agent agit avec ses propres autorisations.

## Réglages

Apparence, présence dans le Dock ou la barre de menus, ouverture à la session, dossier des modèles, jeton Hugging Face, agent, confirmation avant envoi, mises à jour. La réserve de mémoire système (4 à 64 Go) et la mémoire saisie à la main se règlent dans Mon matériel.

## Dépannage

| Problème | À faire |
| --- | --- |
| Liste vide | élargir le poids, les formats ou la licence, puis Actualiser |
| Accès refusé au téléchargement | accepter les conditions sur la page du modèle et saisir un jeton |
| Claude Code introuvable | installer la commande `claude` ou changer d'agent |
| Fichier corrompu (SHA-256) | le fichier partiel est supprimé ; reprendre |

## Données et licence

Catalogue, favoris, téléchargements, audits et plans restent dans `~/Library/Application Support/fr.stephan.mugginface`. Les jetons sont dans le Trousseau. Seules des requêtes publiques partent vers le Hub ; ce que vous envoyez à un agent suit ses propres règles.

Licence MIT, sans garantie. Soutien facultatif : [github.com/sponsors/starbudweiser](https://github.com/sponsors/starbudweiser).
