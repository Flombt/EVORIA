# Inventaire arboricole du dépôt principal

Relevé de lecture seule le 1er décembre 2026. Le [JSON par ID](inventory.json) consigne les chemins locaux, volumes en octets, pointeurs Git LFS, GUID quand présents, copies de travail, textures, matériaux, builders, rapports et statuts historiques. Les chemins déclarés dans le registre sont contrôlés, notamment les profils de diffusion et les matériaux nommés du mélèze. Le lot externe du palétuvier contient des cartes de surface à examiner, même quand sa source HERO reste à retrouver. Les chemins de la branche principale sont relatifs à la racine. Les chemins des copies distinctes désignent les dossiers observés sur ce poste. Une copie de travail demande sa propre attribution et ses contrôles avant réutilisation.

| Situation constatée | Références |
|---|---|
| Source, FBX et prefab locaux | Chêne et hêtre. |
| Source et FBX locaux, prefab référencé ou à retrouver | Châtaignier, mélèze, olivier, érable sycomore et merisier. |
| FBX local, source HERO principale à retrouver | Séquoia géant et baobab. Les documents et les ressources de bake/locales entrent dans la recherche. |
| Source HERO repérée seulement dans un lot distinct | Banian dans le staging, sapin pectiné dans le lot silver-fir. Préserver ces copies et vérifier leurs dépendances au moment de l’audit. |
| Fiche, rapports ou builders, source HERO à résoudre | Bouleau, pin sylvestre, saule, aulne, chêne-liège, palétuvier et kapokier selon les chemins inspectés. |
| Candidats alpins | Épicéa, arolle et pin à crochets. Profils documentaires, sans admission de production. |

Le [registre](../../../../../docs/art/trees/catalog.json) contient 51 IDs pour 11 taxons, dont variantes Planned. Toutes les clés résolvent vers leur fiche. Les statuts Modeling, Unity Integration et Visual Review constatés restent des états de registre. Les fiches V2 donnent une preuve d’inventaire distincte. Le [catalogue](../catalog-index.md) garde les 18 références effectivement documentées. Les 68 taxons de l’ancien atlas comprennent de la recherche exploratoire.

Les fichiers *.mat et textures listés dans le JSON relèvent des dossiers associés au FBX. L’inventaire en compte 21 et 137 sur les périmètres observés. Ce relevé de fichiers ne révèle pas toutes les liaisons de matériau et de texture. Pour une modification, suivre le [registre des droits](../../../../../docs/ASSET_REGISTER.md), déplier les dépendances dans Blender et vérifier import réel. L’audit du chêne a identifié 17 cartes empaquetées et aucune bibliothèque externe liée. Pour les autres fichiers Blender, leurs nœuds, bibliothèques, textures et caches restent à inspecter par mission. [Audit réel](../../../../../docs/validation/trees/TREE_OAK_HERO_01_V2_READONLY.md)
