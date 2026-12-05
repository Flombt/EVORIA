# Livraison dans Unity 6 HDRP

Utiliser ce flux en `FULL_PIPELINE` pour les opérations Unity demandées. Le [standard Model First](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) définit la livraison Blender courante.

## Formats et chemins par décision

Vérifier [l’état du projet et ses interfaces](project-integration.md) avant le montage. Standardiser un mètre par unité Unity, axe haut Y en scène, noms techniques anglais et namespace C# `Evoria`. Publier la source Blender vérifiée dans sa catégorie selon le [standard commun](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#bibliothèque-centrale-des-modèles-3d). Garder les bakes de travail dans leur espace de production. Les fichiers utilisables dans Unity vont sous `Assets/_Project/Environment/Vegetation/`. Le [registre des assets](../../../../docs/ASSET_REGISTER.md) porte les licences et les preuves. Suivre la structure locale si elle a déjà été décidée au prochain jalon.

1. Importer un export test d’une variante. Valider l’échelle avec réglet et objet asymétrique, orientation, import des normales et tangentes, couleurs de sommets, matériaux remappés, meshes partagés, bounds et éventuelle animation. Un FBX de source peut contenir des objets de préparation. Exporter la liste voulue depuis Blender et vérifier le résultat sérialisé.
2. Créer un prefab plaçable avec un pivot d’ancrage, une définition stable et enfants pour les niveaux de détail et organes facultatifs. Mettre les LOD dans un `LODGroup` si adapté, organiser les seuils selon taille projetée, tester fade et culling. Le pivot des LOD et le bas de la base restent alignés. Tester les deux LOD qui se chevauchent à la transition. Conserver des bounds qui couvrent le mouvement prévu.
3. Lier un ou plusieurs matériaux et atlas partagés. Vérifier la registration du Diffusion Profile dans le contexte HDRP et capturer le revers avec un éclairage arrière. Vérifier clipping et double face dans les passes Depth, Shadow et Motion Vectors. Mettre les proxies de collision et sockets seulement là où la demande ou l’ancrage le justifient. Une plante d’eau garde un profil de surface/fond distinct du mesh.
4. Utiliser le même prefab depuis le laboratoire et une scène neutre, où l’environnement existe ou applique le repli documenté. Encapsuler les entrées dans une référence explicite au consommateur partagé au lieu d’un lien vers un GameObject de test. Ajouter labels de taxon, variante et saison dans les données et les miniatures, conserver la maîtrise des références d’assets.
5. Conserver les GUID des assets existants via l’éditeur ou la mise à jour d’import contrôlée. Versionner les `.meta`, comparer l’état Git et les chemins, vérifier LFS si un binaire entre dans le dépôt. Contrôler que les assets se résolvent après redémarrage, puis reporter les preuves dans le registre et le rapport environnemental. [Processus Git EVORIA](../../evoria-github-versioning/SKILL.md)

## Données versionnées

Un `stable_id` de type `flora-` avec suffixe nominal identifie l’entrée source et demeure stable lorsque le taxon change de traitement. Les `variant_ids` désignent des versions de port, âge ou provenance au sein du profil. Une extension à un nouveau biome ou à un nouveau taxon reçoit un profil et une ligne d’index. Les aptitudes, préférences, restrictions et preuves restent locales au profil et au biome, sans dépendance réseau en Player.

| Contrat | Informations | Point d’intégration |
|---|---|---|
| [Profil de taxon](../assets/species-profile.schema.json) | Identité/rang, taxon accepté éventuel, références par caractère, inconnues, traits, organes, dimensions, phénologie et profils visuel/hydrique/vent/contact/placement | Recherche et préparation d’assets. Voir le [profil d’exemple](../assets/species-profile.example.json) |
| [Manifeste d’asset](../assets/asset-manifest.schema.json) | Source, FBX, variantes, matériaux, textures, prefab et GUID, LOD, validation, état des mesures | Revue, intégration, registre et réimport. Partir du [manifeste](../assets/asset-manifest.template.json) |
| [Index](catalog-index.md) | Recherche rapide, classification, registre de fiches, provenance et ordre de production | Documentation et futur catalogue d’éditeur |

Dans le profil, la provenance décrit la nature de chaque valeur. `verified` associe la source au caractère. `inferred` expose la preuve partielle ou le raisonnement. `art_direction` fixe un réglage révisable de scène. `unknown` et `not_applicable` portent une valeur nulle et un motif. Garder les unités avec la valeur. La diffusion dans Unity peut convertir les sections de profil en classes C# et éventuellement en ScriptableObjects, après validation. Charger seulement les données runtime nécessaires dans le build. Ne pas faire dépendre un prefab de la présence d’un fichier Markdown ou d’une API en ligne.

### Futur Flora Studio

Lire l’index hors runtime. Chercher par taxon, habitat, biome, taille, saison, variante et état. Afficher miniatures, référence de provenance et échantillon d’aptitude et de densité. L’aperçu pose les candidats dans une couche ou collection distincte et résume les exclusions. L’application utilise Undo ou transactions d’édition, version des entrées, dry-run et mise à jour déterministe. Un importer ne recrée pas les assets dont la clé et le contenu sont inchangés. Un test de restauration régénère les liens et compare les GUID. Cette architecture sert de contrat pour une intervention d’éditeur future. [Outils d’éditeur](../../evoria-editor-tooling/SKILL.md)
