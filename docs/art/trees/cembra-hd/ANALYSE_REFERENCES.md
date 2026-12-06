# Pin cembro · Analyse des références du Test 02

## Corpus et méthode

100 PNG de 1024 × 1024 dans `EVORIA_Reference_Factory/Library/ALPES_500_v1/02_pinus_cembra`. Les 50 troncs, 25 branches et 25 vues d’aiguilles ont été décodés et ouverts en 20 planches de cinq images, avec l’identifiant sous chaque image. Les répétitions entre compositions synthétiques représentent des indices corrélés. Une rangée de la fiche décrit chaque PNG séparément.

La flore suisse et la fiche dendrologique de l’ETH établissent les traits à conserver. Chaque faisceau adulte porte cinq aiguilles de section triangulaire. Le modèle privilégie le calibre usuel de 4 à 8 cm. Deux faces internes plus claires et la face extérieure vert soutenu donnent une lecture bleutée sous certains angles. Le bois jeune peut être roux et pubescent, alors que le fût adulte passe du gris au brun fissuré. La série WSL montre les cônes compacts et distingue les organes femelles et mâles. [InfoFlora · Arolle](https://www.infoflora.ch/fr/flore/pinus-cembra.html) · [Clé du genre Pinus](https://www.infoflora.ch/fr/flore/pinus.html) · [ETH Zürich · Dendrologie](https://ethz.ch/content/dam/ethz/special-interest/usys/ites/waldmgmt-waldbau-dam/documents/Lehrmaterialien/Skripte/Baumartenbeschreibungen/ME-Waldbaumarten-franz#page=23) · [WSL · Portrait de l’arolle](https://www.wsl.ch/en/publications/swiss-stone-pine-portrait-of-a-mountain-forest-tree/)

Quatre photographies identifiées ont été ouvertes à 960 px de large et servent à recaler les synthèses.

- L’écorce photographiée par ILoveAllTrees expose des plaques courtes et tordues, qui se divisent en couches minces au bord de fissures sombres. Près d’un ancien départ de branche, les fibres se courbent et une pièce de bois usée interrompt la fissure. Le témoin d’environ 25 cm de diamètre sert à la morphologie de surface et à la palette. Le fût HD adopte sa propre épaisseur. [ILoveAllTrees, CC BY-SA 4.0](https://commons.wikimedia.org/wiki/File%3ASwiss_stone_pine_%28pinus_cembra%29_bark.jpg)
- En Styrie, l’arolle photographié par Tigerente combine des touffes épaisses, des écarts entre les grands lobes et quelques axes altérés. Retenir la distinction entre la densité à l’intérieur des touffes et l’irrégularité du contour. Le modèle représente un individu vigoureux à flèche vivante. [Tigerente, CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File:Pinus_cembra20080705.jpg)
- Chez Kogge, le bois ancien se dénude vers l’intérieur. Les bouts colorés portent de nombreuses extrémités fines et divergentes, avec des teintes d’aiguille plus froides à l’ombre. Retenir cette gradation et l’épaisseur moindre des aiguilles par rapport au corpus. [Kogge, CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File%3APinus_cembra%2C_branches_and_needles.JPG)
- Dans la photo d’Engadine, des cônes bleu violet fermés entourent du feuillage plus jeune et lumineux. Les écailles se chevauchent et de petits points bruns interrompent la teinte. Retenir un cône trapu, fermé et oblique, et une transition du vert frais au vert plus sombre entre cohortes. [Robert Flogaus-Faust, CC BY 4.0](https://commons.wikimedia.org/wiki/File%3APinus_cembra_RF.jpg)

## Décisions de construction

| Partie | Observations et traduction dans Blender |
|---|---|
| Couronne | B-006, B-007, B-014 et B-024 donnent des exemples de pousses successives qui se recouvrent en profondeur. Retenir la succession d’étages, la courbe montante de certains bouts et la dissymétrie. Reprendre un axe dominant et une couronne ovoïde à épaules larges, avec des lobes de volume attentifs à la station subalpine ouverte. Éviter les symétries de B-002 et B-008 et les grands vides entre étages d’une ramure de démonstration. |
| Aiguilles | F-009, F-019 et F-023 aident à lire les orientations et les recouvrements. F-005, F-006 et F-020 exagèrent la largeur et la rigidité visuelle, avec des axes parfois indistincts. Générer chaque fascicule depuis une attache commune, avec cinq pointes distinctes, un écartement orienté et une section trigone. La gaine précoce reste discrète. Augmenter le nombre de pousses et de cohortes retenues sur les rameaux, avec une gradation du couvert de l’intérieur aux bouts. |
| Volumes d’écorce | T-018, T-022, T-028 et T-049 montrent des sillons axiaux avec changements de direction et des écailles courtes à leur bord. Construire une section variable, des sillons interrompus et des épaulements asymétriques sur les reliefs du maillage. Moduler latéralement la densité des plaques et réduire l’amplitude avec l’âge local du bois. Les longues plaques rectangulaires, uniformément soulevées dans de nombreux PNG, surestiment l’exfoliation de chaque portion du fût. |
| Surface et couleur | Palette de vieux gris terreux et brun, avec chamois local au bois exposé. T-020 et T-046 inspirent de faibles variations de patine. Les reflets et grisailles ne permettent pas d’inférer l’humidité. Les graphes séparent veines, rugosité, microrelief, fissures et oxydation, avec atténuation par âge et humidité de creux réglable. |
| Nœuds et collet | Les T-041 à T-045 reprennent la même blessure ronde, au centre du cadre, avec des éclats en étoile peu fiables. Garder une cicatrice oblique irrégulière et quelques anciennes cassures sur l’arbre. Les coupes blanches des images ne montrent pas des racines en contexte. Les racines latérales qui évasent le pied et s’enfoncent progressivement reprennent les supports métriques du candidat EVORIA et la morphologie de l’ETH. |
| Organes et saison | Les épis orangés omniprésents en B-001 à B-025 et en F-021 à F-025 confondent parfois plusieurs organes et stades. Utiliser des bourgeons terminaux discrets et un contingent de cônes compacts, de la nuance violacée à la nuance brune, principalement vers le haut. Les cohortes vertes persistantes et les pointes neuves plus lumineuses visent un seul état vert de fin de printemps et d’été. |

Le candidat local `TREE_SWISS_STONE_PINE_HERO_01` contient plusieurs ports, leurs guides et leurs repères. Le port principal de 15 m avec un objectif de diamètre de 0,63 m au DHP sert d’appui au nouveau maître. Les cotes d’écorce, l’emprise et l’abondance du couvert sont des décisions d’auteur à mesurer sur le résultat. [Fiche EVORIA du candidat](../../../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/catalog/03-coniferes-montagnards/pinus-cembra/README.md)

## Tronc et écorce · 50 vues

| Référence | Observation et décision |
|---|---|
| ALP-02-T-001 | Écailles grises larges, marbrées, creux beige vers la droite. Retenir la patine discontinue, réduire la taille des pelures. |
| ALP-02-T-002 | Strates fines en éventail vers le bas et creux foncés au profil. Retenir les changements de direction dans le bois. |
| ALP-02-T-003 | Rebords festonnés gris avec quelques joints chauds étroits sur la droite. Limiter le rouge aux retraits exposés. |
| ALP-02-T-004 | Petit éclat beige en bas et plaques de largeur différente. Conserver un accident ponctuel et une lèvre dissymétrique. |
| ALP-02-T-005 | Fente sombre autour d’une petite bosse basse, profil ébréché à droite. Conserver une irrégularité locale sans répéter la bosse. |
| ALP-02-T-006 | Filet roux presque rectiligne qui relie de longues plaques. Retenir la teinte intérieure en interrompant le filet. |
| ALP-02-T-007 | Rebord gris étagé et deux accents bruns vers le centre et la droite. Faire varier la profondeur de plaque par zone. |
| ALP-02-T-008 | Deux courts éclats repliés à droite parmi des plaques verticales. Retenir une sous-coupe locale de faible épaisseur. |
| ALP-02-T-009 | Bande large un peu soulevée et ombre profonde à son bord gauche. Réduire l’amplitude et la régularité des grandes bandes. |
| ALP-02-T-010 | Petits recouvrements arrondis près de plaques plus massives. Employer deux échelles au sein d’une même zone. |
| ALP-02-T-011 | Encoches sombres et rares pointes orange, surface gris-brun. Utiliser des fonds bruns mats et quelques tissus exposés. |
| ALP-02-T-012 | Vue recadrée dense, grisaille peu saturée, écailles minces qui se chevauchent. Sert à l’équilibre chromatique. |
| ALP-02-T-013 | Plaque oblique s’ouvrant sur un joint sinueux brun à droite. Retenir une fissure qui dérive latéralement. |
| ALP-02-T-014 | Petites plages claires en haut et creux brun dans le bas. Moduler l’épaisseur sans déduire une hauteur botanique. |
| ALP-02-T-015 | Grain gris cassé autour d’un couloir brun et de fines esquilles chaudes. Retenir les esquilles en bord de blessure. |
| ALP-02-T-016 | Grandes dalles à traverses presque perpendiculaires et retrait ocre au milieu. Casser le quadrillage apparent. |
| ALP-02-T-017 | Joint sombre qui se resserre entre plaques, fil clair au milieu. Garder le resserrement, écarter les fibres flottantes. |
| ALP-02-T-018 | Sillons axiaux, gris bleu sur le flanc et filet roux profond à droite. Retenir l’espacement variable et la couleur locale. |
| ALP-02-T-019 | Plaques larges ponctuées de taches sombres, creux doré à droite. Doser le mouchetage à une échelle plus fine. |
| ALP-02-T-020 | Remontée en arc de fins rebords et creux sombres imbriqués. Retenir la transition de grosse à petite écaille. |
| ALP-02-T-021 | Plaques en marches et petites ouvertures chaudes au bord droit. Retenir les cassures de direction et les interruptions. |
| ALP-02-T-022 | Irrégularité du plan, ailes fines au milieu et échancrures brunes. Sert aux profils d’épaulement asymétriques. |
| ALP-02-T-023 | Passe creuse sous des fragments en échelons, bord ocre et étroit. Suggère une lèvre basse qui continue en fissure. |
| ALP-02-T-024 | Piqûres très visibles et filaments clairs sur le profil. Garder le grain fin et écarter les fils sans attaches. |
| ALP-02-T-025 | Petites grappes d’écailles grises entre deux plages rouille séparées. Faire tomber le brun lorsque la plaque se referme. |
| ALP-02-T-026 | Éclats blancs épars sur de longues plaques et usure brune à droite. Retenir une surface abrasée locale avec moins d’éclats. |
| ALP-02-T-027 | Petites écailles serrées à gauche et une longue lamelle plus lisse à droite. Retenir le contraste de tailles dans une coupe. |
| ALP-02-T-028 | Fissure brun chaud décentrée et relief noirci discontinu le long d’une arête. Retenir la patine graduée de la rive au fond. |
| ALP-02-T-029 | Longue plage presque plate, stries transversales et joint étroit. Retenir un intervalle plus lisse entre reliefs. |
| ALP-02-T-030 | Petite cuvette décentrée entre plaques striées et éclat rosé plus bas. Utiliser un défaut à la marge d’un sillon. |
| ALP-02-T-031 | Planches presque parallèles, décalages horizontaux et rouge discret à droite. Retenir le décalage, casser les bords trop droits. |
| ALP-02-T-032 | Deux reliefs en losange près d’un retrait roux irrégulier. Retenir l’asymétrie de la rencontre des plaques. |
| ALP-02-T-033 | Profil brisé, petits éclats pâles et hautes marches rapprochées. Limiter les lamelles à quelques épaisseurs. |
| ALP-02-T-034 | Trois grandes bandes se lisent avec des traverses alignées. Conserver le sens axial, déplacer et interrompre les traverses. |
| ALP-02-T-035 | Lamelle sombre redressée à gauche et centre plus fin. Retenir une peau altérée par touches, réduire le soulèvement. |
| ALP-02-T-036 | Aplats gris marbré entre crêtes et une petite cassure chaude en bas. Isoler les dépôts fins de la structure. |
| ALP-02-T-037 | Recadrage avec marge blanche et plusieurs sillons bruns ouverts. Le cadre et sa largeur apparente ne donnent aucune mesure. |
| ALP-02-T-038 | Taches brillantes et deux joints brun orangé. Le contraste seul ne prouve pas l’humidité. |
| ALP-02-T-039 | Petits creux à rebords bas, fente fine et fracture plus noire sur le bord. Retenir la différence de profondeur. |
| ALP-02-T-040 | Grande plage cuivrée et éclats allongés sur le bord. Réserver la couleur franche à une usure ponctuelle. |
| ALP-02-T-041 | Nœud rond avec centre fragmenté et fibres qui convergent. Retenir l’inflexion du grain. Réduire la circularité et l’étoile. |
| ALP-02-T-042 | Cavité plus oblique et bourrelet qui se prolonge en fente. Retenir l’axe oblique et l’ourlet inégal. |
| ALP-02-T-043 | Ouverture elliptique, contre-dépouille sombre et bord roux partiel. Retenir une lèvre qui masque un côté. |
| ALP-02-T-044 | Deux cœurs noirs et anneau sombre sur une seule ancienne jonction. Écarter le double trou artificiel. |
| ALP-02-T-045 | Anneau concentrique presque parfait, bois concave au centre. Réserver la cuvette et rompre les anneaux. |
| ALP-02-T-046 | Une fissure rousse à droite et un soupçon de vert au profil inférieur. Garder une patine discrète en abri. |
| ALP-02-T-047 | Épaisseurs inégales, rouge brun en tirets et petits bords ébréchés. Fractionner la couleur intérieure. |
| ALP-02-T-048 | Longues levées pâles sous une écaille sombre et mate. Retenir le contraste vieillissement/abrasion. |
| ALP-02-T-049 | Escalier sur la plaque centrale et bord irrégulier d’une plaque sombre à droite. Retenir une marche qui s’efface latéralement. |
| ALP-02-T-050 | Grain plus rugueux au centre et fente brun chaud en Y dans le bas. Utiliser quelques fourches de fissure incomplètes. |

## Branches et ramifications · 25 vues

| Référence | Observation et décision |
|---|---|
| ALP-02-B-001 | Étagement dissymétrique et rameaux ascendants. Conserver les écarts entre pousses et réduire les organes orangés. |
| ALP-02-B-002 | Deux étages très symétriques et pousse axiale droite. Retenir le principe d’étagement avec des différences d’azimut. |
| ALP-02-B-003 | Courte ramification étalée en bas à gauche et pousses redressées. Retenir les écarts de longueur locaux. |
| ALP-02-B-004 | Fourche basse oblique et axes plus courts au-dessus. Reprendre la variation progressive des diamètres. |
| ALP-02-B-005 | Petite pousse sous les deux étages principaux. Retenir des relais occasionnels sur les entre-nœuds. |
| ALP-02-B-006 | Rameaux remontant aux extrémités, moignon recourbé au pied. Garder un ancien moignon parmi les axes vivants. |
| ALP-02-B-007 | Axe court coudé, vasque asymétrique et pousses en profondeur. Modèle de recouvrement, avec suppression des points orange systématiques. |
| ALP-02-B-008 | Deux étages en miroir et longs balais réguliers. Garder les angles du bois et briser la répétition. |
| ALP-02-B-009 | Quelques parties basses retombent alors que la tête se redresse. Alterner les inflexions et varier la position des bourgeons. |
| ALP-02-B-010 | Groupes denses recouvrant l’axe, pousses en plusieurs profondeurs. Retenir la stratification, modérer les grands épis terminaux. |
| ALP-02-B-011 | En bas à droite, un rameau plus fin et retombant oppose sa forme à la flèche. Retenir le changement de direction et de tiers. |
| ALP-02-B-012 | Des bouquets de premier plan recouvrent une partie de l’axe. Retenir les recouvrements tridimensionnels. |
| ALP-02-B-013 | Bois visible au cœur de plusieurs latérales et petits restes de branches. Garder le bois intérieur local et des stubs rares. |
| ALP-02-B-014 | Forte ramification et couverture de la tête, petits pendants en bas. Retenir la profondeur de la masse, écarter les organes surdimensionnés. |
| ALP-02-B-015 | Rameau inférieur très horizontal, étages supérieurs qui se chevauchent. Retenir les deux profils de poussée. |
| ALP-02-B-016 | Rameaux du sommet rapprochés, ramifications basses plus ouvertes et vieux accrocs au pied. Distribuer la densité selon le rang. |
| ALP-02-B-017 | Bouquet frontal, départs obliques et petits bouquets sous le grand étage. Retenir un couvert qui se ferme aussi par en-dessous. |
| ALP-02-B-018 | Port en diagonale, deux départs latéraux maigres et extrémités regroupées. Garder la dissymétrie sans imiter la coupe du bois. |
| ALP-02-B-019 | Branches de plusieurs plans, bout gauche de premier plan, tête pleine à droite. Utile à la répartition des lobes. |
| ALP-02-B-020 | Une longue latérale basse à gauche et un étage plus haut décalé à droite. Retenir le décalage de vigueur. |
| ALP-02-B-021 | Ramification de bord et petites fourches sous le couvert. Relier les jeunes pousses aux vrais axes latéraux. |
| ALP-02-B-022 | Bouquet axial de premier plan et deux longs axes qui s’ouvrent de part et d’autre. Garder la fermeture locale du cœur. |
| ALP-02-B-023 | Charpente asymétrique au bas de la coupe et touffes aux bouts redressés. Retenir les variations de courbure. |
| ALP-02-B-024 | Aiguilles recouvrant en partie le centre et longues courbes latérales. Référence pour la masse, modérer les chandelles orangées. |
| ALP-02-B-025 | Bouquets de profondeurs différentes, avancée à gauche, bout droit plus dégagé. Retenir une silhouette légèrement décentrée. |

## Aiguilles et pousses · 25 vues

| Référence | Observation et décision |
|---|---|
| ALP-02-F-001 | Trois pousses en V et faisceaux visuellement chevauchés. Retenir la divergence, réduire l’épaisseur des aiguilles. |
| ALP-02-F-002 | Aiguilles basses un peu recourbées, reflets fins le long du limbe. Garder la légère courbe et l’anisotropie. |
| ALP-02-F-003 | Grosse pousse orange et aiguilles densément relevées. Retenir le redressement vers la pointe, calmer l’orange. |
| ALP-02-F-004 | Répartition presque plane avec pointes arrondies. Employer une distribution tridimensionnelle et effilée. |
| ALP-02-F-005 | Gros plan de stries longitudinales et bourgeon avec écailles, lames trop épaisses. Retenir les faces colorées, rétablir les proportions. |
| ALP-02-F-006 | Un éventail apparent de plus de cinq lames avec attaches masquées. Utiliser l’orientation sans en déduire le compte par fascicule. |
| ALP-02-F-007 | Aiguilles du bas plus écartées que celles qui entourent le bourgeon. Retenir cette gradation sur le support. |
| ALP-02-F-008 | Trois axes redressés, petites courbes aux bases des aiguilles. Briser l’égalité des longueurs et des angles. |
| ALP-02-F-009 | Pousses qui se recouvrent avec rameaux visibles en arrière-plan. Retenir le couvert qui varie selon l’angle. |
| ALP-02-F-010 | Profils très sombres et plusieurs pointes jaunies presque identiques. Garder les verts foncés en profondeur, écarter le jaune répété. |
| ALP-02-F-011 | Espaces courts entre groupes et parties rousses sur le support. Conserver des interruptions fines du couvert. |
| ALP-02-F-012 | Plusieurs lames s’infléchissent vers l’intérieur de la fourche. Retenir les angles en volume, réduire l’effet de peigne. |
| ALP-02-F-013 | Aiguilles basses divergentes et groupes plus serrés à droite. Faire varier le resserrement des fascicules. |
| ALP-02-F-014 | Coupe de rameau rugueuse et aiguilles latérales partiellement séparées. Retenir le bois à écailles, ignorer le profil de coupe. |
| ALP-02-F-015 | Jeunes axes brunâtres et feuilles très larges vues en crête. Conserver les variations d’âge du bois et amincir les aiguilles. |
| ALP-02-F-016 | Longues stries de lumière et feuillage plus sombre derrière. Retenir le contraste entre faces d’une même aiguille. |
| ALP-02-F-017 | Bourgeons pâles à écailles bien lisibles et départs par paliers. Garder des bourgeons courts et quelques cohortes qui se chevauchent. |
| ALP-02-F-018 | Rameau vertical dense et autre groupe aperçu sous la fourche. Retenir la succession des pousses sur plusieurs plans. |
| ALP-02-F-019 | Petit bouquet au premier plan masquant trois axes plus longs. Retenir l’effet de fermeture par jeunes latérales. |
| ALP-02-F-020 | Base sombre à petites écailles, lignes claires fines mais bouts trop épais. Retenir le grain et la nuance de la face interne. |
| ALP-02-F-021 | Organe terminal vert et roux de taille exagérée. Garder une nuance plus fraîche sur la pousse nouvelle, écarter le volume géant. |
| ALP-02-F-022 | Plusieurs générations de rameaux superposés et grande chandelle au sommet. Retenir les cohortes vertes sans reprendre l’organe ambigu. |
| ALP-02-F-023 | Bouquet circulaire en avant et recouvrement du cadre à plusieurs angles. Retenir l’organisation en profondeur, vérifier les cinq aiguilles par attache. |
| ALP-02-F-024 | Trois étages avec couvert qui se resserre dans le bas de l’image. Retenir la gradation de recouvrement, corriger la symétrie répétée. |
| ALP-02-F-025 | Grosses écailles terminales et aiguilles sombres satinées. Garder la nuance, réduire calage, largeur et contraste des bourgeons. |
