# EVORIA Atmosphere Laboratory

Conçois une scène de référence isolée du monde principal. Place une vallée vallonnée, une forêt avec arbres remarquables et sous-bois sombre, une prairie, une rivière, un lac à rive accessible, des rochers, une crête et un relief qui masque une partie du lever. Ajoute des supports poreux ou lisses, une charte neutre, un gnomon vertical de 2 m sur terrain plat et des balises optiques. Les coordonnées suivantes spécifient la scène future et ses poses de référence. Consigne captures et métriques lors de chaque exécution.

## Fixture commune

Repère Unity `+X` est, `+Y` haut, `+Z` nord. Le cap part du nord vers l’est et la visée positive monte vers le ciel. Le point `Y=0` correspond à l’altitude de référence du site. L’origine du gnomon se situe au centre de la clairière. Place la rivière vers `X=100`, la rive test du lac vers `Z=60` et sa surface à `Y=0`. Place une montagne qui relève l’horizon est d’environ 8° dans la vue de référence et des balises à 25 m, 100 m, 400 m et 1 km. Champ de vision vertical de 55°, exposition fixe pour les mesures de signal et automatique pour un second passage, seed 1729. Cadence météo de 1 s simulée à réduire pour les événements brefs. Les entrées décrivent un site virtuel capable de recevoir différentes coordonnées astronomiques.

| Pose | Position (X, Y, Z) en m | Cap et visée en degrés |
|---|---|---|
| CLAIR | (0, 1.65, −12) | 90, 3 |
| GNOMON | (−8, 2.0, −12) | 34, −9 |
| SOUS-BOIS | (−55, 3.65, 24) | 74, 1 |
| LISIÈRE | (−32, 2.65, 14) | 65, 3 |
| CRÊTE | (−95, 75, −40) | 70, −7 |
| EST-PLAT | (−130, 90, −60) | Plan de test d’horizon plat à 90, 0 |
| LAC | (70, 1.65, 52) | 25, 4 |
| LAC-BIS | (76, 1.65, 52) | 25, 4 |
| IMMERSION | (70, 1.65, 52) → (77, −0.6, 64) → (70, 1.65, 52) | Cap 25°. Visée −8° → +55° → −8°. Aller et retour linéaires de 10 s chacun, avec 4 s de maintien sous la surface. |
| RIVE | (96, 1.65, 8) | 20, −8 |
| PENTE | (−20, 12, 30) | 70, −9 |
| CIEL | (0, 1.65, −12) | 0, 55 |
| MÉTÉO | (0, 25, −85) | 45, 0 |
| TERRAIN | (0, 5, −20) | 18, −12 |

Adapte le cap d’une pose quand la cible évolue et enregistre ce changement dans la chronologie, à partir d’un cap calculé ou d’une liste de clés. Pour le multi-échelle, utilise aussi `LISIÈRE` et `CRÊTE` comme plans moyens/lointains, ou déplace la caméra à 1, 20 et 100 m du support sur le même axe pour les dépôts et matériaux. Pour les astres et les effets angulaires, garde la référence d’angle et roule la caméra de 0°. Comparer les poses par chemin et pas définis facilite la reproduction.

Site astronomique par défaut `45,4° N, 6,7° E, 900 m`, date `2026-09-22` UTC. Pour la météo seule, départ à `12:00Z` avec ciel peu couvert, vent vers `+X` à 2 m/s, air 12 °C, sol 10 °C, RH 75 %, pluie nulle et surfaces sèches, sauf mention contraire. Garde vents, intensités, durées et champs en unités déclarées. Pour les passages de relief, place la montagne selon la convention de hauteur du site. Si seuls certains instants sont donnés, interpole les quantités continues et utilise des événements horodatés. Pour un cas qui dépend d’une phase ou de la position lunaire, échantillonne à la minute sur les 45 jours suivant le début de la date de référence. Prends le premier créneau qui répond aux conditions et conserve l’UTC exact obtenu. Pour les huit phases, prends la première date de la phase au voisinage de son angle nominal, puis vise le disque à sa plus haute élévation locale dans la fenêtre considérée. Renseigne le script ou preset dérivé, la version de scène, les poses, les instants clés et les artefacts. Un témoin débraye l’effet visuel ou retire une condition physique selon le test.

