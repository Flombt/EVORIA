# Pluie, trajectoires, impacts et abris

## Définir le signal météorologique

Publie une intensité physique en mm/h si elle alimente le bilan et un paramètre visuel éventuellement dérivé pour le rendu. `R_m_s = R_mm_h / 3 600 000` donne la hauteur équivalente par seconde. Pour 12 mm/h sur 100 m², l’apport avant interception vaut environ 0,333 L/s. Garde cette valeur indépendante du nombre d’instances visibles. Le vent partagé fournit une direction et des rafales en m/s. Distribue rayons, vitesse terminale et durée de vie par classes de gouttes, avec variation de position et de phase. La traînée rapproche la vitesse horizontale du vent local. Dans l’air calme, les plus grandes gouttes de pluie atteignent environ 10 m/s de vitesse terminale. [NASA GPM](https://gpm.nasa.gov/resources/faq/how-fast-do-raindrops-fall)

| État | Contrôle perceptuel |
|---|---|
| Bruine | Gouttes fines et lentes, impacts peu lisibles, visibilité légèrement diffuse selon le lieu |
| Pluie légère | Peu de traînées proches, petites rides espacées sur l’eau |
| Pluie régulière | Distribution continue et variée, mouillage progressif des surfaces exposées |
| Pluie intense | Densité accrue et davantage d’impacts, distance utile réduite |
| Averse | Enveloppe de montée, pic et décroissance, variation spatiale de la couverture |
| Orage | Forte couverture, état d’éclairage et débit aval retardé, événement sonore géré par la météo |
| Fortes rafales | Trajectoires obliques par zone et rafale, abris sous le vent et retards de réponse |

## Distribuer sur les distances et les surfaces

1. À proximité, utilise Visual Effect Graph si disponible pour les traînées et impacts lisibles, avec positions en monde stables et recyclage autour du parcours. La longueur apparente dépend de la vitesse projetée et de l’intervalle d’exposition choisi. Si le volume d’émission suit la caméra, conserve les particules vivantes en monde et répartis les réapparitions hors des zones visibles.
2. À moyenne distance, réduis le nombre d’instances, regroupe les impacts et garde durée de vie, largeur et direction compatibles avec le proche. Au loin, utilise rideaux de précipitation cohérents avec la lumière et décroissance de visibilité via les volumes HDRP. Les mesures de remplissage d’une flaque proviennent de la pluie et de la surface exposée.
3. Évalue l’abri par une hauteur d’occlusion ou un champ voxelisé et affine les rencontres proches avec des primitives ou un SDF. Pour un auvent, une hauteur projetée verticalement peut suffire. Avec vent fort ou grotte, vérifie l’abri le long de la trajectoire et les entrées de zone. Une collision de profondeur dépend de la caméra et manque les obstacles hors écran ou masqués. Favorise une représentation de collision indépendante de l’écran lorsque visible depuis plusieurs angles.
4. Classifie les contacts. Sur roche, couronne et rebonds brefs avec film résiduel. Sur feuille, capture ou glissement, coalescence et goutte secondaire. Sur terre meuble, absorption et traces plus sombres. Sur eau, ride locale et quelques projections groupées. Oriente l’effet par la normale du support et adapte le nombre et l’intensité des événements aux capteurs de la zone.

Dimensionne la capacité à partir du débit visuel par seconde multiplié par la durée de vie, avec marge pour les rafales. Mesure saturation, éviction et coût des transparences à l’entrée d’un couvert. Utilise un état météorologique capturable avec heure, intensité, position, vent et seed. Observe une transition clairière–sous-bois–auvent, puis la fin de pluie avec surfaces encore humides. [Visual Effect Graph 17.6](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.6/manual/index.html) · [Végétation](vegetation-interactions.md) · [Cycle de l’eau](hydrological-cycle.md)
