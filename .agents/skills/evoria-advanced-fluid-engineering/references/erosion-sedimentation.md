# Érosion, transport et dépôts

## Définir le modèle par échelle

Le courant exerce une contrainte de fond `τ_b` en Pa. Dans un écoulement proche de l’uniforme, `τ_b ≈ ρ g R_h S_f` avec rayon hydraulique `R_h` et pente de perte d’énergie `S_f`. Dans une simulation précise, tire cette contrainte de la loi du fond et du débit. Pour des grains non cohésifs, le paramètre de Shields `τ_b/[(ρ_s-ρ) g d]` compare effort et poids immergé d’un grain de diamètre `d`. Calibre son seuil pour la granulométrie et les conditions considérées. Argile et sols cohésifs demandent résistance et histoires d’humidité appropriées. [Calcul de capacité de transport, USACE](https://www.hec.usace.army.mil/confluence/rasdocs/rassed1d/1d-sediment-transport-technical-reference-manual/computing-transport-capacity)

| Phénomène | Modèle minimal utile | Vue dans Evoria |
|---|---|---|
| Mise en mouvement | Seuil de contrainte, capacité par classe de grain et matériau disponible | Berges actives aux zones de cisaillement, fines remises en suspension après averse |
| Charriage près du lit | Transport suivant courant, pente et rugosité, flux par face si conservé | Traînées grossières et migration locale des dépôts |
| Suspension | Advection–diffusion de concentration, source au fond et vitesse de chute | Turbidité variable en profondeur ou entre affluents |
| Dépôt | Sortie de la suspension lorsque la vitesse et la turbulence diminuent, bornée par la masse disponible | Sable en zones abritées, barres et vases fines dans les poches calmes |

## Construire et vérifier les sorties

1. En prétraitement, calcule une collection de couches séparées pour drainage, zones d’érosion, dépôts et matériaux. Enregistre seed, terrain source, classes de grain, unités, itérations et frontières. Préserve les retouches peintes et montre l’aperçu et le delta de hauteur avant application. Réutilise les API Unity pour les données de Terrain. [Terrain](../../evoria-terrain-worldbuilding/SKILL.md) · [Éditeur](fluid-debugging.md)
2. En jeu, commence par le transport d’un scalaire visible et des dépôts légers, par exemple un gradient de turbidité après un orage. Réserve une mise à jour géométrique à une petite zone où les volumes et collisions méritent le coût. Distingue la masse de grains du volume de terrain par porosité et masse volumique du sédiment.
3. Pour un domaine conservatif, retire la matière du lit lors de l’érosion et ajoute-la à la phase transportée. Au dépôt, inverse le transfert. Au bord, enregistre l’export. Pour une concentration en kg/m³ dans une couche peu profonde, la masse par aire vaut `h C`. Avance cette grandeur avec le débit de la colonne. Relève dérive du lit et coefficient d’accélération morphologique si l’évolution est accélérée.
4. Convertis concentration et granulométrie en une contribution à l’absorption ou diffusion selon la calibration. De l’argile fine peut troubler l’eau sans que des particules individuelles soient discernables. Par exemple, compare le jet chargé à une arrivée claire dans le même bassin et observe le dépôt en aval.

Valide un fond de référence sous deux débits, puis un piège à sédiments avec frontière ouverte. Contrôle que les dépôts ont un sens géologique à l’échelle des berges et que le bilan du matériau résiste au changement de résolution. Compare les images sous exposition et éclairage identiques. [Cours d’eau](river-hydrodynamics.md) · [Optique](fluid-optics.md)
