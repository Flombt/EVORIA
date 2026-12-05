# Scénarios du Rock & Ground Laboratory

Les conditions de montage se trouvent dans le [laboratoire](rock-laboratory.md). Choisir les cas adaptés au périmètre et observer dans l’outil concerné. Intégrer à la source les mesures utiles en `MODEL_ONLY`. Pour un rapport demandé, employer le [gabarit](../../assets/validation-report.template.md). Les statuts ci-dessous s’appliquent à la livraison initiale du skill, avant les productions.

<a id="rg-01"></a>

## RG-01 — Granite moyen et grossier à taille identique

- **Entrées** GEO-001 et GEO-002, même silhouette témoin et repère millimétrique.
- **Étapes** Caler les deux cadres et l’éclairage, relever les tailles de grains puis parcourir facing et tranche à distance égale.
- **Résultat attendu** La taille de grain change avec une mosaïque polycristalline continue sur les deux témoins.
- **Défauts** Même texture simplement agrandie, grain à points arbitraires, phase qui disparaît au revers.
- **Preuve** Deux macros à réglet, médiane et plage de tailles relevées sur domaines visibles.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-02"></a>

## RG-02 — Granite, gneiss et calcaire comparables

- **Entrées** GEO-001, GEO-037 et GEO-019 sur éprouvettes de taille comparable.
- **Étapes** Présenter sous la même lumière, faire tourner puis observer deux coupes d’orientation différente.
- **Résultat attendu** Granite imbriqué, gneiss à fabrique orientée et calcaire choisi restent distinguables par structure et matière.
- **Défauts** Distinction par seule couleur, texture interchangeable, relief écrasé par exposition.
- **Preuve** Triptyque sec, vues orthogonales et diagnostic relié aux sources.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-03"></a>

## RG-03 — Continuité de filon

- **Entrées** GEO-059 et GEO-071, éventuellement GEO-008 ou GEO-060.
- **Étapes** Tourner de face en profil puis ouvrir une coupe dans le fichier source. Comparer les contours et épaisseurs aux limites.
- **Résultat attendu** Une même géométrie alimente la veine sur plusieurs faces et le masque de coupe.
- **Défauts** Trait peint sans sortie, bord blanc excessif, double face coplanaire.
- **Preuve** Trois faces alignées, coupe, mesures de l’ouverture prise au même plan.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-04"></a>

## RG-04 — Foliation et raccord de paroi

- **Entrées** GEO-037 ou GEO-043, deux modules GEO-141 dans un profil compatible.
- **Étapes** Monter les pièces au repère transmis, visualiser le plan structural et comparer une couture de près et en silhouette.
- **Résultat attendu** Foliation cohérente en orientation et continuité hors des vraies ruptures.
- **Défauts** Stripe horizontale universelle, UV pivotées, z-fighting ou joint de couleur.
- **Preuve** Capture paire plus coupe, direction/pendage et profil de normale au raccord.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-05"></a>

## RG-05 — Faces correspondantes d’un bloc fendu

- **Entrées** GEO-069 avec repères originaux, ou GEO-088 à petite échelle.
- **Étapes** Rapprocher virtuellement fragments, examiner les surfaces homologues puis les remettre sur leurs appuis distincts.
- **Résultat attendu** Réassemblage explique forme des deux lèvres. Éclats et vides restent plausibles après déplacement.
- **Défauts** Deux masses indépendantes, fente aveugle, bruit de bord non corrélé, appui insuffisant.
- **Preuve** Coupe de rapprochement, largeur de fente, clay avant/après.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-06"></a>

## RG-06 — Bloc sec en studio blanc

- **Entrées** GEO-063 ou autre bloc, studio réglé et étalon d’échelle.
- **Étapes** Désactiver état humide et colonisation, cadrer trois quarts et profil, examiner contact et base.
- **Résultat attendu** Le bloc est isolé, matière et ombre de contact lisibles sous lumière contrôlée.
- **Défauts** Fond coloré, accessoires visibles dans le produit, base flottante, ombres peintes.
- **Preuve** Rendu neutre, clay, échelle et configuration de rendu.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-07"></a>

## RG-07 — Roche claire sur fond blanc

