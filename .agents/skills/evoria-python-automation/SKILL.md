---
name: evoria-python-automation
description: >-
  Automatiser hors du Player des audits de fichiers, rapports, conversions, heightmaps et exports Blender avec Python dans Evoria.
---

# Automatisation Python du pipeline

Pour un bake, un contrôle de cartes ou un export d’assets naturels, reprendre les contraintes de données et d’inventaire du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Définis le dossier d’entrée, la sortie et les données à préserver. Commence par un rapport avec `pathlib`, `argparse` et `logging`. Le code de sortie distingue un audit qui a trouvé des anomalies d’un script incapable de lire ses entrées. Les rapports JSON et CSV déclarent unités, encodage et ordre stable.
2. Pour un inventaire graphique, produis par fichier le chemin relatif, l’extension, les dimensions si lisibles et le statut de conformité. Hache le contenu pour signaler des doublons exacts, puis laisse la décision de regroupement à l’utilisateur ou à l’outil Unity qui connaît les références. Détecte les pointeurs Git LFS avant d’essayer de lire leur image ou modèle.
3. Pour une conversion, rends la destination explicite et valide la sortie en staging avant de remplacer un fichier autorisé. Utilise `subprocess.run` avec une liste d’arguments et traite le code retour. Exécute `bpy` dans la version Blender visée et garde l’environnement Python de travail indépendant du Player. Les opérations sur assets Unity sérialisés passent par les outils de l’éditeur.
4. Pour une heightmap ou un masque, joins les dimensions, l’origine, l’orientation, la profondeur de bits, la plage de valeurs et la seed si elle existe. Vérifie les quatre coins, un point repère et les valeurs extrêmes après import Unity.

## Exemple et validation

Pour contrôler des textures de sous-bois, crée un échantillon comportant une image valide, une image illisible et deux contenus identiques sous des noms différents. Vérifie le signalement et les statistiques, relance l’audit et compare le rapport trié. Lance l’outil depuis un chemin comportant des espaces. Une conversion doit laisser la source intacte si le convertisseur échoue ou produit une sortie inutilisable.

Associe `evoria-blender-pipeline` pour les axes et réglages d’export, `evoria-editor-tooling` pour la modification d’assets Unity importés et `evoria-photorealistic-assets` pour les critères d’admission. [Bibliothèque standard Python](https://docs.python.org/3/library/), [API Python de Blender](https://docs.blender.org/api/current/)
