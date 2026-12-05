# Source WAT et future intégration Unity HDRP

## Mission de production Blender

Livrer directement le `.blend` qui contient l’animation et les données de mesure. Le type détermine ce qui doit être visible, pas le nombre de livrables. Un `Reach` montre lit, courant et ports, un `Fall` montre approche, lame, impact et reprise, et un `Reservoir` montre surface, bain, niveau et sorties utiles. Les effets, profils, états et interfaces montrent leur comportement sur un support utile dans le même fichier. L’hôte peut être un témoin simple. Les modèles et matériaux des autres domaines sont réemployés lorsque l’observable l’exige.

Ranger la source vérifiée dans `ASSETS_3D_READY/Water/` et appliquer le [standard commun](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#bibliothèque-centrale-des-modèles-3d) aux caches nécessaires. Les données de validation, l’identité et les ports s’inscrivent dans le fichier. Cataloguer l’asset via le [registre des assets](../../../../../docs/ASSET_REGISTER.md) si sa production a été demandée. Utiliser les [gabarits](../modular/ports-and-profiles.md) dans la source et le [standard WAT V2](../production/physics-first.md) pour le périmètre.

## Mission distincte d’intégration

À la demande d’une intégration Unity, reprendre le `.blend` et son contrat. Vérifier la version exacte, les réglages HDRP du projet et les [requêtes de surface et replis](hdrp-and-queries.md). Préserver autorités de lumière, physique, météo et propriétés locales. Choisir un backend selon les observables retenus. Refaire les mêmes tests de dimensions, de trajectoire, de cotes, de transparence et de continuité dans le Player si demandé.

- Le FBX convient aux solides et maillages compatibles. Contrôler échelle, pivot, normales, UV et slots à l’import. Blender conserve les graphes, les données physiques et leurs caches. Une topologie animée et une simulation volumique demandent une méthode distincte.
- Alembic ou VAT s’évaluent lorsque la méthode validée justifie la dépendance et le coût. Vérifier contraintes de topologie, précision, fluidité et mémoire sur la cible. Un shader et une géométrie runtime peuvent restituer l’observable à un coût inférieur. Les textures auxiliaires suivent le champ et les normes de couleur du moteur.
- Les objets de jeu autorisés gardent leurs colliders, ports et emprises. Placer les ressources approuvées sous `Assets/_Project/Environment/Waterways/<Famille>/<ID>/`. Tester le composant de jeu dans une scène neutre et avec ses voisins autorisés. Garder les GUID et `.meta` existants, vérifier Git LFS pour les nouveaux binaires convenus.

## Bibliothèque de pose

Le futur catalogue de pose lit l’identité, les paramètres, dimensions, types, état, emprise et dépendances des modules. Il choisit des ressources approuvées et vérifie les contraintes. Les caches sont identifiés en tant que dépendances. Les médias historiques peuvent être consultés au besoin. [Catalogue](../index.md) · [Assemblage](../modular/assembly.md)
