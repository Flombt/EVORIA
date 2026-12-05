# Déformer par ancrage et échelle

## Distinguer champ de vent et déformation

Utiliser le [champ atmosphérique](../../evoria-advanced-atmosphere-weather-engineering/references/wind-turbulence.md) dans l’espace monde. Identifier moyenne, rafale transportée, turbulence et abri déjà inclus. Échantillonner une fois aux pivots ou aux cellules utiles. Calibrer amplitude, rigidité, amortissement, masse apparente et bras de levier par organe. Comparer les cotes, poses et fréquences de l’asset lors du passage en faible puis forte sollicitation. La vitesse d’air en m/s alimente une charge, puis un déplacement ou angle. Chaque grandeur garde son unité.

Pour une approximation d’angle avec ressort-amortisseur, définir le moment d’inertie apparent `I`, une raideur angulaire `k`, un amortissement `c` et un couple calibré `M(t)` dans une même convention. Le modèle d’essai `I*theta'' + c*theta' + k*theta = M(t)` permet de juger délai, retour et dépassement. Un filtre simple suffit si le retour ne doit pas osciller. Pour une réponse d’ordre un, reprendre [le filtre temporel de la flore](../../evoria-advanced-forest-flora-engineering/references/environment-response.md#vent-et-contact). Vérifier pas de temps, neutralisation et bornes. Garder la calibration artistique identifiable et réserver rupture et dommages à leur scénario dédié.

## Respecter les attaches

Appliquer d’abord la flexion à l’axe porteur, puis composer les rotations locales des branches, rameaux, pétioles et limbes. Le tronc réagit faiblement au vent modéré. Une feuille porte un pivot à son attache et peut plier ou vriller autour de l’axe propre. La racine, le pied du brin et les attaches de grimpantes restent fixes dans le repère du support. Préserver la continuité entre organes. Séparer axes par pied pour les arbustes. Sur un axe aquatique, employer la réponse au courant WAT et le niveau local pour tout blend d’interface.

Réemployer les profils de pondération ou rigs existants, par exemple [saule](../../../../Tools/Blender/Trees/willow_wind.py) et [chêne-liège](../../../../Tools/Blender/Trees/cork_oak_wind.py), après lecture des noms, dépendances et repères. Dans Blender, choisir rig, drivers, Animation ou Geometry Nodes via le coordinateur. Préférer un réglage de démonstration éditable dans la source et conserver une pose neutre. Un même profil et de petites variations d’instance évitent des centaines de rigs uniques.

## Contrôler de près et en mouvement

Vérifier repos, brise, montée d’une rafale, changement de cap et retour. Poser deux repères sur le même trajet du front pour mesurer le délai. Comparer base, attache du pétiole et extrémités, puis vérifier un changement de fréquence et de LOD pendant la rafale. Au loin garder phase, déplacement global et enveloppe, réduire les détails d’oscillation et la fréquence seulement si l’apparence reste stable. En intégration HDRP demandée, reprendre le [guide vent et LOD](../../evoria-vegetation-engineering/references/production-and-validation.md#vent-visibilité-et-coût) pour le contrôle des passes, du culling et des coûts.