## Scénarios temporels 01–20

| ID et essai | Entrées et pose | Réussite et mesure |
|---|---|---|
| 01 Cycle 24 h | 00:00Z à 24:00Z, clair, CLAIR | Échantillons chaque minute, angle et éclairement continus, ordre des phases, stocks cohérents |
| 02 Minuit | 23:55Z à 00:05Z, CLAIR et CIEL | Instant monotone, aucune réinitialisation céleste ou des stocks au changement de date |
| 03 Aube astronomique | Intersection montante −18°, ±15 min, EST-PLAT | Comparer heure de franchissement et dégradation de visibilité des étoiles au signal brut |
| 04 Aube civile | Intersection montante −6°, ±15 min, CLAIR | Vérifier classification et contraste des silhouettes à même exposition |
| 05 Lever derrière une montagne | À partir du lever conventionnel jusqu’au premier disque au-dessus de la ligne de crête, CLAIR | L’heure du premier bord est plus tardive que le lever sur EST-PLAT, relevé du masque et du rayon direct |
| 06 Heure dorée du matin | Soleil de +2° à +9° en montée, CLAIR, LISIÈRE | Évolution de l’ombre et du rapport direct/diffus, continuité et couleurs dépendant du profil d’air |
| 07 Midi solaire | Transit supérieur ±10 min, GNOMON | Altitude maximale locale et ombre minimale de l’arc diurne, comparaison à l’heure d’éphéméride |
| 08 Ombres d’arbres mobiles | De 08:00Z à 12:00Z, SOUS-BOIS et GNOMON | Orientation et longueur évoluent, aucun saut aux LOD/cascades, animation de silhouettes cohérente |
| 09 Coucher | Horizon dégagé sur une variante orientée vers l’azimut du Soleil, ±15 min du coucher, EST-PLAT | Ordre des contacts du disque, lumière incidente et masque fin |
| 10 Crépuscules du soir | Après coucher jusqu’à −18°, CLAIR et CIEL | Seuils −6°, −12°, −18° dans l’ordre et éclairage continu, mesure du ciel à exposition fixe |
| 11 Nuit sans Lune | Instant Lune sous horizon, Soleil sous −18°, CIEL, LAC | Contribution directe lunaire nulle, contraste nocturne et ciel comparable à un témoin occulté |
| 12 Pleine Lune | Pleine Lune ±12 h avec Lune au-dessus de 20° et ciel clair, SOUS-BOIS | Éclairement lunaire identifiable, contraste de l’ombre et comparaison au 11 |
| 13 Huit phases | Un échantillon daté par phase au-dessus de l’horizon, CIEL ciblée vers la Lune | Comparer fraction, côté éclairé, orientation et évolution continue sur une lunaison |
| 14 Reflet de Lune | Cas 12, lac calme puis vent vers +X de 6 m/s, LAC puis LAC-BIS | Reflet réorienté avec pose, élargissement par vagues, mesure d’étendue et de luminance |
| 15 Échange des ombres | Crépuscule avec Lune à plus de 15° et phase suffisamment lumineuse, GNOMON | Suivre deux directions et l’éclairement effectif, aucun départ d’ombre visible au basculement |
| 16 Saison solaire | Aux deux solstices 2026, de 00:00 à 24:00Z, CLAIR et GNOMON | Comparer durée de jour, azimuts et hauteurs extrêmes selon l’éphéméride |
| 17 Jour polaire | 78° N, 15° E, 2026-06-21 pendant 24 h, CRÊTE | Continu au-dessus de l’horizon astronomique de test, directions changeantes, extrema vérifiés |
| 18 Nuit polaire | Même site, 2026-12-21 pendant 24 h, CRÊTE | Soleil sous l’horizon, rechercher crépuscules selon extrema, éclairage et phases continus |
| 19 Accélération | Rejouer 01 à ×1 puis ×120, GNOMON | Même instant final et mêmes stocks par pas équivalent, traces sans événements expirés |
| 20 Pause et reprise | 11:55Z, pause environnementale 10 s réelles, CLAIR puis pivot | Instant et champs stables pendant pause, reprise continue et navigation disponible |

