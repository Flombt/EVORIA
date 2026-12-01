# Catalogue des 36 profils lumineux

Chaque profil est un contexte reproductible. Résoudre d’abord le snapshot à partir des autorités du monde ou d’une fixture identifiée, puis choisir le profil qualité et la méthode de rendu réellement disponible. Les mesures indiquent les données à recueillir. L’état d’exécution des essais est dans la [matrice](test-matrix.md).

Pour préparer un profil, recopier le [gabarit](../assets/templates/lighting-profile.json) et renseigner le site, la scène, le seed si pertinent, les versions et la source des paramètres. On peut afficher une fiche ciblée avec `python scripts/lighting_catalog.py profile LGT-009` depuis la racine du skill, ou rechercher ses titres avec `rg '^## LGT-' references/lighting-profiles.md`.

## LGT-001 — Nuit sans lune

- **Objectif**. Préserver le faible éclairement et le contraste entre clairière et canopée.
- **Entrées**. Soleil sous −18°, lune sous horizon ou nouvelle sans direct observable, ciel nocturne documenté.
- **Récepteurs**. Sol, feuillage, clairière, eau calme.
- **Direct et diffus**. Direct céleste négligeable, diffuse d’étoiles et d’airglow selon visibilité. Vérifier le retrait des bakes de jour.
- **Ombres**. Occultation de ciel par couvert. Vérifier l’absence de longues ombres solaires.
- **Reflets**. Ciel nocturne avec reflets faibles, sonde datée.
- **Volume**. Brume faible en absence de source forte, densité selon météo.
- **Exposition**. Audit fixe nuit. Jeu adaptatif borné, aide de lisibilité tracée.
- **Mesures**. Éclairement horizontal et rapport de patchs gris clairière/canopée.
- **Repli**. Ciel de nuit qualifié avec occultation statique documentée.
- **Acceptation**. La clairière reste distincte, l’eau et le sol perdent le rebond de midi.
- **Scénarios**. T07, T16, T29

## LGT-002 — Pleine lune dégagée

- **Objectif**. Rendre l’orientation et le reflet lunaires observables à leur ordre de grandeur.
- **Entrées**. Pleine lune haute, nuages absents, ciel sans lumière artificielle, Soleil sous horizon. [Entrée lumineuse d’essai](../assets/examples/lighting-input.moon.fixture.json)
- **Récepteurs**. Bassin, rocher, arbre et neige ou sol clair.
- **Direct et diffus**. Direct lunaire calibré sur plan et faible diffuse du ciel.
- **Ombres**. Lune prioritaire dans les cascades, ombres reliées au couvert et au relief.
- **Reflets**. Reflet lunaire mobile sur l’eau et réponse de sonde de nuit.
- **Volume**. Brume optionnelle faible, test à densité constante.
- **Exposition**. Audit fixe identique à T16. Jeu adaptatif nocturne à limites définies.
- **Mesures**. Direct normal, orientation d’ombre et trajectoire du reflet selon la vue.
- **Repli**. Ombre de la source dominante et ciel dynamique, sondes locales si compatibles.
- **Acceptation**. Les ombres et le reflet s’orientent avec la lune et diminuent quand elle est masquée.
- **Scénarios**. T16, T18, T32, T33, T34, T40

## LGT-003 — Croissant lunaire

- **Objectif**. Éprouver le changement non linéaire de clarté avec la phase.
- **Entrées**. Croissant montant ou descendant, élévation et distance relevées, ciel comparable à LGT-002.
- **Récepteurs**. Feuilles, dalle étalon, clairière et eau.
- **Direct et diffus**. Direct calculé par la loi de phase et atmosphère. Ciel nocturne comme base diffuse.
- **Ombres**. N’étudier une ombre lunaire que si la contribution est au-dessus du seuil visuel calibré.
- **Reflets**. Reflet faible au bon angle, test A/B avec lune masquée.
- **Volume**. Densité fixe pour isoler la phase.
- **Exposition**. Audit même EV que LGT-002. Jeu adaptation nuit bornée.
- **Mesures**. Sur plan comparable, relever éclairement et ratio pleine lune/croissant avec phase et altitude.
- **Repli**. Diffuse nocturne et disque cohérents si les ombres fines ne valent pas le coût.
- **Acceptation**. Le flux est inférieur à celui de la pleine lune dans les mêmes conditions et suit la phase sans coupure.
- **Scénarios**. T16, T18, T32

## LGT-004 — Nuit nuageuse

- **Objectif**. Vérifier occultation du ciel et décroissance locale du direct lunaire.
- **Entrées**. Nuit, astres connus, couverture évolutive, pollution lumineuse explicitée.
- **Récepteurs**. Canopée, clairière, eau et surfaces humides.
- **Direct et diffus**. Atténuer la lune sous couche et recalculer la diffuse nocturne selon provenance du ciel.
- **Ombres**. Ombre lunaire varie avec visibilité. Mesurer la suppression lorsqu’elle est occultée.
- **Reflets**. Update de l’environnement nocturne, contrôle à bord de nuage.
- **Volume**. Volume nuageux ou couche approximée avec fog indépendant identifié.
- **Exposition**. Audit EV nuit fixe. Jeu adaptation sans surcompensation brusque.
- **Mesures**. Opacité, éclairement avec/sans nuage et latence du reflet.
- **Repli**. Ciel couvert cohérent et courbe d’atténuation identifiée.
- **Acceptation**. Les astres passent derrière les nuages avec un effet lumineux cohérent sur les récepteurs.
- **Scénarios**. T16, T19, T20, T32

