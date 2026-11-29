# Transferts thermiques et fluides à haute température

## Transporter une température utile

Pour des propriétés uniformes et en l’absence de changement de phase, une équation énergétique locale de référence est la suivante. `q_v` est une puissance volumique en W/m³.

```text
ρ c_p (∂T/∂t + u·∇T) = ∇·(k ∇T) + q_v
α = k/(ρ c_p)
```

L’advection suit l’écoulement, la conduction lisse selon la diffusivité `α` et la convection aux frontières échange avec l’air ou un autre milieu. Au bord, une perte convective se modélise par `h_c (T_surface - T_amb)` en W/m² avec `h_c` en W/(m²·K). Un flux radiatif idéalisé peut employer `ε σ_SB (T_surface⁴ - T_amb⁴)` en kelvins. Intègre ces flux sur l’aire réellement exposée. Un contact au substrat peut refroidir à une autre vitesse que la surface libre. À pression voisine et écarts modérés dans certains liquides, une loi de type Arrhenius `μ = μ_ref exp[(E/R)(1/T - 1/T_ref)]` avec activation ajustée sert sur un intervalle mesuré. Pour la lave, composition, cristallisation et dégazage peuvent affecter la loi. [Propriétés NIST](https://webbook.nist.gov/chemistry/fluid/) · [Description USGS des coulées](https://www.usgs.gov/programs/VHP/lava-flows-destroy-everything-their-path)

## Choisir la représentation par matériau

| Matière | Comportement à établir | Rendu et test |
|---|---|---|
| Lave ou roche fondue | Estimer température initiale et rythme de refroidissement. Couples température, fraction solide et viscosité pour former un front et conserver des zones pâteuses ou une croûte. | Dissocier matériau de la croûte, fissures et zones chaudes. Faire croître la croûte depuis les régions refroidies, fracturer ou renouveler localement lorsque la déformation le justifie. |
| Métal fondu | Champ d’épaisseur et vitesse selon alliage et température. Surface exposée pouvant porter une peau ou des oxydes propres au matériau. | Réflexion de conducteur, émission si chauffé, contrastes de l’environnement bien présents. Vérifier silhouette et reflet avec une source latérale. |
| Verre fondu | Forte viscosité et relaxation lente dans la plage de travail. | Diélectrique transmettant, réfraction dépendante de l’épaisseur, diffusion et couleur calibrées selon le verre. |
| Cire | Écoulement visqueux et passage progressif d’une fraction liquide à solide selon la composition. | Gouttes épaissies, retombées et variation de diffusion ou d’opacité à la solidification. |
| Eau thermale ou fluide géothermique | Température de l’eau, salinité et échange avec l’air définissent les zones de condensation. | Pellicule et dépôts minéraux, brume localisée avec direction de vent, distinction entre vapeur gazeuse et gouttelettes. |

Pour un plan lointain, advecte un âge de surface depuis l’émission et dérive couleur, croûte et vitesse par courbes. Pour un volume local en contact avec des supports de températures différentes, résous un champ thermique et choisis [la formulation de changement de phase](phase-transitions.md) si la fraction solide ou la chaleur latente sont déterminantes. Une température d’état, un champ d’émission et une carte de croûte se mettent à jour à des cadences indépendantes de la fréquence de rendu.

## Observer le rayonnement

Place l’émission avant l’exposition et le tonemapping, puis calibre avec une référence HDRP. Pour une approximation de corps gris, la température influence la couleur du rayonnement et la puissance croît fortement avec `T`. Une échelle artistique linéaire peut préserver de la nuance entre une croûte tiède et une fissure brillante. Un matériau émissif rend sa propre surface lumineuse. Son influence sur la roche proche dépend de la technique d’éclairage indirect, de la visibilité à l’écran ou d’une lumière locale contrôlée. Vérifie la contribution dans la cible sans doubler son intensité. Utilise de la distorsion thermique bornée et [des volumes](gaseous-fluids.md) quand ils prolongent le panache.

Observe deux refroidissements avec conditions initiales et substrats identiques, puis change le substrat ou l’air ambiant. Compare déplacement du front, fraction solide, émission, halos et reflets après exposition. Vérifie l’évolution continue des zones solides et des fissures. [Optique](fluid-optics.md) · [HDRP](hdrp-integration.md)