## Scénarios météorologiques 21–48

| ID et essai | Entrées et pose | Réussite et mesure |
|---|---|---|
| 21 Cycle de nuage | Cumulus de base 800 m locale, couverture 0,1 → 0,5 → 0,1 sur 30 min, MÉTÉO | Contour, densité et transmittance évoluent sans apparition instantanée |
| 22 Ombre nuageuse | Couche vers +X, 10 m/s, traversant prairie et forêt, CRÊTE et LISIÈRE | Retard entre balises cohérent avec projection et vitesse, absence d’assombrissement global |
| 23 Brouillard de matinée | Air 8 °C, RH 98 %, vent 0,5 m/s, densité concentrée sous 20 m, RIVE et CRÊTE | Mesurer contraste à 25 et 100 m, nappe basse qui laisse la crête émerger |
| 24 Dissipation au lever | Suite du 23, baisse continue du terme de densité sur 90 min après lever visible, RIVE | Visibilité mesurée en hausse, aucune coupure de volume |
| 25 Rosée | Air 10 °C, RH 90 %, support exposé 7 °C puis 11 °C, témoin sous couvert 10 °C, SOUS-BOIS | Dépôt mesurable sur le support exposé puis évaporation au réchauffement, témoin sec |
| 26 Averse locale | Rayon 100 m, translation vers +X à 5 m/s, pic sol 8 mm/h, MÉTÉO et CLAIR | Temps de passage par deux stations, pluie lointaine maintenue hors de la zone locale |
| 27 Pluie torrentielle | 50 mm/h pendant 10 min précédés d’une montée sur 2 min, RIVE | Atténuation, impacts, flux au sol et retard du ruissellement mesurés |
| 28 Flaques | 12 mm/h sur 600 s, cuvette d’aire connue et sol imperméable témoin, TERRAIN | Apport de 2 mm dans le témoin, franchissement graduel du seuil, reflet local |
| 29 Pluie vers neige | Profil de fonte diminuant avec passage de +3 à −3 °C au sol en 20 min, LISIÈRE | Mélange de phase normalisé et dépôt lié au support, trace du taux par phase |
| 30 Neige sur branches | 3 mm/h équivalent-eau, air −4 °C, 1 h, SOUS-BOIS | Stock dessus et dessous distinct et retombées compensées au bilan |
| 31 Fonte | Partir du stock du 30, sol réchauffé de −4 à +4 °C, SOUS-BOIS et RIVE | Baisse du stock solide et augmentation/évacuation liquide compensées |
| 32 Grêle | Cellule convective, grains de test 5–20 mm, 90 s, LISIÈRE | Vitesse, rebond, son et dépôt différenciés de pluie/neige roulée à taux documenté |
| 33 Pluie verglaçante | Couche douce en altitude, air de surface −1 °C, roche −2 °C, TERRAIN | Gouttes liquides avant impact et mince couche de glace en temps, sans stock de neige ajouté |
| 34 Givre sur racines | Racine exposée à −3 °C, point de givre local −1 °C, témoin protégé > −1 °C, SOUS-BOIS | Signal solide sur zones froides, comparaison de masse et microrelief au témoin |
| 35 Rafales en forêt | Paquet vers +X à 8 m/s, deux balises espacées de 24 m, LISIÈRE | Pic retardé d’environ 3 s, réponse distincte branches/feuilles et ombres alignées |
| 36 Orage avec éclairs | Cellule advectée, canaux intra-nuageux puis nuage-sol à instants fixés, MÉTÉO | IDs et courbes rejouables, canaux cohérents, rafales précèdent ou traversent selon profil |
| 37 Éclairage du terrain | Canal du 36 proche, charte 30 m puis voie sans contribution éclairante, TERRAIN | Hausse du signal direct et volumétrique, retour rapide, comparaison frame à frame |
| 38 Délai du tonnerre | Source (0, 25, 0), écoutes (343, 25, 0) et (1029, 25, 0), cap 270°, visée 0°, air 20 °C | Relever environ 1 s et 3 s après le flash dans le mix de référence, tolérance de ±0,1 s |
| 39 Tornade | Profil auteur de vortex local, rayon visuel test 40 m, trajectoire sur 500 m en 3 min, CRÊTE | La rotation, les débris et la réponse du sol se déplacent ensemble, mesures distance et durée |
| 40 Trombe marine | Vortex de beau temps sous cumulus, trajet au-dessus du lac en 2 min, LAC | Couronne d’embruns et réponse d’eau localisées, disparition lors de la dissipation |
| 41 Tourbillon de poussière | Sol chaud sec, pas d’orage, centre mobile 40 m en 30 s, TERRAIN | Colonne et poussière confinées et chutes cohérentes avec le stock et la taille |
| 42 Blizzard | Vent 18 m/s et neige meuble, témoin sans neige tombante pendant 5 min, PENTE | Transport et visibilité dans le profil, bilan de neige et contraste abri/exposé |
| 43 Tempête de sable | Mur d’aérosols à 800 m puis passage à 12 m/s, MÉTÉO et PENTE | Atténuation mesurée par balises, strates de particules, baisse des émissions sur sol mouillé |
| 44 Front | Bande froide de 220 m à 11 m/s, profils avant/après et vitesse hors bande qui change de direction, CRÊTE | Délai spatial sur au moins deux stations, température, pression et eau résiduelle cohérentes |
| 45 Petite crue | Aire exposée 10 000 m², pluie 12 mm/h 300 s, infiltration nulle dans le témoin, RIVE | 10 m³ d’apport témoin et pic aval retardé, relever hauteur, débit et résidu |
| 46 Séchage après l’orage | Reprendre les stocks du 27, exposition au soleil et sous couvert, TERRAIN et SOUS-BOIS | Humidité décroît suivant milieu et substrat, mesurer durée de retour vers le fond de profil |
| 47 Saison | Mi-printemps vers été puis automne/hiver sur stations hautes et basses, CLAIR et SOUS-BOIS | Évolution synchronisée du contexte, phénologie différenciée, stock hydrique et neige maintenus selon le scénario |
| 48 Météo en immersion | IMMERSION, passage du sec à 8 mm/h de t=10 à t=14 s, eau propriétaire | Vérifier la pluie visible dans la fenêtre réfractée si la passe la restitue, le masque de surface, le mixage et l’état extérieur à la remontée. Mesurer la latence des changements globaux. |

