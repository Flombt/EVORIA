# Écoulements visqueux, résines, huiles et suspensions

## Choisir par silhouette et temps de réponse

Compare la matière avec l’eau sur la même géométrie, à température et débit connus. Observe avancée du front, allongement du jet, capacité à retenir une goutte, hauteur du cordon et envergure des éclaboussures. Un faible Reynolds indique que la viscosité domine l’inertie à l’échelle retenue. Le nombre capillaire `Ca = μ U/σ` compare les contraintes visqueuses à la tension interfaciale. Un changement de taille ou de débit peut inverser le phénomène dominant. [Régimes](fluid-dynamics.md)

| Matière | Construction de référence | Critère discriminant |
|---|---|---|
| Résine végétale | Carte de chemin dans les fissures de l’écorce, ruban d’épaisseur décroissante, goutte avec hystérésis et filament à sa rupture | Accumulation visible avant détachement, gradient de transmission et blocage progressif si elle durcit |
| Sève | Champ de ruissellement plus rapide et mince selon l’espèce et la température, petites gouttes près du point de sortie | Temps et silhouette distincts de la résine sur la même écorce |
| Miel, sirop et nectar | Jet à partir d’un ruban/volume, fil se rétrécissant avant rupture, dépôt qui s’épaissit et fusionne. Boucle hélicoïdale comme approximation d’un enroulement visqueux. | Couronne d’impact atténuée, cordon persistant. Le nectar peut être beaucoup plus fluide selon la composition. |
| Boue, argile et suspension | Surface plus opaque, transport de fractions solides, empreintes et séchage. À forte concentration, loi de seuil et érosion locale si elle modifie le relief attendu. | Immobile sous une charge faible et déformation au-dessus du seuil, avec zones d’eau parfois séparées. |
| Huile ou pétrole | Film de surface ou phase séparée avec densité, adhérence et tension eau–huile propres. Couverture advectée, gouttes dispersées si brassage. | Couverture et épaisseur évolutives, irisation angulaire et discontinuités d’interface. |

## Méthodes par échelle

Pour un film newtonien laminaire stationnaire, d’épaisseur `h`, sur un plan de pente `θ`, le flux par unité de largeur vaut approximativement `q = ρ g sin(θ) h³/(3 μ)`. Ce résultat suppose adhérence au fond, surface libre sans contrainte tangentielle et épaisseur uniforme. Sert à calibrer une vitesse et un temps visuel. Pour un film variable, formule conservative en épaisseur et flux si l’accumulation importe, avec mouillage, capillarité et paramètres de substrat selon le gros plan. Un champ de flux prescrit suffit pour un filet fixé à une paroi.

Une spline déformée et un profil de rayon en mètres reproduisent un filament de liquide qui s’étire, puis fusionne avec un dépôt ou devient une goutte. Dans la zone de dépôt, réutilise le volume reçu pour élargir la trace si la continuité doit être mesurable. Si l’enroulement d’un jet visqueux est central, examine le rapport entre hauteur de chute, rayon ou débit et viscosité pour choisir phase et courbure. Une boucle procédurale dépose le cordon sur le plan d’impact et adapte sa courbure aux changements de hauteur et de débit. [Ribe, enroulement d’un jet visqueux](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/liquid-rope-coiling-a-synoptic-view/930FD35429A30A5A1B3C800F61FB9F31)

Pour une résine vieillie, fais progresser vitesse, diffusion et rugosité depuis la matière fraîche. Pour un gel ou une boue, choisis une [rhéologie](non-newtonian-fluids.md) et simule les régions qui portent un volume ou des contraintes visibles. Pour un film d’huile, advecte la fraction de couverture et l’épaisseur dans la phase de surface et utilise l’[optique des films minces](fluid-optics.md). Des phases stratifiées ou des volumes disjoints peuvent nécessiter une interface indépendante. [Mélanges](fluid-interactions.md)

Vérifie la chute à contre-jour, le front en vue rase et une série de positions mesurées dans le temps. Étiquette le niveau de simulation choisi et les courbes calibrées d’après des observations. [Essais comparatifs](validation-benchmarks.md)
