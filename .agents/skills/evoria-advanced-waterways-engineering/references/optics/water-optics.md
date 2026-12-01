# Optique des eaux et lecture des interfaces

L’éclairage d’EVORIA fournit le soleil, la lune, le ciel, l’exposition, les ombres et l’illumination indirecte. La surface d’eau décrit géométrie, épaisseur locale, normales, rugosité et profil de milieu. Utiliser une base diélectrique non métallique, une émission nulle pour l’eau ordinaire et une transmission compatible avec le backend. Pour la profondeur, préférer absorption et diffusion du milieu à une couleur bleue fixe ou une opacité alpha arbitraire. Comparer le même module au même point de vue dans la prévisualisation interactive. Varier une source simple ou l’environnement à la fois. Les essais jour–nuit, météo, ombres réelles et repli HDRP relèvent d’une intégration demandée. [Éclairage, optique de l’eau](../../../evoria-advanced-lighting-engineering/references/water-optics.md) · [Standard commun](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md)

## Réfraction, transport et profils

L’indice `n` dépend de la longueur d’onde, de la température et de la composition. En air/eau douce et près du visible, utiliser `n_air≈1,00`, `n_eau≈1,33` comme départ. Snell `n₁ sin(θ₁)=n₂ sin(θ₂)`. À incidence normale, `F₀=((n₁−n₂)/(n₁+n₂))²≈0,020`. Fresnel augmente fortement à incidence rasante. Sous l’eau, la réflexion totale interne débute vers 48,8° de la normale dans le modèle idéal air/eau. Un shader simplifié doit documenter sa réponse au passage air/eau et le domaine de sa réfraction écran.

Pour un trajet optique `d` en mètres, `Tλ=exp(−aλd)` sans diffusion, avec `aλ` en m⁻¹. Un coefficient illustratif de 0,25 m⁻¹ donne `T≈0,61` à 2 m. Séparer trajet optique, profondeur hydrologique, rugosité, absorption, diffusion, concentration, salinité et air entraîné. Une approximation RGB indique ses bandes et son traitement colorimétrique. Faire des tests sur une cible de contraste à plusieurs profondeurs, côté air et sous l’eau. [IAPWS](../sources.md#iapws) · [Pope et Fry](../sources.md#pope)

| Profil | Contrôles distinctifs |
| --- | --- |
| Eau claire | Le fond reste lisible près de la surface selon angle et éclairement. Choisir une profondeur de test et réduire la transmission sur les trajets plus longs. |
| Eau organique | Matières dissoutes et litière réelles, absorption du milieu séparée de la couleur du fond. Documenter les observations qui motivent une teinte ambrée. |
| Eau minérale | Consigner source et composition si connue. Gérer les dépôts associés avec géologie et tester sur la même surface. |
| Eau trouble | Diffusion et extinction liées aux particules. Mélanger les profils selon une concentration et tester visibilité et lumière sous l’eau. |
| Saumâtre et marine | Salinité, densité, turbidité et indice évalués séparément. Donner conditions locales, plage et qualité des mesures. |

Une cascade combine lame transmissive, air entraîné diffusant, gouttelettes et écume non émissive. La lame conserve des zones transparentes adaptées à son épaisseur. L’écume a sa propre rugosité, son aire et sa durée de vie. Elle se forme, suit le champ et se dissipe. Tester depuis la vue 3D l’épaisseur en latéral, les trajectoires et le changement de lumière. L’eau et ses matériaux gardent la géométrie de référence en Solid puis en Material Preview.

## Reflets et caustiques

- Utiliser éclairage direct spéculaire et repli HDRP selon surface et version. L’SSR dépend des informations présentes à l’écran et de la profondeur. Tester un arbre quittant le cadre avec un fallback. Les probes couvrent un environnement plus large avec un compromis de mise à jour et de parallaxe. Une planar probe dépend de la géométrie et de la passe réellement prises en charge. Qualifier raster, ray tracing et coût pour chaque profil, dont eau visible indirectement dans une autre surface.
- Ajuster résolution et fréquence sans geler le soleil ou la lune dans une capture. Tester rasance, silhouette des arbres, ombre de canopée et régions de nuages aux FPS prévus. Comparer profils avec géométrie et caméra identiques, puis caméra déplacée.
- Les caustiques utilisent normales animées, éclairement et réception immergée réelle. Tester un fond de galets, une plante et un fond de sable. Vérifier atténuation selon profondeur, absorption et ombre. Si un décalque ou une projection sert de repli, moduler par source et surface, y compris extinction de nuit et restriction aux récepteurs humides. Isoler la transparence des plantes selon la passe. [Matrice HDRP](../integration/version-matrix.md)

## Sous-marin

Sélectionner le corps d’eau via emprise et cote valide. Appliquer le profil d’immersion, la ligne d’eau, la réfraction inverse, la distance optique, bulles et son lorsque disponibles. Garder un état d’immersion stable autour de la ligne grâce à des seuils d’entrée et sortie mesurés. Vérifier une caméra rasante, une travée de gué et un volume sous bassin côté fond. Coupler la transition avec [la caméra d’immersion](../../../evoria-advanced-first-person-immersion/references/underwater-vision.md) et les [requêtes de surface](../unity/hdrp-and-queries.md).