- **Entrées** GEO-024, GEO-051 ou GEO-017, fond et plateau blancs mats.
- **Étapes** Cadrer les faces et le relief, contrôler exposition et niveaux puis garder la même balance des blancs pour variante.
- **Résultat attendu** Texture claire et arêtes lisibles, ombre naturelle et hautes lumières conservées.
- **Défauts** Écrêtage, contraste récupéré en recolorant la pierre, blanc uniforme.
- **Preuve** RAW ou sortie de travail et histogramme, détail à résolution de sortie.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-08"></a>

## RG-08 — Galets sombres diffus et rasant

- **Entrées** GEO-084 et GEO-077, parent défini et palette mesurée.
- **Étapes** Rendre sec en lumière diffuse puis rasante, répéter sur humidité calibrée sans modifier le cadrage.
- **Résultat attendu** Lecture du grain et de la forme noire/grise sans brillance totale ni aplats.
- **Défauts** Noirs bouchés, vernis ou reflets hérités de la photo.
- **Preuve** Quatre cadrages comparables et valeurs d’exposition documentées.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-09"></a>

## RG-09 — Clay et wireframe du rocher repère

- **Entrées** GEO-076 et source Blender, caméra à hauteur humaine.
- **Étapes** Afficher géométrie évaluée puis maillage de jeu et ses LOD. Inspecter une cavité et un point d’appui.
- **Résultat attendu** Les grandes fractures et la masse existent en géométrie, le détail réduit reste fidèle.
- **Défauts** Contours de primitive, trous fantômes, intersections de faces et base tronquée visible.
- **Preuve** Plan d’ensemble clay, macro wireframe et triangles mesurés par LOD.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-10"></a>

## RG-10 — Macro de croûte d’altération

- **Entrées** GEO-072 et face fraîche du même asset, éventuellement GEO-066.
- **Étapes** Placer un réglet de macro, comparer coupe et peau avec même lumière, désactiver mousse et wetness.
- **Résultat attendu** La croûte se lit dans le volume et dans la matière. Les zones de transition correspondent au témoin.
- **Défauts** Motif d’écorce de bois, patine uniforme, grain grossi ou limite de couleur décollée.
- **Preuve** Macro peau/tranche, épaisseur mesurée ou cible déclarée et capture sans overlays.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-11"></a>

## RG-11 — Échelle gravillon et bloc

- **Entrées** GEO-091 ou GEO-092, GEO-063 et repère 1 m.
- **Étapes** Vérifier dimensions importées, placer les deux au même repère, faire un plan commun et une macro.
- **Résultat attendu** Les axes b correspondent aux classes et le bloc conserve sa texture à une autre échelle.
- **Défauts** Facteur d’import, grain du patch surdimensionné, vue commune sans repère.
- **Preuve** Cotes en mm/m, plan commun et macro du gravillon avec réglet.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-12"></a>

## RG-12 — Distribution d’un patch de gravier

- **Entrées** GEO-092–095 ou GEO-098, seed et distribution b cible.
- **Étapes** Échantillonner plusieurs sous-zones et comparer histogrammes de la sortie et du profil. Inspecter bords et matrice.
- **Résultat attendu** Plages de tailles, amas et proportion de vides plausibles au regard du témoin.
- **Défauts** Uniformité, grille, grains hors classe ou flottants et répétitions de motifs.
- **Preuve** Histogrammes, nombre de mesures, vues zénithal et rasante à échelle.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-13"></a>

## RG-13 — Appuis d’un groupe de galets

- **Entrées** GEO-089 et GEO-090, lit et matrice visibles.
- **Étapes** Inspecter en coupe et à ras, déplacer un niveau d’eau d’essai si disponible. Observer orientation et vides.
- **Résultat attendu** Le lit porte les galets avec appuis et enfouissement cohérents. Les orientations sont justifiées.
- **Défauts** Pavage régulier, pierres suspendues ou recouvrements grossiers.
- **Preuve** Capture clay/Player, coupe et décompte de défauts d’appui visibles.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-14"></a>

## RG-14 — Contact bloc-terre à faible angle

- **Entrées** GEO-073, couche GEO-110 et patch de litière si pertinent.
- **Étapes** Placer sur profil témoin, cadrer à 10–30 cm et au niveau du sol, couper sous le collet.
- **Résultat attendu** Le volume se poursuit dans le sol et le raccord suit la matière et le relief.
- **Défauts** Halo AO, pied plat à découvert, lévitation et terre en couronne uniforme.
- **Preuve** Trois vues de contact, coupe et profondeur d’ancrage en m.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-15"></a>

## RG-15 — Bloc sur pente et pivot