## Scénarios astronomiques et optiques 49–65

| ID et essai | Entrées et pose | Réussite et mesure |
|---|---|---|
| 49 Aurore et montagne | 69,65° N, 18,96° E, latitude géomagnétique de test 66°, 2026-12-21 à 23:00Z, ciel sombre, arc derrière la crête à l’est, CLAIR | Silhouette coupe la couche à l’angle attendu, comparer visibilité au sommet |
| 50 Nuages et aurore | Cas 49 avec couverture advectée 0,2 → 0,8, CRÊTE | Part d’émission transmise diminue localement, aucun ruban devant le nuage opaque |
| 51 Aurore et lac | Cas 49 reflété par un lac calme puis vent 5 m/s, LAC et LAC-BIS | Reflet approprié à la pose et aux normales, consigner la passe et la contribution |
| 52 Activité géomagnétique | Kp de test 2 → 6 → 3 sur trois fenêtres de 3 h, CIEL au site 49 | Intensité/portée suivent le profil choisi, événement et visibilité enregistrés séparément |
| 53 Voie lactée | Lune sous l’horizon, ciel dégagé, Soleil sous −18°, direction galactique (120°, 0°) élevée de plus de 20°, CIEL ciblée | Bande diffuse orientée dans le repère des étoiles et lisible à l’exposition du profil |
| 54 Étoiles et pleine Lune | Rejouer 53 avec une pleine Lune haute par override de test en conservant le fond stellaire | Contraste et quantité d’étoiles visibles réduits, géométrie céleste du témoin contrôlée |
| 55 Météore | Événement de 0,6 s injecté à t=20 s, CIEL | Mesurer durée/traînée, continuité à plusieurs fréquences d’images et occultation |
| 56 Essaim | Profil des Perséides selon année, radiant d’IMO et seed 1729, CIEL | Convergence inverse des traces vers le radiant, taux apparent comparé sous ciel clair et couvert |
| 57 Éclipse solaire partielle | 2024-04-08, site hors totalité du tracé NASA (p. ex. New York), pose EST-PLAT ciblée, fenêtre d’éclipse locale | Fraction maximale entre 0 et 1, validation des contacts locaux, baisse du direct avant exposition |
| 58 Éclipse solaire totale | 2024-04-08, Dallas, pose EST-PLAT ciblée de 17:20 à 20:10Z | Contacts et totalité d’après source locale, disque couvert et couronne pendant la totalité |
| 59 Éclipse lunaire | Éclipse totale du 14 mars 2025, 05:00 à 09:00Z, site de Dallas, CIEL ciblée | Transition et baisse de clair de Lune, comparer heure du maximum et état du disque |
| 60 Arc principal | Averse éclairée, Soleil à 20°, viser l’axe antisolaire depuis CLAIR | Rayon proche de 42°, rouge extérieur, disparition en retirant les gouttes éclairées |
| 61 Arc double | Cas 60 avec densité favorable, CLAIR et CRÊTE | Arc secondaire proche de 51° et moins intense avec ordre des couleurs inversé |
| 62 Halo lunaire | Pleine Lune haute, voile de cirrostratus, CIEL ciblée | Mesurer rayon proche de 22°, extinction si la couche de glace disparaît |
| 63 Parhélies | Soleil à 8° et cristaux lamellaires orientés, CLAIR ciblée | Mesurer décalage de chaque côté et orientation, comparaison sans cristaux |
| 64 Mirage thermique | Profil de gradient chaud près d’un sol sec, point d’observation à 1,65 m, TERRAIN déplacée en hauteur | Distorsion localisée à l’horizon bas, mesure en pixels sur repère, disparition sans gradient |
| 65 Rayons de canopée | Soleil à 18°, trouées et brume basse calibrée, SOUS-BOIS puis parcours vers LISIÈRE | Rayons alignés et occultés, scène témoin à brume nulle, bruit et retard mesurés |

