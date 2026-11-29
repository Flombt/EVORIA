# Colonies d’abeilles, guêpes et frelons

## Choisir le type d’habitat

| Structure | Lecture graphique |
|---|---|
| Colonie d’abeilles dans une cavité | Ouverture, parois et trajectoires d’entrée/sortie. Les rayons internes apparaissent uniquement sous un angle ou dans une ouverture qui les révèle. |
| Rayon naturel | Plans de cire et alvéoles de tailles et profondeurs crédibles pour l’échelle. Bords irréguliers, cellules ouvertes et operculées et secteurs de miel lorsque visibles. |
| Essaim temporaire | Masse d’insectes en grappe et activité autour du point d’accroche. Le contexte exact décide des structures visibles. |
| Ruche artificielle | Objet de fabrication et histoire de site justifiant sa présence. Vérifier provenance et droit des ressources. |
| Nid de guêpes ou de frelons | Type de support et enveloppe propres au taxon, souvent matière fibreuse pour des nids papyracés. Les espèces et sites n’ont pas la même forme ni la même visibilité de l’ouverture. |

Pour une colonie d’`Apis mellifera` dans un arbre, la cavité et les feuillets de cire sont des références utiles. Note l’espèce et l’état du site. Emploie des données d’histoire naturelle pour dessiner une coupe, et garde la gestion des insectes dans la simulation de faune. [Seeley et Morse, étude de nids d’abeilles](https://link.springer.com/article/10.1007/BF02223477)

## Construire et animer un effet

Modélise un petit ensemble d’alvéoles géométriques pour le gros plan, bake l’alvéolage fin et module l’aspect de la cire. Le miel visible suit épaisseur et transmission. En cas de goutte, laisse le moteur de fluides choisir viscosité et repli. Pour un nid de papier, calibre couches, plis et point d’attache, selon une référence distincte.

Définis une entrée, un tunnel d’approche dans le repère de l’axe et des atterrissages sur écorce, fleurs ou branches. VFX Graph ou instances animées peuvent assurer les petits vols. Garde quelques trajectoires déterministes qui respectent les murs et les phases d’activité. Agrège le bourdonnement à une source ou zone. Compare état calme, approche et distance de simplification. [Viscosité du miel](../../evoria-advanced-fluid-engineering/references/viscous-fluids.md) · [VFX Evoria](../../evoria-vfx-graph/SKILL.md) · [Audio](tree-audio.md)
