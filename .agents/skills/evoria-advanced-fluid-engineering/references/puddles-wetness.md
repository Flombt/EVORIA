# Humidité des matériaux, flaques et ondulations

## Modéliser un stock et son apparence

Choisis une variable de stock `S` en mètres d’eau équivalente pour un modèle quantitatif, ou une humidité visuelle `W` normalisée pour la seule apparence. Pour `S`, intègre en m/s dépôt, absorption, drainage et évaporation. Borne `S` par le volume réellement stockable et transfère tout excès au réservoir suivant. Pour `W`, un lissage causal à constantes distinctes de mouillage et séchage produit des délais reproductibles. Une réponse vers la cible peut employer `1 - exp(-Δt/τ)`. Fais varier `τ` selon le matériau, la température, l’ombre, l’exposition au vent et l’humidité ambiante. Résous l’eau de surface et la rétention dans le sol sur des échelles distinctes si elles alimentent le drainage.

| Support | Paramètres à vérifier en éclairage fixé |
|---|---|
| Terre et sable | Albedo souvent plus sombre après humidification, douceur de surface et cohésion apparente. Contrôler contraste, microrelief et zone de saturation. |
| Roche | Réduire les micro-normales sous le film, régler un lobe spéculaire plus étroit et garder la rugosité apparente des zones qui sèchent. |
| Bois | Mouillage local variable avec fil, fissures et absorption. Distinguer bois saturé et pellicule qui s’écoule. |
| Feuille | Film local et gouttes discrètes surtout sur le bord, avec adhésion et glissement liés au matériau et à l’orientation. |

Calibre des paires sec/humide à angles et lumières identiques. Convertis roughness et smoothness selon le shader. Conserve les masques en linéaire. Utilise paramètres par matériau pour une averse uniforme, masques peints pour une composition locale, ou pages de textures monde persistantes si l’état varie avec l’espace et le temps. Documente résolution en m/texel, période de mise à jour et coordonnées entre tuiles. Les decals applicables peuvent accentuer le contact et la transition. [Matériaux voisins](../../evoria-shaderlab-materials/SKILL.md)

## Former la flaque à partir du relief

1. Mesure les creux et leurs points de déversement. Calcule hors ligne une relation hauteur–surface–volume ou une table de cellules par bassin. Pour une surface horizontale à cote `η`, la profondeur utile est `max(0, η - z_b)` pour les cellules effectivement connectées. La pente limite le stockage sur les surfaces ouvertes. Une corniche ou un obstacle peut créer une rétention locale.
2. Intègre le volume reçu, infiltré, évaporé et déversé. À la cote du seuil, route le surplus vers l’aval. Deux dépressions se rejoignent lorsque la cote franchit la selle connectée. Pour un remplissage local rapide ou un débordement actif, évalue une grille de drainage ou un solveur d’eau peu profonde. [Hydrologie](hydrological-cycle.md) · [Écoulement peu profond](river-hydrodynamics.md)
3. Donne trois lectures spatiales en coupe, du terrain sec au film humide puis à l’eau libre. Associe l’épaisseur variable à la réfraction, au reflet et à l’absorption. Un masque de profondeur évite les bords uniformes. À distance, garde une variation de matériau ou un reflet de repli.
4. Pour les rides, injecte des impulsions dans un heightfield amorti ou utilise des anneaux analytiques pour les impacts peu nombreux. Une discrétisation d’onde centrée standard en 2D sur maille uniforme impose `c Δt/Δx ≤ 1/√2` pour le terme d’onde linéaire. Fixe le comportement au bord, puis amortis selon la taille de la flaque et le vent. Contrôle les frontières et la normale calculée depuis le gradient.

Référence reproductible sur un creux de volume connu, une zone plane drainée et une rampe. Après une pluie horodatée, relève le premier remplissage, la cote au déversement, le délai de séchage et le motif d’ondulations. Compare matériaux visibles mouillés à mi-séchage sous le même réglage d’exposition. [Laboratoire](validation-benchmarks.md)