- **Entrées** GEO-063 ou GEO-073, pente faible puis plus forte et zones d’appui déclarées.
- **Étapes** Projeter les ancres, varier orientations autorisées et vérifier collision de pied et sommet.
- **Résultat attendu** Position stable et vraie portée aux deux pentes, trajets consistants.
- **Défauts** Tous les blocs alignés à la normale, pénétration de points hauts ou collision flottante.
- **Preuve** Pose, pente, inclinaison, vues du plan d’appui et tracé du collider.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-16"></a>

## RG-16 — Racines contournant la pierre

- **Entrées** GEO-074 ou GEO-121, arbre et racines distincts.
- **Étapes** Activer vraie géométrie d’exclusion, suivre un trajet de racine en vue haute, en coupe et au niveau du joueur.
- **Résultat attendu** Chaque racine est reliée à l’arbre et contourne le volume ou entre par une vraie fissure.
- **Défauts** Traversée de plein, segment libre sans appui, matériau incrusté, capsule bloquée.
- **Preuve** Coupes et vue sans arbres/avec arbres, ancrages et trajet capsule.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-17"></a>

## RG-17 — Mousse et lichens indépendants

- **Entrées** GEO-147, GEO-148, roches parents et éléments de flore validés.
- **Étapes** Afficher le support seul puis chaque couche et les deux si coexistence documentée. Répéter en humide.
- **Résultat attendu** Le matériau parent reste valide dans chaque état. Colonies attachées et à bonne échelle.
- **Défauts** Vert uniforme, aspect feuille pour lichen crustacé, étirement en LOD.
- **Preuve** Paires de captures et relevé de coût pour overlay ou instances.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-18"></a>

## RG-18 — Fissure déjà colonisée

- **Entrées** GEO-149 et taxon de substrat attesté.
- **Étapes** Inspecter géométrie, poche, racines et attaches. Regarder de face et dans la fente. Retirer le taxon pour vérifier le support.
- **Résultat attendu** Fente, matériau et plante suivent une microstation plausible.
- **Défauts** Plante traversant le plein, poche flottante ou dimension insuffisante.
- **Preuve** Macro avec repère, coupe et fiche de taxon jointe au manifeste.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-19"></a>

## RG-19 — Litière vers terre nue

- **Entrées** GEO-103/105 et GEO-110 ou GEO-117.
- **Étapes** Assembler bord irrégulier, balayer à ras et en vue haute sous diffuse. Comparer deux niveaux de détail.
- **Résultat attendu** Fragments s’espacent progressivement, matrice continue et densité crédible.
- **Défauts** Bord de dalle, bande linéaire, feuilles trop grandes ou AO masquant les zones vides.
- **Preuve** Zénithal et rasante, échelle des feuilles et profil d’épaisseur.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-20"></a>

## RG-20 — Coupe de berge et horizons

- **Entrées** GEO-145, profil pédologique identifié et composants pertinents.
- **Étapes** Monter la coupe, annoter horizons et dépôts, vérifier racines et couche érodée à plusieurs niveaux d’eau.
- **Résultat attendu** Épaisseurs, limites et structures soutenues par un pédon ou un choix d’art déclaré.
- **Défauts** E et B imposés partout, faux trait d’eau, racines traversant l’hôte.
- **Preuve** Coupe cotée, superposition au pédon, captures état sec et niveau bas.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-21"></a>

## RG-21 — Couture Terrain Layer/patch

- **Entrées** Terrain Lit et patch GEO-098, GEO-110 ou GEO-134.
- **Étapes** Placer deux tuiles et un patch, observer height et normales à la couture, rejouer à chaud au Player.
- **Résultat attendu** Échelle et lumière continues avec matériaux et LOD prévus, changement de hauteur interprétable.
- **Défauts** Z-fighting, bord noir, normal ou texture qui change d’échelle ou de direction.
- **Preuve** Captures passes et mesures texels/m et écart de bord.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-22"></a>

## RG-22 — Bord de sentier progressif

- **Entrées** GEO-117, GEO-126 et/ou GEO-127.
- **Étapes** Marcher du centre à la forêt puis revenir, observer la largeur du mélange et la densité de végétation.
- **Résultat attendu** Bord irrégulier et continu, mélange par hauteur, sol réel et contact visuel stable.
- **Défauts** Bande de peinture, motif répétitif, couture alpha et végétation perçant le chemin.
- **Preuve** Trajet de marche, coupe transversale et vue à l’œil.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-23"></a>