## LGT-005 — Aube astronomique

- **Objectif**. Suivre les premiers gradients et l’effacement d’étoiles faibles.
- **Entrées**. Soleil géométrique entre −18° et −12° montant, site et ciel clairs, lune relevée.
- **Récepteurs**. Horizon, ciel et silhouettes au premier plan.
- **Direct et diffus**. Diffuse croissante selon position du Soleil, direct solaire nul dans la géométrie test.
- **Ombres**. Garder le contexte d’ombre nocturne et reprendre priorité selon état des sources.
- **Reflets**. Mettre à jour couleur basse sur l’eau et l’environnement.
- **Volume**. Voile d’atmosphère dépendant du trajet, comparer sans volume local.
- **Exposition**. Audit fixe calé pour les basses luminances. Jeu limite temporelle sur adaptation.
- **Mesures**. Courbe ciel par hauteur, date/révision et nombre d’étoiles visibles au seuil défini.
- **Repli**. Interpolation de ciel documentée sur l’élévation.
- **Acceptation**. La luminosité et les étoiles évoluent continûment au franchissement de −18°.
- **Scénarios**. T07, T08, T10

## LGT-006 — Aube nautique

- **Objectif**. Faire émerger les silhouettes de crêtes avant le direct.
- **Entrées**. Soleil entre −12° et −6° montant, horizon libre et points de vue en vallée.
- **Récepteurs**. Crêtes, cimes, sentier et ciel.
- **Direct et diffus**. Diffuse progressive suivant le ciel. Garder la lune si elle est visible.
- **Ombres**. Relief visible en silhouettes et faible fill. Comparer obstruction entre vallée et sommet.
- **Reflets**. Sphère chrome et eau suivent le gradient d’horizon.
- **Volume**. Diffusion à longue distance, brume locale optionnelle constante pour A/B.
- **Exposition**. Audit fixe sur une plage de crépuscule. Jeu adaptation progressive.
- **Mesures**. Contraste de silhouettes à deux distances et évolution des moyennes linéaires.
- **Repli**. Ciel interpolé à référence donnée et relief géométrique.
- **Acceptation**. Les plans deviennent lisibles progressivement, sans ombre solaire prématurée.
- **Scénarios**. T07, T10, T11

## LGT-007 — Aube civile

- **Objectif**. Lire la diffuse et la rosée avant et autour du lever.
- **Entrées**. Soleil de −6° au lever local, présence de rosée publiée par météo, ciel variable.
- **Récepteurs**. Feuilles, herbes, roches sèches/humides et sources d’eau.
- **Direct et diffus**. Diffus croissant. Direct apparaît avec visibilité locale définie.
- **Ombres**. Relief sépare premier direct et fond diffus. Tester ombre locale.
- **Reflets**. Microreflets de rosée et ciel à orientation contrôlée.
- **Volume**. Brume matinale si publiée, avec densité et zones relevées.
- **Exposition**. Audit exposition fixe au sein de chaque prise A/B. Jeu auto borné pendant la transition.
- **Mesures**. Direct et diffus par plan, contraste et position des reflets des gouttes.
- **Repli**. Reflets du ciel et éclairage diffus natif, rosée simplifiée non émissive.
- **Acceptation**. La rosée suit la source et la visibilité évolue progressivement avant le lever.
- **Scénarios**. T10, T11, T45

## LGT-008 — Heure bleue

- **Objectif**. Éprouver un état diffus frais et nuancé avant le lever ou après le coucher.
- **Entrées**. Soleil proche de l’horizon, altitude négative selon le cas, faible direct local, couverture spécifiée.
- **Récepteurs**. Sol, feuilles, reflets d’eau et horizon.
- **Direct et diffus**. Diffuse dominante, tonalité dépendante du ciel et du trajet.
- **Ombres**. Pénombre diffuse et ombres géométriques résiduelles selon source.
- **Reflets**. Reflet de gradient, aucune couleur figée dans l’eau.
- **Volume**. Brume optionnelle, compare par ciel seul et volume actif.
- **Exposition**. Audit balance neutre et EV fixe. Jeu adaptation bornée.
- **Mesures**. Chromaticité ciel et patch gris, contraste entre zones en ciel ouvert/couvert.
- **Repli**. Profil de ciel interpolé et carte d’environnement cohérente.
- **Acceptation**. Les matériaux gardent leur identité sous diffuse, l’effet varie avec le ciel et la vue.
- **Scénarios**. T10, T15, T32

## LGT-009 — Lever derrière le sommet

