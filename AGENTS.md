# Travailler sur EVORIA

Ces consignes s'appliquent à toutes les contributions au projet, humaines et assistées par IA.

## À chaque nouveau message sur EVORIA

1. Récupérer l'état de GitHub avec `git fetch --prune origin`. Mettre à jour sa base de travail en préservant les changements locaux.
2. Relire intégralement les fichiers texte versionnés sur `origin/main`, y compris le code, la configuration, la documentation et le [journal de bord](docs/journal-de-bord/README.md). Inventorier aussi les fichiers binaires et lire leurs métadonnées et leur documentation. Cette relecture s'applique aussi aux questions et aux suivis.
3. Examiner les branches distantes de travail et les pull requests ouvertes, y compris les fiches et changements qui attendent leur intégration. Si la récupération échoue, indiquer la dernière révision lue et signaler que l'état actuel de GitHub n'a pas pu être vérifié.

## Avant de modifier le projet

1. Comparer l'objectif et les fichiers ou dossiers à modifier avec les travaux en cours. Inclure les scènes, prefabs, fichiers `.meta` et réglages Unity partagés concernés.
2. Créer une fiche de journal par tâche avec le responsable, le périmètre précis, l'état et la branche prévue. La publier sur GitHub. La réservation prend effet quand la fiche est intégrée à `main`, selon les règles de publication du dépôt.
3. Récupérer à nouveau `origin/main` et vérifier que la fiche y figure et qu'aucune réservation antérieure et encore active ne chevauche son périmètre. En cas de chevauchement, la première réservation intégrée garde la priorité. Ajuster la répartition avant de modifier le périmètre commun.
4. Travailler dans le périmètre annoncé. Pour l'étendre, mettre à jour la fiche et vérifier à nouveau les réservations avant de toucher aux nouveaux chemins.

## À la fin de chaque session

Mettre à jour la fiche et la publier avec les résultats obtenus, les essais réussis ou échoués, les erreurs et la prochaine étape. Préciser ce qui a été vérifié sur macOS et Windows quand cela s'applique. Consigner aussi les décisions et constats utiles issus d'une demande sans modification. Fermer la réservation quand les changements sont intégrés ou quand le périmètre est rendu disponible.