Pour les dates astronomiques, calcule les instants locaux exacts selon la source indiquée. Calcule également un témoin sans occultation nuageuse ou relief pour séparer visibilité et existence. [NASA, éclipse du 8 avril 2024](https://science.nasa.gov/eclipses/future-eclipses/eclipse-2024/where-when/), [NASA, éclipse de Lune de mars 2025](https://science.nasa.gov/solar-system/moon/what-you-need-to-know-about-the-march-2025-total-lunar-eclipse/), [IMO, calendrier des essaims](https://www.imo.net/calendar/)

## Séquences combinées

- Matinée forestière. Assemble 03–06, 08, 23–25 et 65. À caméra fixe, observe ciel diffus, brume basse, rayon sur la crête puis canopée. La fine rosée persiste et décroît au réchauffement.
- Orage progressif. Assemble 21, 22, 26–28 et 36–38 avec un coucher traversé par un front. Après que l’orage s’éloigne, rejoue 46 et 60 si la géométrie est favorable. L’eau et les flaques évoluent encore.
- Nuit boréale. Combine 12–14, 42 et 49–52 avec une neige poudreuse et une couverture qui décroît. Qualifie reflet, occultation et sons naturels. Compare aussi pleine Lune avec accroissement de couverture.
- Tempête extrême. Associe 35, 39 et 45. L’orage lointain traverse le relief, le vortex et les effets décroissent, et tout état persistant appartient au système qui le prend en charge.
- Averse sur neige. Rejoue 26, 29–31 et 45 avec manteau initial. Mesure masse liquide et solide avant et après passage, puis vérifie un trajet d’immersion du 48.

Pour chaque essai, renseigne le [compte rendu](../assets/templates/weather-validation-report.md) avec état effectivement exécuté, dates, poses, témoins, métriques techniques brutes et captures quand réalisées. Voir [validation scientifique](scientific-validation.md) et [audit visuel](visual-quality-audit.md).