- **Objectif**. Vérifier l’entrée du direct du sommet vers la vallée.
- **Entrées**. Soleil rasant et horizon local issu du relief, pente exposée et crête occultante.
- **Récepteurs**. Sommet, clairière basse, sol et arbres.
- **Direct et diffus**. Direct conditionné par géométrie. Diffuse reste présente sous l’ombre.
- **Ombres**. Comparaison du masque sur ligne crête–récepteur aux cascades à deux distances.
- **Reflets**. Éclairement des zones d’eau selon le même direct et le ciel correspondant.
- **Volume**. Brume de vallée seulement si prévue, shafts suivent crêtes et trouées.
- **Exposition**. Audit EV de lever fixe. Jeu auto avec temps de transition.
- **Mesures**. Instant d’apparition du disque et de la lumière, masque en deux poses.
- **Repli**. Shadow map ou masque d’horizon vérifié, garder la diffuse.
- **Acceptation**. La vallée reçoit le direct au passage géométrique attendu, avec continuité au bord de l’ombre.
- **Scénarios**. T11, T12, T13, T44

## LGT-010 — Heure dorée matinale

- **Objectif**. Lire volumes, ombres longues et transmission végétale sous source rasante.
- **Entrées**. Soleil visible et bas, ciel clair à nuages fins, état de rosée relevé.
- **Récepteurs**. Feuilles, écorce, racines et sols en travers du rayon.
- **Direct et diffus**. Direct chaud si atmosphère le prévoit et diffuse de ciel calibrée.
- **Ombres**. Ombres longues à pénombre fonction de distance, contrôler alpha et LOD.
- **Reflets**. Spéculaire local de gouttes, feuilles et bassin sur la direction réelle.
- **Volume**. Brume modérée en présence d’humidité, passage dans une trouée.
- **Exposition**. Audit EV fixe et source déplacée entre prises. Jeu adaptation près/sous canopée.
- **Mesures**. Longueur d’ombre, réponse du dos des feuilles et contact des racines.
- **Repli**. Ombres raster et transmission native compatible.
- **Acceptation**. Les détails émergent avec l’angle, le dos des feuilles réagit à l’occultation et aux nervures.
- **Scénarios**. T13, T21, T23, T25, T45

## LGT-011 — Matinée dégagée

- **Objectif**. Suivre le mouvement continu des motifs de canopée.
- **Entrées**. Soleil montant, nuages faibles, météo publie vent et séchage s’ils sont actifs.
- **Récepteurs**. Arbres, fougères, sol et sentier.
- **Direct et diffus**. Direct croît selon altitude et transmission. Ciel règle la diffuse.
- **Ombres**. Filmer déplacement du motif et géométrie au vent sur le sol.
- **Reflets**. Révisions du ciel et réponse des feuillages sans captures superflues.
- **Volume**. Volume bas stable ou rosée dissipée selon état.
- **Exposition**. Audit fixe. Jeu adaptation lors de la marche sous feuillage.
- **Mesures**. Déplacement d’ombre et révision, contraste ombre/clairière, indicateur de wetness.
- **Repli**. Ombres proches de caster réel et ambiance de ciel.
- **Acceptation**. L’ombre et le matériel suivent une progression propre à leurs entrées.
- **Scénarios**. T07, T09, T25, T26, T46

## LGT-012 — Midi solaire

- **Objectif**. Calibrer direct, hautes lumières et reflets autour de la culmination locale.
- **Entrées**. Culmination au site, relief et ciel dégagés, surfaces étalons à orientations connues.
- **Récepteurs**. Plan gris, chrome, sols, neige optionnelle et eau.
- **Direct et diffus**. Relever direct normal puis projection horizontale. Diffuse du ciel séparée.
- **Ombres**. Ombres courtes relatives au site, test sur poteau et végétation.
- **Reflets**. Tester réflexion rasante et reflets saturés à la surface.
- **Volume**. Densité constante ou désactivée pour mesurer direct/diffus.
- **Exposition**. Audit EV fixe et capture linéaire. Jeu adaptation et contrôle des limites hautes.
- **Mesures**. Lux par géométrie, luminance sur gris, clipping et plage de scène.
- **Repli**. Raster, environnement de ciel, captures linéaires disponibles.
- **Acceptation**. Le signal et la longueur d’ombre suivent l’orientation et la scène reste lisible.
- **Scénarios**. T03, T13, T14, T17, T36, T48

## LGT-013 — Après-midi

- **Objectif**. Comparer les directions et le contraste du paysage à plusieurs instants.
- **Entrées**. Angle décroissant après la culmination, même météo ou transition enregistrée.
- **Récepteurs**. Lisière, sentier, troncs, eau calme.
- **Direct et diffus**. Direction et intensité issues du même snapshot, balance ciel/direct contrôlée.
- **Ombres**. Coïncidence motifs de canopée et pentes à plusieurs pas.
- **Reflets**. Changement de reflet et d’angle de vue, vérification des sondes.
- **Volume**. Densité et froxel budget stables pendant la rotation solaire.
- **Exposition**. Audit fixe. Jeu traversée dans les deux sens sans pompage.
- **Mesures**. Direction, contraste de trois mires et cadence des caches.
- **Repli**. Ciel et shadow map, mise à jour des sondes amortie.
- **Acceptation**. Les motifs et contrastes évoluent avec l’angle et restent stables à travers les LOD.
- **Scénarios**. T07, T25, T26, T32, T56

