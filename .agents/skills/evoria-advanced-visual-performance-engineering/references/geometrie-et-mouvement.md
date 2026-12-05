# Géométrie, instances et mouvement

## Partager avant de multiplier

Construire quelques prototypes qui gardent les variantes anatomiques utiles. Utiliser des meshes liés, des instances de collection ou `Instance on Points` et faire varier choix, transformations et attributs. Partager les matériaux, images et groupes compatibles. Faire les opérations de topologie, de subdivision, de normales et de bake sur les sources quand elles s’appliquent à toutes les occurrences. Réserver un objet Blender par occurrence aux seuls éléments qui ont besoin d’un contrôle indépendant.

Garder `Realize Instances` aux branches qui exigent un maillage réel pour une opération topologique, une déformation ou un export demandé. Examiner où les attributs changent de domaine et vérifier leur propagation, notamment identifiant, ancrage, teinte, poids de flexion, transformations et normales. Tester la profondeur d’imbrication sur la version utilisée. Une instance économise des données et de l’évaluation. Sa géométrie visible, sa couverture écran et ses ombres entrent toujours dans le budget. [Instances Blender 5.2](https://docs.blender.org/manual/sl/5.2/modeling/geometry_nodes/instances.html)

Mesurer la soumission des instances dans la vue 3D quand leur nombre domine. Garder les instances existantes et vérifier le coût des données uniques et des occurrences. Si le déplacement des données entre domaines change le résultat du shader, les normales ou les variations individuelles, conserver la représentation originale. Faire les essais de mutualisation sur une unité sûre et comparer les sorties évaluées.

## Garder le détail à sa place

Préserver surfaces visibles en mouvement, silhouettes, plis, arêtes, creux profonds, appuis et raccords. Cibler sur une copie les doublons stricts et les données dont l’absence ne modifie aucun résultat. La décimation, la retopologie et les nouveaux LOD qui risquent de changer la forme, les normales ou les matériaux attendent une mission distincte explicitement autorisée. Dans cette mission, contrôler UV, coutures, normales, pivots, attaches et emprises aux vues utiles.

Pour une variante visuelle explicitement autorisée, vérifier le transfert des fréquences fines compatibles avec des normales, du height ou un relief local. Regarder la silhouette et la lumière rasante et employer le displacement évalué là où la profondeur réelle est requise. Ajuster sa tessellation au secteur utile. Conserver les cartes effectivement consommées par le matériau et les masters. [Retopologie et UV](../../public/blender-retopology-uv/SKILL.md) · [Bake](../../public/blender-texture-baking/SKILL.md)

## Séparer distribution et animation

1. **Sources.** Définir profils, matériaux, variantes et géométries partagées. Utiliser un groupe de nœuds commun avec entrées éditables. Appliquer booléens, opérations de topologie et subdivisions là où le nombre d’éléments reste borné.
2. **Placement.** Générer les points et appuis avec une graine, des coordonnées et des identifiants stables. Limiter raycasts, proximités et sélections aux supports et masques utiles. Stocker les résultats réellement invariants si leur invalidation est maîtrisée. Vérifier les timings quand une branche est désactivée et garder les variantes inutilisées hors de l’évaluation.
3. **Mouvement.** Faire dépendre du temps la flexion, les phases ou les effets requis en conservant la distribution et les ancrages. Partager le champ de vent en respectant rigidités, décalages et mouvement des organes. Tester une animation par classe ou touffe avant de matérialiser tous les brins. Choisir la déformation paramétrique ou le cache approprié lorsque des copies de maillage par frame gonflent le fichier. Préserver la boucle et les dépendances existantes.
4. **Caches.** Noter entrées, résolution, repère, topologie, version, cadence et plage qui conditionnent la validité. Recalculer la partie invalidée lorsque ces données changent. Préserver les chemins relatifs. Une suspension de simulation en navigation reste réversible et indépendante du mouvement livré.

Comparer une mise à jour de la caméra et un changement de frame sur l’échantillon pour vérifier que les traitements statiques ne se répètent pas. Les méthodes de Geometry Nodes locales donnent les sockets et fonctions compatibles avec le poste. [Geometry Nodes](../../public/blender-geometry-nodes/SKILL.md) · [Simulation](../../public/blender-simulation/SKILL.md#choose-the-solver) · [Vent EVORIA](../../evoria-wind-vegetation-physics/SKILL.md)