## RG-23 — Rigoles et pente

- **Entrées** GEO-123, terrain à pente et exutoire suffisamment visible.
- **Étapes** Noter altitudes le long du thalweg et profils transverses. Comparer au champ d’écoulement ou essai identifié.
- **Résultat attendu** Rigoles se raccordent à l’aval et à des conditions de ruissellement cohérentes.
- **Défauts** Remontée de l’eau, largeur métronomique ou spline déconnectée du relief.
- **Preuve** Coupe de pente et série d’altitudes aux points repérés, vue du ruissellement.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-24"></a>

## RG-24 — Lit et galets sous eau claire

- **Entrées** GEO-090 et GEO-086, eau HDRP ou fournisseur existant.
- **Étapes** Comparer lit sec, immergé et rasant depuis rive. Faire varier l’angle, relever profondeur locale.
- **Résultat attendu** Galets lisibles à la distance attendue, appuis cohérents et optique d’eau distincte.
- **Défauts** Reflet doublé, caustiques peintes, discontinuité de normals et galets flottants.
- **Preuve** Vues d’état, paramètres d’eau et distance/profondeur.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-25"></a>

## RG-25 — Ligne d’immersion évolutive

- **Entrées** GEO-086 et GEO-152, niveau bas et haut avec datum commun.
- **Étapes** Changer niveau sans remplacer textures. Observer transition au même point et mouvement depuis rive.
- **Résultat attendu** Limite suit le niveau, humidité résiduelle reliée à un champ, teinte du parent conservée.
- **Défauts** Ligne peinte, changement de UV, scintillement ou offset d’altitudes.
- **Preuve** Séquence niveau mesuré et coupe au même repère.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-26"></a>

## RG-26 — Pluie et rugosité

- **Entrées** GEO-001, GEO-116 ou GEO-124, scénario sec/averse horodaté.
- **Étapes** Garder exposition fixe, afficher valeur et roughness de matière, déclencher un état du fournisseur ou fixture.
- **Résultat attendu** Réponse progressive et relative à la matière, sans reflets d’eau accumulés deux fois.
- **Défauts** Bascule instantanée inexpliquée, tout vernis, simulation non identifiée.
- **Preuve** Courbe du champ, captures sec/transition/humide et statut du fournisseur.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-27"></a>

## RG-27 — Séchage différentiel et abri

- **Entrées** GEO-072 et GEO-147, zones comparables à l’abri et exposées.
- **Étapes** Appliquer pluie puis arrêt, enregistrer état reçu et masques par échantillon à plusieurs instants.
- **Résultat attendu** Les surfaces lisent le même scénario et évoluent selon rétention, exposition et matière.
- **Défauts** Pied sec en premier sans cause, état bloqué, champs en cadence différente.
- **Preuve** Chronologie, deux séries comparées et réglages du modèle de réponse.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-28"></a>

## RG-28 — Neige et orientation

- **Entrées** GEO-076 ou GEO-142, faces hautes, dessous et variante de dépôt.
- **Étapes** Injecter ou lire état neige, exposer masques d’orientation et abri, regarder à plusieurs niveaux d’eau.
- **Résultat attendu** Dépôt compatible avec rétention et géométrie, épaisseur visible si prévue.
- **Défauts** Couverture uniforme des verticales, dessous et parties immergées sans contexte.
- **Preuve** Vues dessus/profil/dessous, paramètres et échelle d’épaisseur.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-29"></a>

## RG-29 — Givre et gel

- **Entrées** Roche à zone abritée et état de température/humidité documenté.
- **Étapes** Comparer état hors gel, sous gel et après retour. Observer le signal et coût sur matière sèche de référence.
- **Résultat attendu** Givre localisé selon exposition et paramètres du propriétaire, variation réversible et plausible.
- **Défauts** Verre brillant uniforme, neige confondue avec givre, gel permanent artificiel.
- **Preuve** Chronologie de champs, macro de la réponse et capture en mouvement.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-30"></a>

## RG-30 — Boue humide et sèche

- **Entrées** GEO-124 ou GEO-133, éventuellement GEO-132, providers d’état.
- **Étapes** Comparer matrice, creux et fissures sèches, contrôler la livraison statique et son interface avec le fluide.
- **Résultat attendu** Géométrie de retrait seulement dans les variantes appropriées et flux fourni ailleurs.
- **Défauts** Second solveur, fissures permanentes sous toutes les eaux, matière uniformément spéculaire.
- **Preuve** Coupe d’état, rapport d’interface et captures du même coupon.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-31"></a>