## LGT-014 — Heure dorée du soir

- **Objectif**. Qualifier lumière rasante et trajet d’un reflet à la rive.
- **Entrées**. Soleil bas décroissant et dégagé, surface animée et caméra enregistrées.
- **Récepteurs**. Rivière, galets, mousse, lisière et troncs.
- **Direct et diffus**. Direct rasant filtré par atmosphère, diffuse de ciel maintenue.
- **Ombres**. Vérifier allongement des ombres et masque des berges.
- **Reflets**. Traînée solaire suit normales, source et observateur.
- **Volume**. Fog éventuel mesuré en contre-jour et de côté.
- **Exposition**. Audit EV fixe, deux poses d’eau. Jeu adaptation au passage de la rive au sous-bois.
- **Mesures**. Éclairement, orientation ombre et déplacement du centre du glint.
- **Repli**. Reflet direct natif avec ciel et sonde locale validée.
- **Acceptation**. Le glint glisse sous déplacement de la caméra et l’éclairage révèle les reliefs.
- **Scénarios**. T13, T35, T36, T54

## LGT-015 — Coucher voilé

- **Objectif**. Respecter un coucher dont teinte et contrastes dépendent du ciel.
- **Entrées**. Soleil au seuil de visibilité locale, aérosols ou nuages fins, horizon documenté.
- **Récepteurs**. Nuages, crête, feuillage et eau.
- **Direct et diffus**. Atténuer le direct au masque du disque. Diffuse peut encore venir des couches hautes.
- **Ombres**. Les ombres s’adoucissent ou perdent du contraste avec le direct.
- **Reflets**. Ciel et reflets suivent l’évolution sans teinte orange imposée.
- **Volume**. Extinction contrôlée à l’horizon et gradients d’altitude.
- **Exposition**. Audit EV fixe. Jeu transition d’adaptation avec ciel décroissant.
- **Mesures**. Courbes du direct, de la couleur du ciel et de la mise à jour spéculaire.
- **Repli**. Ciel interpolé et occultation cohérente du direct.
- **Acceptation**. L’extinction du direct respecte visibilité et météo, les couleurs sont modulées par le ciel.
- **Scénarios**. T15, T19, T32

## LGT-016 — Crépuscule du soir

- **Objectif**. Vérifier extinction du direct et retrait progressif de la diffuse.
- **Entrées**. Après coucher local, Soleil traverse bandes civile/nautique/astronomique, lune relevée.
- **Récepteurs**. Ciel, sol, crête, bassin et sous-bois.
- **Direct et diffus**. Direct solaire nul après occultation dans la géométrie testée. Diffuse puis contribution lunaire selon état.
- **Ombres**. Hystérésis d’ombre céleste et absence de bascule haute luminosité.
- **Reflets**. Mise à jour des sondes et caustiques décroissantes si eau.
- **Volume**. Atmosphère suit l’élévation, fog local maintenu si fourni.
- **Exposition**. Audit EV fixe par fenêtre de test. Jeu continuité et adaptation asymétrique.
- **Mesures**. Luminosité ciel et patchs, intensité de caustiques et priorité des cascades.
- **Repli**. Ciel nocturne progressif et voie raster sans bake diurne résiduel.
- **Acceptation**. Le direct cesse et le ciel décroît continûment, les reflets restent synchronisés.
- **Scénarios**. T07, T15, T18, T29, T40

## LGT-017 — Ciel couvert

- **Objectif**. Comparer la baisse du ratio direct/diffus et le contraste des ombres.
- **Entrées**. Couverture épaisse à l’angle du soleil choisi, pluie optionnelle séparée.
- **Récepteurs**. Sol, feuillage, relief et eau.
- **Direct et diffus**. Direct fortement atténué, diffuse issue du ciel couvert.
- **Ombres**. Vérifier perte de contraste et pénombre si une partie directionnelle subsiste.
- **Reflets**. Sphère miroir et eau reçoivent le ciel courant.
- **Volume**. Densité de fog séparée de celle des nuages.
- **Exposition**. Audit EV fixe A/B couvert/dégagé. Jeu adaptation selon le signal moyen.
- **Mesures**. Direct normal, éclairement sous ciel et contraste d’ombre.
- **Repli**. Ciel couvert et lumière atténuée native.
- **Acceptation**. La lisibilité provient de la diffuse et les récepteurs conservent leurs couleurs.
- **Scénarios**. T14, T20, T32

## LGT-018 — Nuages épars

- **Objectif**. Suivre les ombres spatiales en mouvement sans fluctuation globale.
- **Entrées**. Nuages distincts couvrant intermittence locale, vent par couche et altitude documentés.
- **Récepteurs**. Pentes, sol, arbres et bassin.
- **Direct et diffus**. Direct modulé par transmittance du trajet local, diffuse continue.
- **Ombres**. Masque d’ombre avance sur relief selon le champ, dissocier cascades.
- **Reflets**. Reflets du ciel en cours, consigner le retard des captures.
- **Volume**. Volume nuageux ou couche approximée avec bords évolutifs.
- **Exposition**. Audit EV fixe au passage de nuage. Jeu auto sans pompage au passage.
- **Mesures**. Position et temps de l’ombre, lumière de deux zones et révision cache.
- **Repli**. Couche et visibilité locale simplifiées à l’état météo courant.
- **Acceptation**. L’ombre se déplace dans le sens prévu, deux zones peuvent recevoir des niveaux différents.
- **Scénarios**. T19, T20, T32

