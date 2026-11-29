# Tree Studio et Tree Laboratory

## Préparer le futur atelier

Tree Studio affiche une copie de travail de la fiche d’espèce, des paramètres de taille, d’âge, de racines, de branches, de matière et de microhabitats. Offre aperçu de seed, comparaison de variantes, isolation des organes et plusieurs lumières ou états météo. Affiche hiérarchie, ancres, colliders, poids de vent, masques de milieu, LOD, triangles et passes. Détecte jonctions ouvertes, racines flottantes, intersections, feuilles inversées, normales, UV et échelles. Enregistre le profil et la version du générateur. Applique les opérations voulues avec sérialisation et Undo Unity, en conservant les retouches et GUID. [Outils d’éditeur Evoria](../../evoria-editor-tooling/SKILL.md) · [Génération](procedural-tree-generation.md)

## Fixer les repères et l’éclairage

Le premier laboratoire utilisable est `Assets/_Project/Scenes/TreeLaboratory.unity`. Il contient le chêne vétéran, ses quatre LOD, un sol d’essai et six conditions lumineuses. Les captures et le benchmark Windows relèvent du prefab et du build de laboratoire. Partir de leurs résultats pour adapter les scénarios ci-dessous à un nouvel arbre. [Pipeline du chêne](../../../../docs/art/trees/PIPELINE.md) · [Preuves du laboratoire](../../../../docs/validation/trees/TREE_OAK_HERO_01.md)

Dans la future scène, pose une origine locale à chaque tronc. Utilise l’inspection macro à 10 et 50 cm du point d’intérêt, puis des poses à 2, 10, 50 et 250 m pour les autres échelles. Prends 1,65 m au-dessus du sol pour la vue de parcours. Pour une coupe ou vue haute, pose un repère nommé avec position et orientation. À chaque station, fixe un azimut de face et un azimut latéral, puis la trajectoire d’approche/recul. Propose ciel diffus, soleil latéral et contre-jour avec hauteur solaire nominale de 35° pour les images témoins. Enregistre réglages exacts et exposition fixe. Note état météo, densité, seed, détails présents et mesures dans le [rapport d’audit](../assets/templates/tree-audit-report.md).

| Nº et station | Paramètres et observation attendue |
|---|---|
| 1 · Racines apparentes | Coupe de l’axe enfoui–émergé–enfoui et deux mesures de contact. Vue proche et latérale, volume et transition crédibles. |
| 2 · Déracinement | Deux orientations de motte avec terre, racines rompues et dépression. Contrôler raccord et sous-face à 50 cm et 2 m. |
| 3 · Contreforts | Profil tropical avec vue à 90° et coupe de deux lames. Vérifier départ au tronc, épaisseur et ancrage. |
| 4 · Racines aériennes | Exemple avec axes suspendus et axes au sol, vue de silhouette et macro. Comparer jonction et différenciation. |
| 5 · Racines immergées | Même géométrie sous deux niveaux enregistrés. Vérifier portions exposées, wetness et reflets au passage. |
| 6 · Site rocheux | Contrôler ancrage et fissures sur une pente avec deux coupes de contrôle. Rejouer sans les retouches pour voir leur apport. |
| 7 · Écorces | Trois familles de relief et deux angles lumineux. Calibrer largeur de motifs et répétition à 10 cm, 50 cm et 2 m. |
| 8 · Liège | Comparer sujet intact et variante en régénération, avec sécheresse et humidité. Vérifier épaisseur, fissure et transition. |
| 9 · Feuille en contre-jour | Même feuille de face et arrière sous la même source. Inspecter épaisseur, nervures, ombres et mips. |
| 10 · Mousses | Deux zones d’humidité et orientation semblable. Contrôler relief du tapis, teinte et continuité de distance. |
| 11 · Lichens | Trois types de thalles en éclairage rasant. Contrôler silhouette, bord et nature du support. |
| 12 · Champignons | Deux âges et deux supports exposés. Photographier dessus et dessous, vérifier attaches et formes. |
| 13 · Cavités | Observer à trois angles et en coupe. Vérifier profondeur et parois en lumière latérale, puis état avec eau. |
| 14 · Colonie d’abeilles | Comparer calme et activité courte, avec et sans détail macro. Vérifier entrée, cire si visible, vols et son. |
| 15 · Nid d’oiseau | Deux états de nid, site et espèce enregistrés. Vérifier support et pose sous vent. |
| 16 · Toile | Entre deux ancrages avec rosée puis sèche, soleil latéral et déplacement. Vérifier fils, scintillement et continuité. |
| 17 · Bois mort | Tronc sur pied, souche et tronc couché avec variantes de dégradation, lire surfaces et contact. |
| 18 · Résine | Comparer état frais, étiré et ancien sur même fissure. Contrôler épaisseur, attache et trajet. |
| 19 · Pluie | Essai sec, averse de 30 s, reprise de vue après arrêt et séchage. Observer interception, écoulement et matériaux. |
| 20 · Neige | Trois niveaux de dépôt prescrits, puis fonte. Comparer couverture, volumes, charge et gouttes. |
| 21 · Vent | Brise, rafale de 3 s puis récupération. Vérifier héritage et phases, bounds, nids et ombres. |
| 22 · Saisons | Même seed à quatre phases, puis lecture continue de la transition. Vérifier chronologie propre à l’espèce et dépôts au sol. |
| 23 · LOD | Traverser seuils trois fois au même FOV, puis pivot à 90°. Comparer silhouettes et ombres, noter positions et coûts. |
| 24 · Forêt dense | Même seed et parcours de 60 s, deux densités annoncées et profils comparés. Relever p95 CPU/GPU, draw calls, overdraw et mémoire dans un build identifié. |

## Prévoir les scènes de référence

Prépare des configurations distinctes pour chênaie ancienne, forêt de bouleaux, forêt de conifères, oliveraie, bois de chênes-lièges, jungle tropicale, mangrove et forêt montagnarde neigeuse. Enregistre essences, état des supports, paramètres et placements propres à chacune. Les benchmarks ci-dessus spécifient de futures scènes et ne constituent pas des résultats de production. Les preuves réelles rejoignent [VALIDATION.md](../../../../docs/VALIDATION.md). [Audit](tree-quality-audit.md) · [Performances](tree-performance.md)
