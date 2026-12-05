# Flux du champ vers la réponse végétale

| Producteur | Données et étendue |
|---|---|
| Atmosphère | Position en espace monde, temps partagé, vecteur vent en m/s dans le sens du mouvement, validité, échelle temporelle ou phase du front, exposition déjà appliquée. |
| WAT | Niveau, profondeur et vitesse locale dans le repère du module ou monde. La géométrie interrogée doit être exprimée dans le même repère. |
| Arbres, flore, couverture | Repos, pivot et axe d’organe dans l’espace local, hiérarchie, position normalisée le long de l’axe, rigidité et amortissement, poids, amplitude maximale et enveloppe. |
| NAT-10 et NAT-09 | Charge de pluie ou neige optionnelle et éligibilité des organes saisonniers. La déformation utilise la masse calibrée si elle est renseignée. |
| Consommateur | Pose évaluée, phase stable, repère, déformation maximale et repli neutre si le signal requis manque. Marquer une entrée injectée en aperçu. |

Dériver la phase secondaire d’un ID stable et la conserver entre LOD. Interpoler les vecteurs en régime variable et traiter la vitesse proche de zéro sans pivotement abrupt d’un vecteur unitaire. En reprise d’un objet ou d’un LOD, réinitialiser ou reconstruire l’état selon la même horloge. Pour un essai d’animation, vérifier les positions et la variation temporelle sur plusieurs pas utiles. Un consommateur qui ajoute un abri doit savoir si le champ contient déjà cette atténuation.

Quand un shader est dans la demande, réutiliser les [méthodes HLSL EVORIA](../../evoria-hlsl-graphics/SKILL.md) et la variante HDRP résolue. La même pose alimente couleur, profondeur et ombres. Les vecteurs de mouvement utilisent l’état précédent cohérent selon la passe. Garder des bounds ajustés à la déformation maximale. Comparer instance proche, approximation lointaine et budget représentatif.