## LGT-019 — Brouillard de vallée

- **Objectif**. Préserver la profondeur et relier les shafts aux sources et obstacles.
- **Entrées**. Densité de brume par zone, relief, éclairage rasant ou ciel couvert.
- **Récepteurs**. Crêtes, lisière, arbres et fond de vallée.
- **Direct et diffus**. Mesurer direct visible via les trouées et diffuse du ciel au travers du milieu.
- **Ombres**. Shafts suivent relief et branches, vérifier zone occultée.
- **Reflets**. Atténuer selon trajet et tester la brume dans le reflet si supportée.
- **Volume**. Fog local/global combinés selon leurs volumes, enregistrer g et extinction.
- **Exposition**. Audit EV fixe et parcours oblique. Jeu adaptation douce pendant traversée.
- **Mesures**. Contraste selon distance, visibilité, temps GPU et traces d’historique.
- **Repli**. Fog natif réduit ou loi analytique documentée.
- **Acceptation**. La profondeur varie avec trajet et l’occultation, le mouvement reste stable.
- **Scénarios**. T43, T44, T55

## LGT-020 — Brume de cascade

- **Objectif**. Relier l’éclairage du nuage de gouttes à la chute et à l’angle de vue.
- **Entrées**. Débit et volume de chute fournis, contre-jour et éclairage de côté.
- **Récepteurs**. Chute, bassin, embruns et roches proches.
- **Direct et diffus**. Direct éclaire les gouttes selon source et phase, diffuse du ciel en fond.
- **Ombres**. Les obstacles masquent le direct de la brume locale.
- **Reflets**. Reflets d’eau et embruns suivent la vue, évaluer leur présence dans la passe réelle.
- **Volume**. Volume d’impact et particules partagent le bilan de densité.
- **Exposition**. Audit EV fixe, vue de face et oblique. Jeu adaptation bornée dans l’approche.
- **Mesures**. Densité du volume, luminance sur deux angles, coût et reprojection.
- **Repli**. VFX de masse limité et volume compact ou analytique.
- **Acceptation**. La brume est localisée à la chute, orientée par la source et sans double voile.
- **Scénarios**. T42, T43, T44

## LGT-021 — Pluie légère

- **Objectif**. Observer le passage au mouillé sans bascule de matériau.
- **Entrées**. Pluie croissante, ciel et température relevés, stocks de film temporisés.
- **Récepteurs**. Roches, feuilles, sol, flaques et gouttes.
- **Direct et diffus**. Direct selon couverture, diffuse adaptée au ciel. États humides évoluent localement.
- **Ombres**. Ombres de contact cohérentes sous ciel diffus.
- **Reflets**. Spéculaire modifié par film, pores et flaque, sondes à jour.
- **Volume**. Rideau de pluie et fog distincts selon les données.
- **Exposition**. Audit EV fixe sec → mouillé. Jeu adaptation légère selon variation du ciel.
- **Mesures**. Film, rugosité, réflectance apparente et délai d’apparition.
- **Repli**. Bridge matériau limité à quelques familles et couche de pluie qualifiée.
- **Acceptation**. Les surfaces réagissent suivant leur état, la lumière reste cohérente au passage à la pluie.
- **Scénarios**. T45, T46, T47

## LGT-022 — Après l’orage

- **Objectif**. Éprouver le retour du ciel et la persistance du mouillage.
- **Entrées**. Fin d’événement, ciel en ouverture, flaques et dépôts conservés par propriétaires.
- **Récepteurs**. Pierrier, litière, sentier, eau et feuilles.
- **Direct et diffus**. Direct réapparaît selon couverture, diffuse suit le ciel courant.
- **Ombres**. Ombres reprennent au même emplacement et changent avec les nuages.
- **Reflets**. Sondes du ciel actualisées, reflets humides persistants.
- **Volume**. Brume résiduelle en zone basse si publiée, événement d’éclair clos.
- **Exposition**. Audit EV fixe pendant reprise. Jeu adaptation à la réouverture.
- **Mesures**. Horodatage fin de pluie, film humide, luminance et âge des captures.
- **Repli**. Garder l’état matériau et réduire la cadence de capture si nécessaire.
- **Acceptation**. Le ciel peut se dégager tandis que les dépôts évoluent selon leurs stocks.
- **Scénarios**. T19, T32, T46, T47, T61, T62

## LGT-023 — Éclair nocturne

