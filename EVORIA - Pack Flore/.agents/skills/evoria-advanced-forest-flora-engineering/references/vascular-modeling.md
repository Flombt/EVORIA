# Modélisation des plantes vasculaires

## Fougères et prêles

**Fronde.** Une courbe du stipe à l’apex porte les positions des pennes. Échantillonner par longueur d’arc et transporter un repère stable (tangente, normale de fronde, côté gauche/droit). Paramétrer longueur nue du stipe, largeur par position, torsion et décroissance en fonction du taxon. Prendre l’orientation de chaque penne sur la courbure locale du rachis. Construire les pinnules autour de son axe secondaire et joindre proprement leur base. Pour un limbe entier ou profondément lobé (scolopendre, polypode), enregistrer le bord comme contour d’une seule lame et conserver la continuité autour de la nervure.

- **Diagnostic.** Fougère mâle à limbe rétréci vers la base et sores à indusie réniforme. Fougère femelle plus ajourée à sores allongés. Fougère aigle à grands triangles dont les stipes émergent séparément. Osmunda avec régions fertiles terminales brunes sur une géométrie distincte. Vérifier les profils spécifiés pour les Dryopteris, Polystichum et Asplenium dans la fiche.
- **États et réduction.** Construire la crosse par enroulement progressif du rachis puis déploiement des pennes attachées. Faire partir la variation du collet et garder les proportions des divisions. Préparer un état de sous-face fertile séparé uniquement lorsque justifié. Pour les LOD, préserver contour, vides et direction du rachis, puis réduire les dernières divisions et projeter les nervures/sores non résolus dans les cartes.
- **Prêle.** Construire une courbe axiale par entre-nœuds, côtes et gaines. Distribuer rameaux et sous-rameaux par niveau selon le profil de l’espèce. Le strobile est au sommet de l’axe fertile. `E. hyemale` garde des axes presque nus, `E. sylvaticum` des rameaux multiordres retombants et `E. telmateia` deux architectures selon le stade. En macro, une coupe documentaire peut montrer gaine/rainures. À distance, conserver l’articulation des nœuds en texture ou relief.

## Herbacées, fleurs et capitules

- **Architecture.** Commencer par rosette ou entre-nœuds puis fixer le type de feuille. Chez Oxalis, les trois cœurs partagent un pétiole. Dans Polygonatum les fleurs pendent aux aisselles d’une tige arquée. Pour les Lamiacées, monter faux verticilles et corolle bilabiée d’après le portrait. La néottie exige axes brunâtres et écailles réduites.
- **Organes.** Faire des profils réglables pour la feuille (longueur, largeur, asymétrie, torsion, denture et nervation), le pétale (onglet, bord, courbure et épaisseur) et le calice. Une digitale garde un tube creux, ses marques internes et l’unilatéralité de la grappe. Un capitule nécessite involucre, ligules ou fleurs tubuleuses suivant taxon. Pour une ombelle, tracer rayons et convergences avant le volume floral. Spécifier le centre récepteur, les étamines visibles et la structure du fruit comme modules distincts.
- **Peuplement.** Placer les anémones, jacinthes et ails des ours en surfaces saisonnières discontinues. Les clairières gardent un fond de feuillages, des touffes à plusieurs hauteurs et des dates différentes. LOD0 attribue géométrie aux macro-silhouettes, LOD1 assemble quelques fleurs en volumes ajourés, LOD2 garde des fréquences et tailles de taches cohérentes. Vérifier que les couleurs ne cachent ni jonctions, ni lumière du milieu, ni phénologie.

## Graminées, laîches et joncs

1. Déterminer section du chaume et de la feuille, position du nœud, ligule, gaine, carène et stade fertile. Une laîche peut porter épis sexués et utricules. Un jonc peut montrer une bractée qui prolonge l’axe au-dessus du groupe de fleurs. Vérifier les cas d’exception par taxon.
2. Construire des rubans le long de courbes à largeur variable, avec pli/carène issus de la coupe. Créer un échantillon métrique d’épillet, d’épi ou de panicule avant de multiplier. Les épillets espacés de Melica, les panicules plus ouvertes de Milium et les épis pendants de Carex ne se réduisent pas au même volume. Le nombre de ramilles, leur longueur et l’inclinaison pilotent la lecture.
3. Grouper les brins en touffes, varier longueur, couleur et phase par chaume. Utiliser des cartes très découpées si elles couvrent moins de pixels que l’équivalent géométrique à la même silhouette. Réduire les brins sous-pixel progressivement, contrôler couverture alpha et ombres rasantes. Aucun collider de brin nécessaire à la flexion visuelle.

## Arbustes

