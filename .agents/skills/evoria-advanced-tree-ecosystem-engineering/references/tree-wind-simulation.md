# Vent hiérarchique, flexion et rafales

## Définir une pose par axe

Le champ partagé fournit vent monde en m/s, rafales et abri. Passe-le dans le repère objet en tenant compte des conventions d’échelle. Inspire-toi de la traînée qui croît avec vitesse et surface exposée, puis calibre réponse selon rigidité, longueur, masse et architecture. Donne une phase stable par individu pour éviter une forêt synchrone. Applique d’abord au tronc, ensuite avec un retard et une amplitude propres aux charpentières et secondaires, puis rameaux et pétioles. Grandes feuilles, petites feuilles et aiguilles ont des courbes distinctes.

| Support | Réponse et héritage |
|---|---|
| Tronc et charpentières | Pivot ancré, flexion longue et mouvements lents. Les descendants reprennent cette pose. |
| Rameaux et feuilles | Réponse plus rapide, petites flexions et torsions, fréquences compatibles avec les plans à 30 et 60 Hz. Hériter de l’axe et distribuer les phases. |
| Grappes, fruits, neige et eau | Charge et évolution plus lente, mouvement local optionnel pour le premier plan |
| Lianes, toiles, nids et objets suspendus | Points d’ancrage qui suivent la branche, réponse propre et limites de clearance |

## Choisir un chemin compatible

1. Pour une forêt, commence par un shader vertex, des pivots/poids par axe et une fréquence d’analyse de vent bornée. Encode la position du pivot, le poids ou l’identifiant de pivot dans les canaux convenus. Définis la provenance des angles, le repère et l’ordre de composition. Le [segment HLSL](../assets/examples/TreeWindSegment.hlsl) illustre une rotation locale pondérée autour d’un pivot. Pour plusieurs niveaux, les enfants utilisent les transformations parentes.
2. Pour des formes puissamment déformées, estime les normales à partir de la déformation et de ses gradients, ou accepte une approximation localement rigide documentée. Vérifie cohérence des UV d’écorce, ombres, profondeur et vecteurs de mouvement. Pèse chaque arbre en vue et à plusieurs LOD. [HLSL Evoria](../../evoria-hlsl-graphics/SKILL.md)
3. Pour les attaches de contact, utilise la même pose que les branches porteuses. Un rayon local réactif ou une cible amortie suffit à la plupart des mouvements. Réserve quelques degrés de liberté par arbre proche aux branches ou racines réellement jouables. Définis des bounds qui couvrent la déformation maximale.
4. Pour air calme, brise, vent régulier, rafales et tempête, varie amplitude, direction et bande temporelle selon mesure. Les zones sous le vent reçoivent un signal atténué. La rupture future est un état d’événement avec matériau, débris et support, séparé du shader de vent.

Compare une rafale traversant trois arbres de tailles différentes, la récupération après pic et une rotation de caméra au bord d’un LOD. Mesure besoin CPU/GPU, clipping des bounds, ombres et position des attaches. [Neige et charge](tree-snow-ice.md) · [Interactions](tree-interaction-physics.md)