- **Objectif**. Qualifier l’illumination spatiale et le mode confort.
- **Entrées**. Nuit orageuse, événement positionné daté et profil temporel borné, deux distances et obstacle.
- **Récepteurs**. Canopée, eau, brume et gouttes.
- **Direct et diffus**. Source locale temporaire, diffuse des nuages selon le trajet.
- **Ombres**. Ombre locale selon budget, occultation principale par relief.
- **Reflets**. Reflet de la source possible selon chemin, disparition selon enveloppe.
- **Volume**. Éclair de brume synchronisé, vérifier historique et extinction.
- **Exposition**. Audit EV fixe pour isoler l’énergie. Jeu deux modes de confort et adaptation.
- **Mesures**. Durée, amplitude, contraste, surface couverte et temps de rétablissement.
- **Repli**. Énergie réduite, source simple sans ombre si la scène le permet.
- **Acceptation**. L’éclairage décroît avec éloignement et masque, le mode confort réduit l’impact mesuré.
- **Scénarios**. T49, T50, T55

## LGT-024 — Averse ensoleillée

- **Objectif**. Tester coexistence de direct local et rideau de pluie, arc conditionnel.
- **Entrées**. Soleil visible et zone de gouttes éclairées, monde découpe les zones, vent courant.
- **Récepteurs**. Prairie, rideau, chemin humide, reflets et ciel.
- **Direct et diffus**. Direct conservé dans la trouée. Diffuse et visibilité suivent les zones.
- **Ombres**. Masque local des nuages, témoins ombrés et éclairés au même instant.
- **Reflets**. Reflets selon état du sol et environnement actualisé.
- **Volume**. Diffusion des gouttes et arc calculé autour du point antisolaire si visible.
- **Exposition**. Audit EV fixe lors du déplacement. Jeu adaptation aux zones.
- **Mesures**. Contraste prairie/pluie, angle antisolaire et film de transition.
- **Repli**. Repli direct et rideau cohérents, arc omis si les conditions manquent.
- **Acceptation**. La clairière reste éclairée et l’arc éventuel suit la géométrie de l’observateur.
- **Scénarios**. T19, T46, T53

## LGT-025 — Neige sous soleil

- **Objectif**. Garder une neige très réflectante avec microstructure lisible.
- **Entrées**. État neige fraîche ou tassée, Soleil haut et ciel dégagé, version du matériau.
- **Récepteurs**. Neige, glace, troncs, pierre et récepteurs adjacents.
- **Direct et diffus**. Direct et diffuse élevés sur les zones exposées, réponse de neige diffuse dépendante de sa matière.
- **Ombres**. Ombres de relief et de canopée lisibles, teinte issue du ciel.
- **Reflets**. Cristaux spéculaires filtrés et reflets de glace distincts.
- **Volume**. Atmosphère de référence, comparaison avec voile léger si souhaité.
- **Exposition**. Audit EV fixe et capture linéaire. Jeu contrôle des hautes lumières sans écraser les ombres.
- **Mesures**. Réflectance du témoin, clipping et stabilité spatiale des microreflets.
- **Repli**. Matériau diélectrique simplifié avec diffuse haute calibrée.
- **Acceptation**. Les hautes valeurs conservent du détail et les ombres répondent au ciel et à la géométrie.
- **Scénarios**. T14, T48, T55

## LGT-026 — Neige lunaire

- **Objectif**. Éprouver visibilité et pénombre sur neige sans excès lunaire.
- **Entrées**. Lune dégagée avec phase, hauteur et distance relevées, neige publiée.
- **Récepteurs**. Sol enneigé, troncs, traces et crête.
- **Direct et diffus**. Faible direct lunaire et ciel de nuit, récepteur à haute réflectance.
- **Ombres**. Ombres lunaires à la portée adaptée, sombres sous couvert.
- **Reflets**. Spéculaire discret selon glace et angles.
- **Volume**. Voile optionnel, visibilité dépend de la densité et de la source.
- **Exposition**. Audit EV nuit fixe. Jeu lisibilité comparée en mode réaliste et confort.
- **Mesures**. Ratio neige/reste du sol, lux lunaire et base d’ombre.
- **Repli**. Ombres raster de la source dominante et ciel de nuit.
- **Acceptation**. La neige améliore la lisibilité relative, le niveau de nuit reste cohérent avec la source.
- **Scénarios**. T16, T18, T48

## LGT-027 — Givre

- **Objectif**. Stabiliser les microreflets de cristaux lors du déplacement.
- **Entrées**. Film glacé ou givre en état froid publié, éclairage rasant avec caméra mobile.
- **Récepteurs**. Feuilles, herbes, racines et roches givrées.
- **Direct et diffus**. Direct met en valeur les cristaux, diffuse dépend du ciel.
- **Ombres**. Ombres cohérentes avec la géométrie de l’asset.
- **Reflets**. Microglints filtrés selon échelle et normales, vérifier transition aux mips.
- **Volume**. Fog facultatif contrôlé. Tester dégagement du fond pour diagnostiquer.
- **Exposition**. Audit EV fixe en macro et déplacement. Jeu TAA puis qualité cible.
- **Mesures**. Signal linéaire et fréquence des scintillements à deux distances.
- **Repli**. Filtrage spéculaire et état de givre diffus simplifié.
- **Acceptation**. Les détails restent lisibles en macro et le scintillement décroît à distance.
- **Scénarios**. T48, T55, T60

## LGT-028 — Aurore