## RG-31 — Ressaut de cascade et raccord eau

- **Entrées** GEO-143 avec GEO-141, sections de chenal et volume d’eau.
- **Étapes** Aligner la lèvre, lire amont/aval et vérifier raccord, séparation et obstacle à différents débits d’essai.
- **Résultat attendu** Lame rejoint un trajet aval plausible et l’eau ne traverse pas le solide.
- **Défauts** Lame flottante ou contrariée, géométrie d’eau dans export de roche, rupture de datum.
- **Preuve** Coupes, positions de lèvre et vidéo/captures de trajectoire.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-32"></a>

## RG-32 — Résurgence et chenal aval

- **Entrées** GEO-144, source déclarée et points bas du terrain.
- **Étapes** Lire altitudes source/lit, regarder dans ouverture et visualiser la connexion vers l’aval avec niveau d’essai.
- **Résultat attendu** Ouverture volumétrique et parcours aval continus, dépôts seulement si justifiés.
- **Défauts** Source imprimée, remontée artificielle ou tuf sans source chimique.
- **Preuve** Profil d’altitudes, macro d’ouverture et capture du trajet.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-33"></a>

## RG-33 — Soleil rasant et contact

- **Entrées** Bloc, raccord de terre, matériau sec et source lumineuse réglée.
- **Étapes** Faire tourner soleil ou objet de façon contrôlée, capturer lumière rasante et position diffuse.
- **Résultat attendu** Ombre dépend de la géométrie, relief plausible et couche de détail stable.
- **Défauts** Ombre double, normal inversée, surbrillance, fausse AO de pied.
- **Preuve** Paire de captures, angles d’éclairage et passe normale.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-34"></a>

## RG-34 — Jour, nuit et lumière indirecte

- **Entrées** Matière parent et roche claire/sombre, profils de lumière identifiés.
- **Étapes** Rejouer les mêmes poses en jour, nuit et lumière surtout indirecte, avec exposition consignée.
- **Résultat attendu** Identité du matériau et proportions conservées sans artefact de réflectance.
- **Défauts** Albédo avec soleil peint, émissif involontaire, noir ou bleu uniforme, apparition de LUT masquante.
- **Preuve** Triptyque, réglages d’exposition et distinction entre lumière et matière.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-35"></a>

## RG-35 — LOD gros bloc et petit galet

- **Entrées** GEO-076 et GEO-077 ou GEO-078, distances et FOV actifs.
- **Étapes** Approcher puis s’éloigner aux vitesses prévues, répéter sur trois angles et noter transitions et culling.
- **Résultat attendu** Grandes fractures et appuis tiennent, densité et grain s’éteignent sans popping.
- **Défauts** Perte brusque de volume, ombres flottantes, changement de contact, trous de culling.
- **Preuve** Séquence, taille à l’écran, seuils et triangles mesurés par LOD.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-36"></a>

## RG-36 — Collisions d’un gué et du terrain

- **Entrées** GEO-087, terrain de référence et contrôleur réel, éventuellement GEO-122.
- **Étapes** Marcher dans les deux sens et de biais, vérifier entrée, sortie, seuil et pente, visualiser colliders.
- **Résultat attendu** Capsule franchit les appuis autorisés avec collision enveloppe et vraie hauteur d’eau.
- **Défauts** Bloc invisible, chute, marche supérieure au réglage, recouvrement de proxies.
- **Preuve** Tracé de trajet, capture gizmos et pentes/marches mesurées.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-37"></a>

## RG-37 — Marche sur gravier sans à-coups

- **Entrées** GEO-092/098 ou GEO-119, colliders documentés.
- **Étapes** Marcher au pas normal puis près du bord, comparer plateforme lisse et patch, enregistrer hauteur caméra et collisions.
- **Résultat attendu** Micro-grains décoratifs et marche continue, les gros obstacles se lisent sur le chemin.
- **Défauts** Micro-saccades par gravillon, collision sans représentation et rebond de caméra.
- **Preuve** Traces de caméra, collider count, captures de mouvement et identifiant de contrôleur.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-38"></a>

## RG-38 — Tags audio de surface

