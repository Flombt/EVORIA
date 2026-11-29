# Collisions du corps et marge de la caméra

## Protéger deux volumes

Le moteur déplace la capsule invisible et définit le support. Les yeux et leur plan proche forment une autre enveloppe. Un bob ou sway peut rapprocher la vue d’une paroi alors que la capsule reste valable. Sur la Fondation, le plan proche vaut 0,05 m et le plan lointain 500 m. Vérifie le frustum au ratio réellement rendu, notamment en ultrawide et lors des changements de FOV.

Pour une projection perspective symétrique, un plan proche de distance `n` a pour demi-hauteur `n tan(FOVv/2)` et demi-largeur `aspect × demi-hauteur`. Un contrôle conservateur à l’œil peut prendre un rayon couvrant les coins du plan. Une boîte mince placée au centre du plan proche et orientée avec le regard est plus précise si nécessaire. Pour un décalage optique, une caméra physique ou une projection asymétrique, calcule les coins effectifs. Réduire fortement le near clip peut atténuer un symptôme à l’écran et modifie la précision de profondeur selon la plateforme. Qualifie le contact lui-même avant un changement de clipping. [Caméras physiques Unity](https://docs.unity.com/en-us/engine/6000.6/manual/cameras/physical)

## Appliquer une correction stable

1. Construis une pose de base qui reste valable dans les couloirs, sous les branches solides et au bord du terrain. Calcule ensuite la pose avec offsets secondaires. Utilise le masque des solides, exclus le rig et les triggers et traite la végétation souple par son propre contrat.
2. Teste le chevauchement au départ. Pour une translation, balaie le volume vers la candidate et termine avant le premier contact avec une marge. Un cast seul peut manquer un chevauchement initial. Avec un regard qui tourne près d’un obstacle, vérifie également les coins ou le volume du near plane à la nouvelle orientation. [CapsuleCast Unity 6.6](https://docs.unity3d.com/6000.6/Documentation/ScriptReference/Physics.CapsuleCast.html)
3. Réduis l’offset qui pénètre immédiatement. Lorsque la marge revient, augmente le poids de la couche progressivement et avec hystérésis si la géométrie est rugueuse. Garde le regard de base prioritaire et évite un saut d’épaule pour résoudre un petit bob. Si la pose de base devient invalide après téléportation ou changement de zone, demande une pose sûre au moteur plutôt qu’un offset permanent.
4. Pour se relever, teste hauteur, centre et rayon de la capsule cible avant de la modifier. Contrôle la région supérieure et la transition visuelle. Teste des plafonds inclinés ou légers débords, pour lesquels une simple verticale au centre est insuffisante.
5. Si un collider simplifié laisse dépasser le maillage visible près de l’œil, corrige la géométrie de collision ou adapte un masque de proximité autorisé. Inspecte le Frame Debugger ou la profondeur lorsque l’artefact correspond à un plan proche ou à un rendu cutout.

Éprouve mur long, angle rentrant, tronc, rocher mince, branche basse et vue rasante vers le sol. Teste au repos, en rotation sur place, en longeant et avec plusieurs offsets actifs. Mesure la pénétration et la variation de l’offset correctif, puis regarde la vue réelle. [Locomotion](first-person-controller.md) · [Végétation proche](vegetation-interactions.md) · [Diagnostic](debugging-tools.md)