- **Objectif**. Lire une émission lointaine située derrière les obstacles.
- **Entrées**. Événement et géométrie d’altitude du producteur, ciel nocturne, nuages partiels.
- **Récepteurs**. Ciel, eau, relief et silhouettes du sol.
- **Direct et diffus**. Émission de ciel et éventuelle contribution diffuse très faible, fond lunaire séparé.
- **Ombres**. Nuages et relief masquent la source dans les directions cohérentes.
- **Reflets**. Reflet seulement si l’environnement le capte et l’actualise.
- **Volume**. Couche d’émission d’altitude distincte des volumes locaux.
- **Exposition**. Audit nuit fixe avec et sans nuages. Jeu limite de contraste et de transition.
- **Mesures**. Luminance relative ciel/sol, masque d’occultation, présence en reflet.
- **Repli**. Affichage du phénomène en ciel et reflet documenté comme disponible ou absent.
- **Acceptation**. L’aurore peut être occultée, sa présence au sol ou en reflet correspond au chemin qualifié.
- **Scénarios**. T32, T51

## LGT-029 — Éclipse

- **Objectif**. Contrôler la luminance du monde selon l’occultation de la source.
- **Entrées**. Soleil et Lune alignés selon éphémérides ou fixture, fraction d’occultation, positions de site.
- **Récepteurs**. Disque, gris, relief, ombres de feuilles et eau.
- **Direct et diffus**. Décrue progressive du direct selon disque masqué et modèle de flux. Diffuse dépend de l’optique du ciel.
- **Ombres**. Masque et pénombre s’adaptent selon la capacité retenue.
- **Reflets**. Reflets et ciel suivent la variation, mesure avec cache à jour.
- **Volume**. Milieu conservé ou modèle explicitement modifié selon éclipse.
- **Exposition**. Audit EV fixe avant/pendant/après. Jeu adaptation bornée en plus de l’occultation.
- **Mesures**. Courbe de fraction occultée, direct, luminance de patch et EV affiché.
- **Repli**. Appliquer une atténuation calibrée au direct et au ciel sans effet de lentille obligatoire.
- **Acceptation**. Le niveau baisse à exposition verrouillée et se rétablit après l’occultation.
- **Scénarios**. T07, T52, T54

## LGT-030 — Source cristalline

- **Objectif**. Lire fond réfracté, profondeur et caustiques contrôlées.
- **Entrées**. Eau claire, fond étalon, faible profondeur connue et lumière visible au-dessus.
- **Récepteurs**. Lit de roche, galets, plantes immergées et surface.
- **Direct et diffus**. Direct réfracté et diffus échantillonnés selon profondeur et coefficients.
- **Ombres**. Tester obstacle entre source et eau, y compris caustiques en zone protégée.
- **Reflets**. Fresnel et environnement selon angle, trajet et méthode.
- **Volume**. Absorption/diffusion dépendantes du trajet, mesure au fond et en surface.
- **Exposition**. Audit EV fixe. Jeu transition s’il existe un passage sous l’eau.
- **Mesures**. Déviation apparente, coefficient et trajet en mètres, contraste des caustiques.
- **Repli**. Réfraction approximée qualifiée et caustiques optionnelles bornées.
- **Acceptation**. Le fond reste lisible là où le trajet le permet, les caustiques évoluent avec l’eau et le direct.
- **Scénarios**. T36, T37, T38, T39, T40

## LGT-031 — Rivière et rapides

- **Objectif**. Faire varier reflets et écume selon courant et position d’observation.
- **Entrées**. Surface River ou équivalent, débit et normales animées, zone de rapides identifiée.
- **Récepteurs**. Rivière, écume, berges et roches.
- **Direct et diffus**. Direct donne les glints sur facettes compatibles et éclaire l’écume, diffuse selon ciel.
- **Ombres**. Ombres des berges et du couvert suivent la même lumière.
- **Reflets**. Traînée solaire ou lunaire varie avec la vue, utiliser repli hors champ.
- **Volume**. Brume d’impact si milieu actif, documenter particules et densité.
- **Exposition**. Audit EV fixe et travelling latéral. Jeu adaptation sous canopée.
- **Mesures**. Centre de glint, variation des normales, coût eau et tenue haute lumière.
- **Repli**. Surface raster à normales mobiles, ciel/sonde et écume simplifiée.
- **Acceptation**. Le glint glisse avec la vue et le courant, l’écume reçoit la lumière sans éclairer par défaut.
- **Scénarios**. T33, T35, T36, T42

## LGT-032 — Bassin miroir

- **Objectif**. Comparer hiérarchie spéculaire et parallaxe pour une eau calme.
- **Entrées**. Bassin peu agité, arbre proche du bord de champ, deux sondes ou influences connues si utiles.
- **Récepteurs**. Surface plane, cimes, rive et sphère chrome.
- **Direct et diffus**. Direct/ambiance fixes pour isoler les méthodes de réflexion.
- **Ombres**. Tester terre et arbre occultants, séparer reflet de la diffusion.
- **Reflets**. Planar, probe, SSR ou ciel selon version et matériau. Contrôler le passage hors écran.
- **Volume**. Fog stable à deux distances si nécessaire pour vérifier le reflet.
- **Exposition**. Audit EV fixe et orbite. Jeu comparaison réglages High/Ultra.
- **Mesures**. Disparition résiduelle, parallaxe, âge des probes et coût.
- **Repli**. Sonde localisée ou ciel cohérent, configuration de qualité tracée.
- **Acceptation**. L’orientation du reflet suit la vue, les zones hors champ se replient de manière visible et stable.
- **Scénarios**. T32, T33, T34, T57, T58

