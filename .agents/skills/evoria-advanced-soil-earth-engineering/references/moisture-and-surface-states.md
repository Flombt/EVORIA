# Humidité, film et états physiques

Consommer le [SurfaceState de l’atmosphère](../../evoria-advanced-atmosphere-weather-engineering/references/weather-data-models.md) et les [interfaces NAT-10](../../evoria-environmental-surface-interactions/references/interfaces.md). Garder identifiant du fournisseur, instant, validité, datum et domaine. Une teneur volumique en m³/m³ et une teneur massique en kg/kg se distinguent par leur définition et leur étalonnage. Un état local d’aperçu peut être normalisé en `0..1` avec une courbe et un profil déclarés. Le film a sa valeur propre en mm lorsqu’il est fourni. Une cote ou une humidité inconnue reste inconnue. Utiliser un témoin `laboratory` identifié pour une comparaison hors fournisseur.

| État | Modélisation et réponse à calibrer |
|---|---|
| Sec et meuble | Arêtes friables, grains révélés par la lumière, poussière fine dans les abris. La rugosité dépend du parent et du grain. |
| Frais | Assombrissement modéré et localisé selon la matrice. Certaines faces minérales restent proches de leur état sec. Garder les reliefs. |
| Après pluie | Variation suivant rétention, exposition et drainage. Moduler séparément l’albédo et la rugosité. Conserver les interstices hors endroits remplis de fines ou d’eau. |
| Plastique ou boueux | Masse cohésive déformée localement, empreinte éventuelle, raccord vers les mottes sèches. Donner du relief à la forme, puis une réponse humide aux secteurs qui la retiennent. |
| Saturé et submergé | Relier la saturation au sol et l’immersion à une cote d’eau valide. Garder solides et eau en composants distincts. WAT et fluides détiennent corps liquide, ligne d’eau et transfert. |
| En séchage | Tester bosses et zones exposées d’abord, creux et matière rétentrice ensuite, si le témoin le soutient. Faire évoluer les masques de façon continue. |
| Gel et dégel | Lire air, température de surface, neige et glace du fournisseur. Utiliser les enveloppes et masques prévus dans NAT-10. Si une phase modifie vraiment la forme, publier une révision du support. |

Pour composer les masques, partir de la rétention de la matrice et des dépôts, de la courbure et du drainage validés, de l’ombre de canopée et de l’exposition utile. Caler le voisinage pierre–terre et les surfaces compactées. Une réflexion forte localisée représente un film cohérent pour cette surface. Évaluer les états sous une même exposition en vérifiant faces sèches et retenues, rugosité et lecture du relief. Réserver rosée, neige, glace, dépôt en écoulement et bilans d’eau à NAT-10, météo, WAT ou fluides. [Mouillage dynamique](../../evoria-advanced-atmosphere-weather-engineering/references/dynamic-wetness.md) · [Interfaces de rive WAT](../../evoria-advanced-waterways-engineering/references/ecology/aquatic-interfaces.md)

Dans le matériau V2, `soil_wetness` reflète le remappage visuel et `Retention` dépend du profil. Moduler absorption et rugosité en fonction de la matière. Conserver l’émission nulle. Une peau fraîche conserve ses aspérités. Une boue plastique peut réduire les vides géométriques. Une fissure exige une composition et un état de retrait compatibles. Pour le film visible, WAT ou NAT-10 portent l’interface et sa cote locale.

Conserver graines, `placement_id` et matrices d’instance entre états purement optiques. Une absence de données peut autoriser un état sec d’aperçu identifié. Pour un choix écologique exigeant l’humidité ou la cote, retourner le motif d’indétermination. En cas de relief réellement modifié, incrémenter `surface_revision`, revalider les contacts touchés et préserver les IDs et retouches que le système peut conserver. [Contrat de pose](vegetation-contact-and-transitions.md)
