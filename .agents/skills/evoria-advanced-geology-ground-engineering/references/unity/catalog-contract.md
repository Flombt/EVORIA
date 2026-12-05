# Gérer le catalogue et ses liens Unity

Le [catalogue JSON](../catalog-index.json) porte les métadonnées de recherche et le statut. L’[index lisible](../catalog-index.md) en est une vue produite à partir du JSON. L’[annexe](../source-catalog.md) conserve les 152 entrées d’origine. Un dossier de référence associe un ID immuable, nom français, alias anglais, catégorie, priorité, visuel et usage de l’annexe, parent(s), échelle, compatibilité de profils, sources, tests et chemins relatifs d’une paire README/PROMPT.

| Registre | Données |
|---|---|
| Recherche GEO | Groupe, ID, alias, type, priorité, parent, échelle, usage, profils et preuves documentaires. Les chemins sont relatifs à `references/`. |
| [Profil d’asset](../../assets/asset-profile.template.json) | Unités, dimensions, axes structuraux, a/b/c, classe et rondeur si pertinentes, matière, variantes, ancrages, rotations et tags de sol. |
| [Manifeste](../../assets/asset-manifest.template.json) | Chemins et GUID réels, sources et droits, auteur, preuves d’image, LOD, mesures, état, date et rapports. Utiliser `null` pour propriétés à relever et liste vide lorsque rien n’a été produit. |
| [Profil de carte](../../assets/map-profile.template.json) | Parents autorisés, champs lus et propriétaires, épaisseurs, axes de structure, dépôt, exclusions et compatibilités. Données de conception distinctes de l’état dynamique. |
| [Registre du dépôt](../../../../../docs/ASSET_REGISTER.md) | Assets effectivement introduits, provenance/licence, chemins EVORIA et restrictions. |

## Rechercher

```powershell
rtk proxy python .agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py find "galet" --profile valley-granitic --status Planned
rtk proxy python .agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py find --category 07 --scale "16–"
rtk proxy python .agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py show GEO-106
```

Les filtres `--lithology`, `--usage`, `--scale`, `--category` et `--status` se combinent avec le nom ou l’alias. `--profile` retient preferred et conditional par défaut. Ajouter `--compatibility` pour choisir les statuts de compatibilité affichés.

## Étendre et mettre à jour

1. Réserver un ID après le dernier, par exemple GEO-153, et une catégorie appropriée. Les entrées d’origine et leur annexe restent stables. Un doublon de nom peut être résolu par alias et précision de source.
2. Ajouter la paire au dossier `catalog/<catégorie>/GEO-...-<alias>/`, et créer l’entrée JSON et liens fiables. Identifier la source, le profil, les traits spécifiques et le cas de validation. Employer le [modèle de prompt](../../assets/production-prompt.template.md).
3. Mettre à jour la date de l’entrée après changement vérifié. Statuts — Planned, Research, Modeling, Material, Integration, VisualReview, Approved, Blocked. Pour Approved, vérifier l’admission Blender et Unity et relier les résultats avérés. Joindre un rapport daté si la demande en prévoit un. L’automate ne transforme jamais une fiche en Approved.
4. Exécuter `geo_catalog.py index --write`, inspecter le diff, puis `geo_catalog.py validate`. Les autres commandes lisent les fichiers. [RG-42](../validation/scenarios.md#rg-42) L’ID et les chemins guident la découverte, sans charger une classe par asset.
5. Dans Unity, mapper l’ID au GUID du prefab, matériau ou Terrain Layer et à sa vignette. Réutiliser les données ScriptableObject déjà en place si un importeur le permet. Un futur navigateur peut filtrer l’index par catégorie, matière parent, taille, usage, profil, biome et statut. Le scatter consomme les profils et les contrats de terrain. Le JSON constitue déjà un point de lecture sans dépendance de l’éditeur.

Les critères d’admission sont dans [l’audit](../validation/visual-geological-audit.md) et le [laboratoire](../validation/rock-laboratory.md). Les chemins Markdown sont résolus dans le dépôt et les images lourdes suivent le registre et les attributs Git LFS.