- **Entrées** Sol, roc sec/mouillé, gravier, sable, litière, boue, provider audio si disponible.
- **Étapes** Rejouer contacts et transitions en observant tags émis. Consigner ce qui est câblé, tester le repli s’il est absent.
- **Résultat attendu** Le système son reçoit la surface cohérente avec le point de contact et l’état réellement exposé.
- **Défauts** Tag par matériau de rendu erroné, bascule rapide au bord, voix ou son fantôme.
- **Preuve** Journal des tags horodatés, capture et attribution du propriétaire.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-39"></a>

## RG-39 — Population de pierres

- **Entrées** Bloc, petits clastes et patch de gravier, build de mesure.
- **Étapes** Mesurer référence, puis groupes 10/100/1000 adaptés, variantes colliders et ombres à réglages identiques.
- **Résultat attendu** Les deltas orientent choix d’instances, patches, mips et culling avec lecture conservée.
- **Défauts** Budget extrapolé sans mesures, mille colliders fins et culling de scène entière.
- **Preuve** p50/p95 CPU et GPU, tris, draws/SetPass, mémoire, profil, résolutions et état des ombres.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-40"></a>

## RG-40 — Scène forestière mixte

- **Entrées** Parcelle 30 × 30 m, roches, eau, arbres, flore et météo disponible.
- **Étapes** Parcourir mêmes trajets avec et sans géologie ou états différenciés, capturer groupes et pires combinaisons.
- **Résultat attendu** Contacts, références, coûts et transitions demeurent compatibles avec les autres systèmes.
- **Défauts** Saturation d’ombres ou de couches, asset flottant, eau ou végétation intégrée au mauvais objet.
- **Preuve** Séquence de Player, rapport de scène et deltas par passe/mémoire.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-41"></a>

## RG-41 — Réimport FBX et GUID

- **Entrées** FBX de test versionné, .meta, prefab et matériaux, copie de travail contrôlée.
- **Étapes** Noter GUID, overrides et cotes, réimporter même chemin après changement source autorisé, contrôler références et matériau.
- **Résultat attendu** GUID, dépendances et modifications attendues se maintiennent. Les tailles et tangentes restent valides.
- **Défauts** GUID remplacé, lien de matériau perdu, sous-asset orphelin et axes altérés.
- **Preuve** Diff contrôlé, paires de GUID et preuve de réimport Unity.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-42"></a>

## RG-42 — Catalogue et doublons

- **Entrées** Annexe source, index JSON et Markdown, dossier des paires et script geo_catalog.py.
- **Étapes** Comparer les entrées d’origine et exécuter validation des références. Tester recherche accentuée/EN et une incohérence introduite dans une copie.
- **Résultat attendu** Chaque ID possède une paire retrouvable et l’outil signale doublon, fichier manquant ou lien invalide.
- **Défauts** GEO oublié, statut inventé, erreur de chemin ou mauvaise catégorie.
- **Preuve** Sorties du validateur et des tests de recherche, comptage par catégorie.
- **Statut** Réussi sur le catalogue initial. [Preuves de validation](../../../../../docs/validation/GEOLOGY_GROUND_SKILL.md)

<a id="rg-43"></a>

## RG-43 — Reproductibilité seed et retouches

- **Entrées** Profil seedé et deux variantes, collection de retouches et staging.
- **Étapes** Générer deux fois, comparer paramètres et sorties, réappliquer une correction manuelle puis relancer au même ID.
- **Résultat attendu** Les entrées identiques reproduisent la sortie de référence et les retouches restent attribuées à leur variante.
- **Défauts** Hasard global, scripts qui effacent le sculpt, écart silencieux ou doublon d’export.
- **Preuve** Manifeste, seed par variante, comparaison de mesures et preuve avant/après.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.

<a id="rg-44"></a>

## RG-44 — Inventaire du prefab et du studio

- **Entrées** Source avec plateau, appareils et lumières cohérents, FBX et prefab de jeu.
- **Étapes** Exporter la liste de jeu, inspecter hiérarchie importée puis rechercher les accessoires de studio dans le prefab et dépendances.
- **Résultat attendu** Seuls objets jeu, colliders et matériaux requis figurent dans les artefacts exportés.
- **Défauts** Plateau, cible, repère ou éclairage présent, dépendance à la scène de studio.
- **Preuve** Inventaire d’objets avant/après, captures du prefab isolé et export traçable.
- **Statut** À exécuter avec les futurs assets et fournisseurs du scénario.