## LGT-033 — Sous l’eau

- **Objectif**. Assurer la transition d’interface et la lecture du milieu immergé.
- **Entrées**. Caméra traverse surface, fond et turbidité connus, limite de volume fournie.
- **Récepteurs**. Lit, surface vue d’en dessous, particules, récepteurs transparents.
- **Direct et diffus**. Direct atténué selon trajet et caustiques qualifiées, diffuse du milieu.
- **Ombres**. Tester ombres et occultation sous l’eau selon la passe compatible.
- **Reflets**. Réfraction et Fresnel internes, TIR ou repli documenté.
- **Volume**. Un seul modèle cohérent de milieu par segment, test zone de transition.
- **Exposition**. Audit EV fixe depuis les deux milieux. Jeu adaptation au passage.
- **Mesures**. Longueur optique, contraste, temps de transition et compte de volumes.
- **Repli**. Milieu local simplifié et vue sous l’eau compatible ou statut partiel.
- **Acceptation**. L’interface reste stable et le signal varie avec trajet et lumière sans double fog.
- **Scénarios**. T37, T38, T40, T41

## LGT-034 — Sous-bois et cavité

- **Objectif**. Vérifier fuites, contraste, GI et perception lors d’une traversée.
- **Entrées**. Source et ciel fixes, ouverture et obstacle métriques, densité de canopée relevée.
- **Récepteurs**. Canopée, grotte, sphères grises, racines et sol.
- **Direct et diffus**. Direct géométriquement bloqué, diffuse et rebond selon couverture.
- **Ombres**. Contrôler contact et horizon local, isoler les anciens bakes.
- **Reflets**. Ciel/sondes suivant l’influence de la zone. Vérifier fuite de sonde de clairière.
- **Volume**. Fog selon état et longueur de trajet, capture sans volume en témoin.
- **Exposition**. Audit EV fixe clairière/cavité. Jeu auto sur trajet dans les deux sens.
- **Mesures**. Ratio de patchs gris, cellules, temps d’adaptation et coût à densité constante.
- **Repli**. Ciel calibré et données locales d’occlusion vérifiées.
- **Acceptation**. La cavité et les contacts restent crédibles, les transitions sont continues en mouvement.
- **Scénarios**. T27, T28, T29, T30, T31, T54, T59

## LGT-035 — Studio blanc neutre

- **Objectif**. Vérifier l’identité de matériau avant l’éclairage naturel.
- **Entrées**. Sujet isolé, fond blanc, plateau blanc mat, lampe diffuse, remplissage, balance et cadrage contrôlés.
- **Récepteurs**. Sujet et chartes, gris et chrome dans la prise de calibration.
- **Direct et diffus**. Mesurer les sources et la diffuse, pas de météo de jeu.
- **Ombres**. Contact doux calculé par la scène.
- **Reflets**. Sphère chrome révèle les sources réelles et le fond de studio.
- **Volume**. Volume inactif pour calibration neutre.
- **Exposition**. Audit fixe et gestion couleur documentée. Usage studio, jeu sans objet.
- **Mesures**. Échelle, valeurs des cartes et du gris, clipping, hiérarchie de l’export.
- **Repli**. Fond et lampe neutres simples, preuves des deux moteurs quand disponibles.
- **Acceptation**. Le sujet garde sa pigmentation, l’export est limité aux objets runtime.
- **Scénarios**. T01, T02, T03, T05, T06, T22, T63, T64

## LGT-036 — Studio rasante/contre-jour

- **Objectif**. Qualifier reliefs, épaisseur et silhouette sous orientation diagnostique.
- **Entrées**. Même sujet et plateau, rotation ou deuxième prise calibrée de la source, clay et wireframe selon le besoin.
- **Récepteurs**. Écorce, roche, nervures, feuilles et géométrie d’ancrage.
- **Direct et diffus**. Direct rasant ou opposé à la vue, diffuse maintenue et mesurée.
- **Ombres**. Tester silhouette, alpha, vrai contact et occultation de transmission.
- **Reflets**. Observer détail spéculaire et filtres de normales sur surface rasante.
- **Volume**. Volume inactif pour isoler le matériau.
- **Exposition**. Audit EV fixe entre les prises. Usage studio, jeu sans objet.
- **Mesures**. Réponse de la normale, effet de l’épaisseur, contour, contraste et mesure multi-vue.
- **Repli**. Lumière native fixe par prise et vues de diagnostic complémentaires.
- **Acceptation**. Les variations sont liées à la direction et à l’épaisseur, les microreliefs et la silhouette restent lisibles.
- **Scénarios**. T04, T05, T21, T23, T24, T63, T64
