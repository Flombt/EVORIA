# Admettre un sol dans la bibliothèque EVORIA

## Inspection dans Blender

Utiliser [PREVIEW_SOIL](../../evoria-advanced-lighting-engineering/references/blender-asset-preview.md#inspection-des-sols) dans la scène d’aperçu EVORIA. Sélectionner la collection portant uniquement la terre, les clastes et les organiques du substrat lors de la configuration d’une parcelle mixte. Les couches diffus, latéral et rasant isolent le sol dans ce cas. L’ensemble reste disponible. Alterner les lumières à exposition, matière et cadrage comparables. L’ouverture et les caméras de revue se règlent depuis l’aperçu indépendant.

Placer la vue macro à environ 5–20 cm au-dessus de la vraie surface, dans une zone représentative avec repère de taille. Regarder à hauteur humaine, vers 1,65–1,75 m, pour les proportions, le couvert et les raccords. Si la vue réduit ou lisse les grains, contrôler résolution du viewport, anti-aliasing, clipping et niveau de détail. Basculer temporairement en qualité détail ou en solide. Employer une source latérale ou rasante et tourner la vue pour confirmer parallaxe, cavités et appuis. Conserver un aperçu interactif fluide pour l’ouverture.

### Vérifications essentielles directement dans Blender

| Vérification | Critère d’admission |
|---|---|
| Réouverture et sol nu | Le maître s’ouvre avec ses ressources et paramètres. Le couvert peut être masqué sans déplacer le cadrage ni modifier la matière. La matrice convainc seule en macro. |
| Structure physique | En solide et en rasante, les plans de rupture, grains, mottes, pores et débris utiles prennent du volume et suivent leur parent. L’ombre se déplace avec la lumière et révèle une vraie profondeur. Corriger la pâte lisse, les bosses répétées et les fins détails artificiellement grossis. Un état plastique documenté peut avoir une peau lisse de manière localisée. |
| Matières et inclusions | Les tailles et fractions s’enchaînent. Les pierres émergent de la matrice et gardent leurs contacts, teintes et rugosités locales. Les nuances et variations d’humidité correspondent aux phases. Regarder à la même exposition et réorienter la lumière. |
| Appuis et végétation | Après réactivation du couvert, vérifier les racines, collets, brins et limites de trouées sur la géométrie évaluée. Corriger flottement, forte pénétration ou coupure artificielle. |
| Raccord et échelle | Sur deux parcelles compatibles, examiner altitude et normales de bord, transition de composition, taille des grains et propriété des instances. Le raccord reste discret avec et sans couvert. |
| Édition et coût | Le maître garde des réglages accessibles et une vue de revue utilisable. La géométrie et les ressources adaptées se partagent entre usages. |

Les comptes d’objets et les noms de collections servent au diagnostic. La validation porte sur la lecture réelle du modèle. En MODEL_ONLY, conserver le `.blend` éditable et les dépendances indispensables. Réserver rendus, séquences, exports et tests Unity aux demandes qui les prévoient. [Model First](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first)

## Dimensionner le niveau de détail

- Estimer la taille projetée. Pour une petite structure presque perpendiculaire au regard, prendre `s * H_px / (2 * d * tan(fov_y / 2))`, avec taille `s`, distance `d`, hauteur en pixels `H_px` et champ vertical en radians `fov_y`. Confirmer la taille et la parallaxe dans Blender. Garder la géométrie des pores, clastes et contacts dont le rôle reste visible.
- En proximité, utiliser des secteurs denses pour les mottes, les arêtes, le relief négatif et les véritables fibres. À distance intermédiaire, garder le support, les clastes saillants et la composition. Soulager les petits agrégats par des instances réduites ou des cartes. Au loin garder relief, grands contrastes de matière et continuité. Séparer vue de travail et source détaillée. Maintenir les appuis de placement sur la représentation autoritaire.
- Partager les prototypes et matériaux, limiter la subdivision aux zones utiles et réaliser uniquement les branches requises. Densifier sur des secteurs ou coupons, avec des champs métriques communs. Pour le coût à densité représentative et la montée en surface, suivre le [guide de performance du sol](../../evoria-advanced-visual-performance-engineering/references/actifs-naturels.md#sol-et-microstructure) et le [standard commun](../../../../docs/art/PERFORMANCE_STANDARD.md). Réserver les opérations Unity aux périmètres demandés.
