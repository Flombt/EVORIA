# Import, matériaux et assemblages Unity HDRP

Utiliser ce parcours pour un export ou une intégration Unity demandés selon le [standard Model First](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

## État des versions à rapprocher

Observations du 1ᵉʳ décembre 2026 dans la copie inspectée.

| Preuve | Valeur |
|---|---|
| `ProjectSettings/ProjectVersion.txt` | Unity `6000.2.13f1` |
| `Packages/manifest.json` | HDRP demandé `17.6.0` |
| `Packages/packages-lock.json` et HDRP présent dans `Library/PackageCache` | HDRP résolu localement `17.2.0`, Core RP et VFX Graph `17.2.0` selon le verrou |
| README et pipeline graphique | Unity `6000.6.2f1` et HDRP `17.6.0` documentés |
| Installations Unity repérées | `6000.2.13f1` et `6000.6.2f1` |

Avant une production Unity, lire ces trois fichiers et le package effectif, noter la branche et l’état de travail, puis utiliser une copie/éditeur appropriés. Un changement de version ou la réécriture du verrou est une intervention de projet à part entière. Les guides ici décrivent des chemins conditionnels. [Version](../../../../../ProjectSettings/ProjectVersion.txt) · [Manifest](../../../../../Packages/manifest.json) · [Verrou](../../../../../Packages/packages-lock.json) · [Pipeline](../../../../../docs/GRAPHICS_PIPELINE.md)

## Choisir la livraison

| Demande | Livraison minimale utile |
|---|---|
| Lithologie/minéral | Source de matière et cartes, HDRP/Lit ou matériau équivalent, témoin de comparaison. FBX de témoin uniquement si utile dans Unity. |
| Bloc, galet visible, module rocheux | .blend, mesh optimisé, matériau partagé, prefab avec pivot/LOD, collider justifié et catégorie d’identifiant. |
| Granulat, sol, sentier, sédiment | Cartes et Terrain Layer pour étendue, patch maillé quand les reliefs proches le demandent. Favoriser collider de surface. |
| Affleurement et berge | Kit de raccord, repères structuraux, pièces terminales, mesh et collisions ciblées. Adapter niveau et ancrages au terrain. |
| Assemblage écologique | Prefabs et matériaux des partenaires référencés, support distinct et masques, attaches et volumes d’exclusion. |

## Aller-retour

1. Vérifier 1 m par unité, axes, pivot, transforms, UV, tangentes, données de vertex, bounds, segments LOD et la liste d’objets. Appliquer le preset FBX validé lorsque pertinent. Utiliser un étalon asymétrique de 1 m et vérifier les transformations en Unity après import. Distinguer textures Blender de la reconstruction du graphe HDRP.
2. Assigner un matériau parent par phase utile, éviter des slots pour les simples variantes. Contrôler compression et mipmaps par plateforme, type Normal Map, sRGB Base Color et import linéaire des masques. Ouvrir les cartes une par une puis la combinaison. Vérifier les passes dans Frame Debugger et les variantes réelles par profil. [Cartes 17.2](../sources.md#unity-mask-172) · [Cartes 17.6](../sources.md#unity-mask-176)
3. Ajouter Terrain Layers selon les étendues retenues. `HDRP/TerrainLit` existe dans le cache HDRP observé. Vérifier dans le package résolu l’assignation des canaux/remaps, `Tile Size`, limites de couche, height blending, options decal et coût au rendu. Choisir Layered Lit ou Shader Graph uniquement si le besoin d’un mesh ne convient pas à l’option native testée. [Terrain Layers](../sources.md#unity-terrain) · [Mélanges et coutures](../materials/terrain-blends.md)
4. Préparer prefab avec petite hiérarchie. Parts de jeu et proxy collision documentés. S’assurer que les `LODGroup` partagent pivot, bounds cohérents et trajectoire d’échelle en écran. Décider static/dynamic selon usage. Laisser au système propriétaire l’eau, le climat et les organismes. Contrôler le tag de contact et les pentes avec la capsule réelle. [Contrats](../environment/contracts.md)
5. Créer et réimporter via l’éditeur ou les API prévues par EVORIA. Conserver chemin et `.meta` existants, vérifier GUID, références et overrides avant/après. Gérer LFS pour les sources et exports volumineux selon les attributs du dépôt. [Réimport RG-41](../validation/scenarios.md#rg-41) · [Git](../../../evoria-github-versioning/SKILL.md) · [Règles](../../../../../AGENTS.md)
6. Ouvrir les plans studio et contexte, tester 10–30 cm lorsque pertinent, et vérifier scène/Player dans la même révision. Contrôler le tri des collections. Le prefab de jeu contient ses renderers, colliders et dépendances utiles. Les caméras, lumières et objets de studio restent dans la scène d’observation. [Contrôle RG-44](../validation/scenarios.md#rg-44) · [Plateau](../validation/white-stage.md) · [Rapport](../../assets/validation-report.template.md)

Sous `Assets/_Project/`, utiliser le chemin déjà adopté par le projet. Si aucun chemin n’est encore établi, proposer `Environment/Geology/` avec sous-dossiers par famille. Publier les modèles Blender vérifiés selon le [standard commun](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#bibliothèque-centrale-des-modèles-3d). Mêmes conventions anglaises et IDs stables pour asset, prefab et manifeste. Documenter les droits et la capture d’admission dans le [registre d’assets](../../../../../docs/ASSET_REGISTER.md).
