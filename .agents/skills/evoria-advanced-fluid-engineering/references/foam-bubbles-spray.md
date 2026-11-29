# Écume, bulles, fragmentation et embruns

## Distinguer les échelles

| Couche | Source et évolution | Implémentation possible |
|---|---|---|
| Microbulles | Air entraîné par cisaillement, coude, impact ou déferlement. Elles modifient la diffusion dans l’eau. | Coefficient de diffusion ou densité volumique locale dérivée du régime. |
| Bulles sous la surface | Injection locale, remontée relative au liquide, variation de taille, éclatement à la surface | Particules GPU pour les groupes, géométrie proche si silhouette et interface sont visibles. |
| Plaques d’écume | Sources dans les zones d’impact, de rupture ou d’agitation, advection et dissipation | Champ de couverture, détails de contour en shader, masque natif si compatible. |
| Grande nappe ou crête d’écume | Déferlement, compression du déplacement, ressac et transport par courant | Champ à tuiles et bandes de distance, seuil lissé en amont du rendu. |
| Jets et éclaboussures | Impulsion au franchissement de la surface ou au contact d’un obstacle | Maillage ou ruban pour le jet, couronne orientée, gouttes réutilisées et rides impactées. |
| Embruns et brume | Petites gouttes ralenties par l’air puis transportées et dissipées | Particules pour silhouettes proches et brouillard local pour la densité lointaine. |

Pour l’écume, dérive une source `S` d’indices de turbulence, de ressaut, de vitesse normale d’impact ou de compression de crête. Calibre les clés pour distinguer arrivée de flux et zones abritées, puis advecte la couverture `f` avec le courant. Une mise à jour simple transporte `f`, ajoute `S(1 - f) Δt` et dissipe par `exp(-λ Δt)` avec `λ` en s⁻¹. Elle représente une couverture visuelle. Une masse d’air entraînée réelle requiert sa propre variable et des échanges avec la surface. Fais bouger les bords à une échelle plausible en gardant le centre de masse de la nappe dans le courant.

## Calibrer un impact

Échantillonne masse, vitesse normale, rayon caractéristique, angle et matériau. L’élan est `m v` et la composante normale règle une partie du dépôt et de la projection. Utilise `We` pour comparer inertie et tension et `Re` pour comparer viscosité et inertie. Les seuils dépendent de la profondeur, de la rugosité, de la quantité de liquide et de la forme de l’impacteur. En eau, une couronne et des gouttes rapides peuvent accompagner de fines rides. Un liquide visqueux s’étire en filaments et retombe plus près. Une boue peut restituer des paquets opaques et laisser des traces. Une huile forme une surface distincte si les phases sont non miscibles. [Régimes](fluid-dynamics.md) · [Liquides visqueux](viscous-fluids.md)

Pour une scène de vallée, partage le point d’impact entre écume, rides, son et dépôt humide. Adapte l’élancement et la durée des particules à la caméra et au vent, limite l’émission à la zone qui contient la cause et regroupe les apparitions de loin. Lie les bornes du VFX au parcours maximal. Vérifie le culling au déplacement, les transparentes superposées et la densité apparente en contre-jour. Désactive progressivement les bulles subpixel et garde le signal de diffusion ou d’écume associé.

Observe l’apparition d’une plaque, sa vitesse de transport, son contournement d’un obstacle et sa décroissance dans une zone calme. Compare jet, éclaboussure, brume et son sur la même séquence avec et sans rafale. [Cascades](waterfall-simulation.md) · [Pluie](rain-precipitation.md) · [VFX Graph 17.6](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.6/manual/index.html)
