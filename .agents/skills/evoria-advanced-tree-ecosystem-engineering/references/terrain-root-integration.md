# Terrain, ancrage et adaptation des racines

## Définir les entrées et le repère

Le terrain fournit altitude, normale, géométrie rocheuse et masques de station disponibles. Relève profondeur utile, rugosité, humidité, zones saturées, berge, érosion, rochers, obstacles et surfaces candidates. Pour une heightmap, consulte une hauteur ou pente en espace monde. Sur falaise, surplomb ou rochers, emploie une interrogation géométrique locale qui choisit la surface réelle. Le fluide fournit les niveaux et l’évolution du rivage. Les trous et surfaces non couvertes demandent un état explicite. [Terrain Evoria](../../evoria-terrain-worldbuilding/SKILL.md) · [Érosion et sédiments](../../evoria-advanced-fluid-engineering/references/erosion-sedimentation.md)

## Générer avec corrections

1. Place le collet par une coupe et quelques échantillons autour du centre. Renseigne la base du tronc et le contact dans le repère du prefab. Le tronc suit son port naturel. Évite de pivoter automatiquement tout l’individu avec la normale d’un seul échantillon.
2. Oriente les axes avec contraintes souples. Un coût spatial peut augmenter dans la roche et près des zones interdites, tout en préférant un substrat ou une fissure documentée. Limite la courbure entre segments et la distance maximale d’un détour. Applique les règles de biome comme plages, puis utilise des ancres éditables pour les parti-pris du sujet.
3. Classe les anneaux le long d’une racine à partir de la position de l’enveloppe, pas seulement de son centre. Sur une zone peu pentue, compare `y_c ± r_vertical` à la hauteur de sol. Pour les volumes fermés, une distance signée échantillonnée sur le contour gère mieux les pentes et changements d’axe. Distingue partie enterrée, part émergente, pont volontaire et segment qui flotte par erreur.
4. Intègre le sol avec transitions de profondeur, masque d’humidité, litière et éventuellement retouche de berge. Garde les retouches dans une couche identifiée. À la régénération, reprends les ancres, exclusions et règles du terrain enregistrées.
5. Pour le QA, affiche tracé, points d’appui, direction, espace d’oscillation et échantillons en erreur. Inspecte coupe, silhouette et collisions. Rejoue une prairie profonde, une pente rocheuse et une rive érodée avec mêmes espèce et stade.

Choisis des tolérances en mètres adaptées à la plus petite géométrie inspectée. Vérifie les jonctions du collet, les interférences d’obstacle et les contacts qui restent présents après LOD. Les arches et sections suspendues attendues sont marquées dans la fiche. [Racines apparentes](exposed-roots.md) · [Arbres et joueur](tree-interaction-physics.md) · [Audit](tree-quality-audit.md)
