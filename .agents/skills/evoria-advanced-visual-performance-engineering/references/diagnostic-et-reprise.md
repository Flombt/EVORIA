# Diagnostic, budgets et reprise

## Isoler le goulot

Partir du symptôme observé. Fixer la zone, la version Blender, le moteur, le backend et le GPU, la taille du viewport, la frame et les réglages d’aperçu pertinents, dont échantillonnage et débruitage. Journaliser brièvement l’opération chronométrée et le pic, en distinguant première ouverture et répétition avec cache.

| Symptôme | Contrôle ciblé |
|---|---|
| Ouverture lente, pagination ou crash | Comparer RAM physique, mémoire Blender et mémoire GPU dédiée au repos, à l’ouverture et pendant l’opération. Examiner dépendances, textures, caches, compilation et journaux. Distinguer mémoire GPU dédiée, mémoire partagée et autres processus. |
| Changement de frame lent | Comparer le changement de frame au mouvement de caméra. Isoler modificateurs, Geometry Nodes, animation, solveurs et entrées/sorties de cache. Vérifier si une distribution invariante est recalculée. |
| Navigation lente ou à-coups | Comparer au même cadrage les modes solide et matière pour isoler des hypothèses. Examiner dépendances, ombres, transparence, surdessin alpha, structures d’accélération, rayons secondaires, volumes et shaders selon le moteur. |
| Surcoût au placement | Séparer objets, maillages uniques, exemplaires et profondeur d’instanciation. Distinguer triangles des sources, triangles évalués après modificateurs et estimation des triangles représentés ou effectivement visibles. Relever le périmètre et les limites de chaque compteur. |

Employer d’abord les statistiques Blender, la feuille de calcul et les timings de nœuds disponibles, puis une mesure de graphe ou de texture sur un échantillon borné. Les timings de nœuds indiquent un ordre de grandeur. Pour du bpy, vérifier le RNA et le depsgraph de la version utilisée. Sur une copie réduite et déjà stable, le [compteur public](../../public/blender-game-optimization/scripts/mesh_stats.py) peut aider via `--objects` avec quelques noms vérifiés. Il appelle `to_mesh()` sur les objets sélectionnés. Garder cette opération hors d’une scène dense ou non diagnostiquée. Le compteur estime des coûts sur les objets échantillonnés et ne traverse pas toutes les occurrences. Libérer les maillages temporaires avec `to_mesh_clear()`, y compris si le comptage échoue. Pour les textures, distinguer inventaire, estimation et résidence GPU. [Geometry Nodes 5.2](https://docs.blender.org/manual/id/5.2/modeling/geometry_nodes/performance.html) · [Mémoire des textures](materiaux-et-textures.md#dimensionner-les-textures)

## Budget et garde-fou

Le poste de référence dispose d’un Core Ultra 7 255HX, de 32 Go de RAM et d’une RTX 5070 Ti Laptop de 12 Go de VRAM dédiée. La marge sert au système, à l’affichage, aux autres applications et aux allocations transitoires. Les profils modestes (16 Go/6 Go) et intermédiaires (16–32 Go/8 Go) sont des hypothèses à valider. Fixer les budgets sur l’unité, sa densité, sa représentation et la zone visible cumulée. Choisir des limites de triangles, textures et temps par usage après mesure du coût dominant.

Sur le poste de référence, surveiller vers 75 % de la RAM physique ou VRAM dédiée consommée et suspendre les augmentations de charge non indispensables à l’approche de 85 %. Les seuils sont réglables selon le poste et les pics observés. Conserver une marge pour le pic de l’opération suivante, y compris si les valeurs au repos sont basses. Pagination, dépassement GPU, instabilité ou marge insuffisante justifient un retour à l’échantillon, même sous les seuils.

Avant une hausse sensible de densité, une réalisation d’instances, un bake ou un domaine plus lourd, vérifier le pic estimé à partir d’une petite unité et sa marge. Sur le poste Windows/NVIDIA, le [garde-fou mémoire](../scripts/check_memory.py) prend une mesure ponctuelle, avec une projection optionnelle issue de l’échantillon. Lancer depuis la racine du dépôt.

```powershell
rtk proxy python .agents/skills/evoria-advanced-visual-performance-engineering/scripts/check_memory.py
```

Ajouter `--extra-ram-gib` ou `--extra-vram-gib` avec l’incrément au pic estimé. `--warn-percent` et `--pause-percent` ajustent les seuils. Plusieurs cartes NVIDIA demandent `--gpu-index` pour identifier la carte Blender. Les résultats décrivent la charge totale de la machine ou de la carte au moment de la mesure. Relever le pic et les processus avec le moniteur local. Sur un autre système ou si une mesure manque, contrôler avec le moniteur disponible et indiquer les valeurs inconnues. [RAM physique Windows](https://learn.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-globalmemorystatusex) · [Mémoire GPU NVIDIA](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

| Code | Suite |
|---|---|
| 0 · Sous les seuils observés | Continuer à l’échelle justifiée par la marge, en tenant compte des pics si la projection manque. |
| 10 · À surveiller | Mesurer un petit incrément et garder un point de reprise. |
| 11 · Pause | Reporter l’augmentation, isoler la zone ou corriger la représentation. |
| 12 · Mesure indisponible | Vérifier le poste ou l’outil local avant un essai à risque. |

## Protéger la reprise

- Préserver l’original, les GUID, les liens relatifs, caches, textures, bibliothèques liées et les réglages qui définissent le résultat. Sauvegarder la copie de travail, la graine, les paramètres et le dernier état validé avant une opération coûteuse. Garder les masters ou collections lourdes isolables. Vérifier le coût d’ouverture réel des dépendances visibles ou masquées.
- Après une interruption, lire le journal, rouvrir le dernier fichier stable en mode léger, isoler la collection ou le chunk en cause et ne reprendre qu’une petite zone. Restaurer les caches seulement si entrées, résolution, cadence, topologie, version et plage correspondent. Conserver les réglages système, pilotes et délais GPU. Le garde-fou informe la décision, sans agir sur Blender ni sur ses sauvegardes.
- Comparer la révision sur le goulot et les observables qui comptent. Vérifier la réouverture et les dépendances depuis la destination avant toute admission dans `ASSETS_3D_READY/`. [Standard commun](../../../../docs/art/PERFORMANCE_STANDARD.md#livrer-et-vérifier)

## Prairie de référence de 6 × 6 m

L’[assemblage V2](../../../../ASSETS_3D_READY/Grass/EVORIA_ULTRA_DENSE_GRASS_FLOWER_SOIL_TEST_V2.blend) est la référence graphique. La V3 a été écartée après les écarts visibles à l’ouverture. Ses réductions de triangles ne valident aucune méthode d’admission. Le [registre](../../../../docs/ASSET_REGISTER.md#révisions-exclues-du-placement-procédural) conserve son statut.

Identifier séparément la charge du vent et des appuis, le premier calcul du relief et le coût de dessin. Comparer les changements d’image à chaud et le premier calcul après chargement. `Scene.frame_set()` évalue tous les calques de sa scène. Lors d’un essai local, noter si le chronométrage inclut l’affichage ou seulement le graphe. [API Blender](https://projects.blender.org/blender/blender/pulls/133536)

Le relief invariant de la prairie peut utiliser un cache de la géométrie évaluée avec ses normales, attributs et matériaux. Garder un passage explicite vers la source procédurale pour l’édition. Mesurer la lecture du fichier et le premier changement d’image ensemble avant d’adopter un cache plus volumineux. Vérifier séparément le coût d’affichage de la vue entière, que le cache du relief ne réduit pas nécessairement.