- Construire d’abord le faisceau de tiges et la masse de couronne visible de profil. Faire partir les rejets du collet et raccords des rameaux à partir de courbes dont le diamètre décroît. Réutiliser le savoir-faire des arbres (`evoria-advanced-tree-ecosystem-engineering` dans le projet EVORIA) pour l’orientation des jonctions, les écorces et l’insertion des organes, avec proportions mesurées sur l’arbuste.
- Préserver les architectures opposées et alternes à l’échelle de la ramille. Distinguer une épine ligneuse d’un aiguillon superficiel. Le noisetier distingue chatons et bourgeons femelles, le houx ses rameaux et la fructification femelle, le fusain les valves de capsule. Une ronce garde ses cannes d’âges différents et une détermination cohérente.
- Produire variantes de densité, asymétrie et bordure avec des espaces au sol. Prévoir un proxy de collision seulement si le tronc ou fourré bloque réellement la progression. Les extrémités souples emploient un poids d’animation ou d’interaction.

## Grimpantes et rampantes

- Relever si le support est saisi par vrille, pétiole, tige volubile, crampon ou simple appui. Pour adhérence, projeter une polyligne sur le support, lisser dans le plan tangent et appliquer un faible déport en fonction du diamètre. Valider à chaque échantillon proximité, normale et support continu. Pour enroulement, suivre un axe d’appui avec rayon et pas documentés. Débrayer vers des portions libres lorsque l’attache finit.
- Garder une liste de points d’appui avec repère local et ID de support. Attribuer à chaque vertex une influence du segment porteur, puis vérifier que les transformées suivent l’hôte. Éviter la déformation double du même vertex dans la passe de vent. Pour lierre, passer du juvénile appliqué à l’adulte fertile saillant. Pour Vitis et Humulus, réserver l’anatomie et la fructification à l’individu retenu.
- Pour Vinca et Glechoma, épouser le sol par trajets radicants et courtes pousses dressées de formes distinctes. Réduire les intersections aux contacts attendus. Une pose générée doit préserver écorce, ouverture de la canopée, traversées, espaces nus et retouches manuelles.

## Berges et marais

- Lier une touffe à son altitude de fond, à la saturation et à la frange humide. Utiliser un support fixe au sédiment pour jonc, laîche, massette ou roseau. Suivre le rayon d’emprise des touradons au-dessus du fond. Pour une tige creuse ou comprimée, construire section et gaines depuis la source avant les feuilles.
- Réserver les parties émergées au vent et ancrer les organes sous l’eau au régime de courant pertinent. Le débit peut dépasser la tolérance à un endroit proche du même niveau de profondeur. En fonte ou crue, vérifier tenue du pied et absence de saut au changement d’état.
- Contrôler contre-jour des panicules et silhouettes sexuées de massette et de rubanier. Dans une roselière, placer des couloirs de visibilité derrière des bords irréguliers. Décider du niveau ou de la durée de submersion via fiche et station, en particulier pour les herbes de sol saturé. [Placement](placement.md) · [Réactions](environment-response.md)

## Plantes aquatiques

| Forme | Géométrie et ancrage | Test |
|---|---|---|
| Enracinée à feuilles flottantes | Pétiole courbe reliant fond et lame. Lame tangente au champ local de surface. Nymphaea garde sinus et nervation palmée, Nuphar nervation pennée et fleur en coupe | Pas de déplacement du pied avec la surface. Recalage de longueur ou changement de variante si niveau hors amplitude |
| Flottante libre | Lemna en groupes bornés de lames reliées, avec organe racinaire par lame en vue proche | Courant calme et frontières de patch. Rester sur l’eau sans instances qui se multiplient au contact d’une cellule |
| Immergée à pied fixe | Pousses déployées sur courbes sous la surface. Frondes filiformes de Ranunculus, bords ondulés de P. crispus, verticilles de Myriophyllum | Flexion ancrée et variation de turbidité, lecture de la direction depuis le dessus et le dessous |
| Immergée sans racines véritables | Ceratophyllum représenté par axes retenus ou libres suivant l’observation. Lanières bifurquées par verticille | Continuité sous le niveau d’eau et aucune greffe d’un système racinaire |
| Amphibie et émergente | Sagittaria combine lames rubanées sous l’eau et feuilles en flèche au-dessus. Callitriche peut former rosettes flottantes | Les organes partagent la base. Au franchissement du niveau, la réponse et la vue changent de façon continue |

Pour la lumière et la réfraction, faire le test dans le système d’eau actif de la scène. Garder les paramètres matériels de la végétation disponibles sous l’eau et laisser turbidité, caustiques et interface au fournisseur de fluide. Le profil hydrique cible reste propre au taxon et à la population.

## Roches et sols minces

Échantillonner petites poches de sédiment et fissures en fonction de la vraie surface de contact. Garder la direction de croissance majoritairement verticale sur les longues tiges et suivre le support pour la base. Un orpin charnu se construit en volume, une joubarbe en spirale depuis le centre, une saxifrage en rosette avec organes bas. Prévoir vent et sécheresse plausibles à l’échelle de la vallée, avec zones d’eau localisées près de la résurgence. Tester soleil/exposition, supports acides et calcaires seulement si la géologie correspond, et la jonction sans flotte. La Fétuque ovine exige une détermination avant toute extension du patch sous ce nom.
