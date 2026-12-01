# Matrice de validation T01 à T64

Pour chaque vérification applicable, noter l’ID, profil, état initial, mesure, unité, tolérance, frames ou valeurs observées et statut `NotTested`, `Pass`, `Fail` ou `Blocked` dans le fichier Blender. Les tolérances d’assemblage dépendent de la classe et du cas mesuré. Les essais Unity signalés dans la matrice relèvent d’une demande distincte. Les preuves antérieures conservent leur périmètre, par exemple T39 pour le plateau de la V1. [Validation dans la vue 3D](viewport.md) · [Notes dans la source](../../assets/report-template.md) · [Audit V2](../../../../../docs/validation/WATERWAYS_PHYSICS_FIRST.md)

## Physique et réseau

<a id="t01"></a>

### T01 — Unités et repère du module dans Blender

- **Avant.** Étalon asymétrique et repère du module, unités métriques, transformation locale connue.
- **Action.** Vérifier sur les trois axes l’étalon de 1 m et la direction aval des ports. Comparer à la convention de profil de pose.
- **Attendu et preuve.** Échelle, axes et sens cohérents. Conserver les valeurs et la matrice. Une conversion Unity se valide séparément.

<a id="t02"></a>

### T02 — Profil Q = A v : vérifier unités et cohérence d'un cas simple

- **Avant.** Coupe rectangulaire 0,60 × 0,20 m à Q=0,12 m³/s.
- **Action.** Calculer A, vitesse moyenne et produit aux unités SI, puis répéter à 0,18 m².
- **Attendu et preuve.** A=0,12 m² et v=1 m/s au premier cas, puis ≈0,667 m/s à débit constant. Table des deux tests.

<a id="t03"></a>

### T03 — Débit stable de source : pas de création de volume injustifiée

- **Avant.** Une source stabilisée, Qin et sortie mesurables, stock initial connu.
- **Action.** Intégrer débits à trois instants avec et sans apport.
- **Attendu et preuve.** Résidu de volume sous le seuil retenu, pas d’eau créée hors émergence. Courbe et coupe.

<a id="t04"></a>

### T04 — Ruisseau en pente douce et continuité du courant

- **Avant.** WAT-014, pente douce et deux sections voisines.
- **Action.** Suivre les traceurs dans la timeline et mesurer la surface et le fond à plusieurs coupes en vue 3D.
- **Attendu et preuve.** Direction vers l’aval et continuité de surface compatible avec le profil. Indiquer frames, sections et sens du courant.

<a id="t05"></a>

### T05 — Écoulement à largeur variable : continuité du débit à section variable

- **Avant.** Une transition étroite/large, Q fixé aux frontières.
- **Action.** Intégrer la vitesse sur deux sections avant et après.
- **Attendu et preuve.** Q conservé hors pertes ou échanges documentés, variation de vitesse selon section. Tableau des coupes.

<a id="t06"></a>

### T06 — Confluence en Y : somme des débits entrants

- **Avant.** Jonction Y en régime stable, deux entrées à 0,04 et 0,08 m³/s.
- **Action.** Suivre couleurs, comparer Q par port et relever évolution du stock.
- **Attendu et preuve.** Qout=0,12 m³/s hors stockage/pertes. Mélange et surface communs. Journal de débit et positions des traceurs.

<a id="t07"></a>

### T07 — Bifurcation : conservation du total et répartition documentée

- **Avant.** Une entrée et deux sorties à sections distinctes.
- **Action.** Faire varier la résistance ou cote d’une sortie, mesurer les parts.
- **Attendu et preuve.** Somme des sorties et variation de stock expliquent l’entrée. Table des débits par part.

<a id="t08"></a>

### T08 — Bassin alimenté : évolution niveau-volume conforme au bilan

- **Avant.** Bassin calibré V(η), exemple aire 20 m², débit net 0,04 m³/s.
- **Action.** Simuler ou évaluer 10 s et comparer cote et volume aux courbes.
- **Attendu et preuve.** ΔV=0,40 m³ et Δcote=0,020 m dans le cas illustratif. Sauver les traces.

<a id="t09"></a>

### T09 — Trop-plein : déclenchement uniquement au seuil pertinent

- **Avant.** Seuil à cote définie, aval libre, état initial sous seuil.
- **Action.** Monter par incréments et relever niveau, charge et sortie.
- **Attendu et preuve.** Qout nul jusqu’au seuil libre, puis croissant selon courbe. Profil et frames de début de déversement.

<a id="t10"></a>

### T10 — Pluie avec retard : apports comptés une seule fois

- **Avant.** Bassin et pluie d’entrée uniques, paramètres de pertes et temps de réponse.
- **Action.** Activer la pluie, intégrer les apports et suivre début de réponse aval.
- **Attendu et preuve.** Rides immédiates séparées du débit retardé, volume attribué une seule fois. Hydrogramme et journal.

<a id="t11"></a>

### T11 — Étiage : débit et surface diminuent progressivement

- **Avant.** Chenal hôte avec étiage et banc témoin.
- **Action.** Baisser l’apport par étapes et mesurer Q, V, section et niveaux.
- **Attendu et preuve.** Émergence et bande humide progressives, données cohérentes. Sections et frames repères.

<a id="t12"></a>

### T12 — Terrain sec : pas de profondeur négative ni de fuite numérique

- **Avant.** Lit sec puis mouillage et retrait, limites fermées ou sorties mesurées.
- **Action.** Inspecter chaque pas pour profondeurs minimales, seuils et flux.
- **Attendu et preuve.** Profondeurs non négatives et résidu borné. Aucun flux hors frontière déclarée. Journal.

<a id="t13"></a>

### T13 — Stabilité : pas de NaN lors de variation forte de débit

- **Avant.** Entrée transitoire forte dans domaine calibré.
- **Action.** Refaire avec demi-pas, collecter CFL, valeurs finies et résidu.
- **Attendu et preuve.** Aucune valeur non finie, convergence et résidu sous seuil. Traces comparables.

<a id="t14"></a>

### T14 — Vitesse de simulation indépendante de la cadence de lecture

- **Avant.** Même état et seed rejoués à des cadences documentées, à pas physique comparable.
- **Action.** Comparer aux mêmes temps physiques les trajectoires, niveaux et impacts. Vérifier la vitesse de lecture affichée.
- **Attendu et preuve.** Variables dans les tolérances, interpolation stable. Distinguer une lecture lente d’un changement du modèle.

<a id="t15"></a>

### T15 — Temps astronomique accéléré : physique locale inchangée sauf profil voulu

- **Avant.** Horloge d’astronomie normale et accélérée, même état local.
- **Action.** Comparer vitesse des traceurs et des gouttes à même instant physique.
- **Attendu et preuve.** Même dynamique locale, excepté forçage explicitement voulu. Journal des deux horloges.

<a id="t16"></a>

### T16 — Reproduction d'une configuration : mêmes IDs, paramètres, réseau et résultats dans les tolérances

- **Avant.** Catalogue, terrain, versions, gabarits et seed figés.
- **Action.** Relancer sélection et mesures sur le même scénario.
- **Attendu et preuve.** IDs et paramètres reproductibles, mesures dans les tolérances enregistrées. Comparer les profils et les valeurs.

## Modules et placement

<a id="t17"></a>

### T17 — Alignement de deux ports droits

- **Avant.** Deux ports droits de même classe, transforms connus.
- **Action.** Aligner et mesurer écart de centre, normales, cotes, fond, largeur et flux.
- **Attendu et preuve.** Acceptation par les tolérances du profil. Tableau des ports et vue de coupe.

<a id="t18"></a>

### T18 — Jonction d'un virage avec une portion droite

- **Avant.** Un droit puis virage, sections et tangentes renseignées.
- **Action.** Projeter les tangentes et suivre les traceurs de part et d’autre.
- **Attendu et preuve.** Alignement, continuité de champ et largeur dans les seuils. Repères, positions et frames.

<a id="t19"></a>

### T19 — Transition de largeur : absence de trou, chevauchement et saut non voulu

- **Avant.** Deux largeurs et transition approuvée entre elles.
- **Action.** Comparer les bords aux deux extrémités, consulter le profil de flux.
- **Attendu et preuve.** Aucun trou, chevauchement ni saut hors tolérance. Trace et inspection de raccord.

<a id="t20"></a>

### T20 — Transition de pente : raccord de fond et surface

- **Avant.** Pentes différentes et profil de transition.
- **Action.** Relever dérivées et cotes du lit et de la surface au raccord.
- **Attendu et preuve.** Continuité documentée du fond et de la cote. Les ruptures voulues sont explicitement qualifiées.

<a id="t21"></a>

### T21 — Cascade : raccord amont et bassin aval à deux niveaux

- **Avant.** Chute et bassin de réception avec cotes d’approche et aval distinctes.
- **Action.** Contrôler les ports et observer la timeline de l’approche à l’impact puis à la sortie.
- **Attendu et preuve.** Géométrie, débit et niveau de bassin compatibles. Légender cotes et synchronisation.

<a id="t22"></a>

### T22 — Incompatibilité de classes : refus avec diagnostic

- **Avant.** Deux classes de ports incompatibles et pas d’adaptateur.
- **Action.** Tenter leur pose dans l’outil de contrôle.
- **Attendu et preuve.** Refus et détail de classe. Aucun changement de scène ni faux raccord. Rapport d’erreur.

<a id="t23"></a>

### T23 — Rotation admissible : axes, courant, matériaux et ports conservés

- **Avant.** Module à rotation autorisée et supports identifiés.
- **Action.** Tourner selon le gabarit et mesurer axes, tangentes, UV et courant dans le monde.
- **Attendu et preuve.** Paramètres locaux valides et vecteurs monde corrects. Vérifier aspects asymétriques.

<a id="t24"></a>

### T24 — Paramètres et transformations hors gabarit

- **Avant.** Cache fixe ou module paramétrique et demande hors gabarit.
- **Action.** Tenter une modification largeur, pente ou hauteur et distinguer modification immédiate, recalcul ou nouveau cache.
- **Attendu et preuve.** Refus, recalcul ou rebake documenté. Vérifier forme, cotes, sections, débit, paramètres et échelle du matériau.

<a id="t25"></a>

### T25 — Lit partiellement enterré : absence de rocher ou eau flottante

- **Avant.** Fond et berge avec points d’appui et emprise mesurée.
- **Action.** Chercher les interstices, doubles surfaces et pénétrations utiles à part et d’autre.
- **Attendu et preuve.** Aucun flottement ni trou hors tolérance. Coupe, inventaire et vues de dessus et latérale.

<a id="t26"></a>

### T26 — Obstacle solide : pas d'intersection du courant avec son volume visible

- **Avant.** Bloc, tronc ou racine proche du courant, volume solide témoin.
- **Action.** Tracer trajectoires et repérer collisions ou recouvrements d’eau visibles.
- **Attendu et preuve.** Courant dévié et intersections problématiques absentes. Voir traceurs et volumes.

<a id="t27"></a>

### T27 — Racines et berge érodée : contacts naturels et collisions correctes

- **Avant.** Berge GEO et racines approuvées, deux cotes et points d’ancrage.
- **Action.** Inspecter collisions, apparence du contact et variation après retrait.
- **Attendu et preuve.** Appuis stables, emprise et mouillage cohérents. Liste de collisions et frames repères.

<a id="t28"></a>

### T28 — Réseau complet source-rivière-bassin-exutoire : topologie et débit cohérents

- **Avant.** Chaîne source–rivière–bassin–exutoire complète de laboratoire.
- **Action.** Parcourir, relever topologie et flux par nœud, conserver l’état initial.
- **Attendu et preuve.** Sortie explicite et bilan conforme, ancrages et vision continus. Journal par nœud.

<a id="t29"></a>

### T29 — Catalogue fermé : rejet des assets inconnus/non approuvés

- **Avant.** Registre de test contenant une variante inconnue et une Planned.
- **Action.** Tenter les deux poses par le sélecteur futur.
- **Attendu et preuve.** Refus expliqué, aucun asset non approuvé dans la pose de jeu. Traces d’IDs et statut.

<a id="t30"></a>

### T30 — Catalogue incomplet : rapport de manques plutôt qu'invention de ressources

- **Avant.** Entrée valide avec une classe ou largeur pour laquelle aucun module n’est approuvé.
- **Action.** Lancer la sélection à cet emplacement.
- **Attendu et preuve.** Rapport de manque avec emplacement, gabarit et raison. Aucune ressource candidate inventée.

<a id="t31"></a>

### T31 — Regénération : préserver les placements manuels verrouillés

- **Avant.** Deux modules posés à la main dont un verrouillé.
- **Action.** Régénérer autour de l’élément puis exécuter l’annulation.
- **Attendu et preuve.** Transform, ID et dépendances du verrouillé conservés. Comparer empreintes et undo.

<a id="t32"></a>

### T32 — Cohérence de raccord à plusieurs distances et changements de LOD

- **Avant.** Paire de tracés raccordés avec au moins deux LOD.
- **Action.** Faire l’aller-retour aux distances de transition, jour et nuit.
- **Attendu et preuve.** Pas de couture ni changement de sens/phase hors seuil. Écarts de bord et observation dans la vue 3D.

## Animation, optique et environnement

<a id="t33"></a>

### T33 — Lecture du .blend après déplacement

- **Avant.** Source Blender et seules dépendances indispensables, dont cache si utilisé.
- **Action.** Ouvrir une copie déplacée. Lire des instants connus et s’assurer que les anciennes dépendances absolues ne répondent pas à la place du lot.
- **Attendu et preuve.** La source s’ouvre et le mouvement se rejoue. Relever les chemins relatifs et la plage de timeline.

<a id="t34"></a>

### T34 — Mouvement réel de la surface et du courant

- **Avant.** Scène et point de vue fixes, eau isolée en Solid ou Wireframe, traceurs si pertinents.
- **Action.** Lire à vitesse réelle. Vérifier plusieurs positions de traceurs et la déformation attendue de la géométrie, indépendamment des détails de shader.
- **Attendu et preuve.** Déplacement et déformation mesurables selon l’observable. Noter frames, sections et vitesses.

<a id="t35"></a>

### T35 — Lac calme, propagation et atténuation locale

- **Avant.** Bassin calme, vent faible et zone d’apport éventuelle.
- **Action.** Suivre des crêtes et un traceur dans la vue 3D. Comparer zone abritée et exposée ainsi que la décroissance d’un impact.
- **Attendu et preuve.** Mouvement local cohérent avec le vent et les cotes, amplitude et vitesse documentées. La masse d’eau reste au régime du profil.

<a id="t36"></a>

### T36 — Chute, bords, fragmentation, impact et écume

- **Avant.** Approche, lame épaissie, bassin et sortie. Chronologie d’essai, matériau neutralisable.
- **Action.** Examiner dessus, profil et ras depuis la vue 3D. Mesurer contours, épaisseur, séparation et délais d’impact aux instants repères. Lire avec et sans détails de matériau.
- **Attendu et preuve.** Déformation et continuité observables, sans bord de plaque. Fragmentation, impact, récupération et écume suivent le gabarit. Reporter frames et écarts.

<a id="t37"></a>

### T37 — Mousse : formation, advection et dissipation sans croissance infinie

- **Avant.** Domaine de mousse à émission bornée et champ documenté.
- **Action.** Suivre un amas puis couper l’émission et tracer la densité.
- **Attendu et preuve.** Formation, advection et décroissance observées. Densité et instants de passage.

<a id="t38"></a>

### T38 — Boucle de timeline ou transitoire

- **Avant.** Séquence identifiée comme régime continu, boucle ou transitoire. Vue fixe.
- **Action.** Lire la timeline aux deux extrémités. Pour la boucle, vérifier la jonction de phase, de forme et de vitesse.
- **Attendu et preuve.** Continuité de lecture adaptée au régime et horloges documentées.

<a id="t39"></a>

### T39 — Ouverture et inspection dans la vue 3D

- **Avant.** Source Blender éditable, collections du fluide et des supports utiles.
- **Action.** Ouvrir le fichier, lire la timeline et vérifier l’apparence en Solid puis en Material Preview. Inclure dessus, profil et autre angle utile.
- **Attendu et preuve.** Le fluide et ses réglages sont accessibles depuis la vue 3D et les frames repères sont notées. La preuve porte sur la source.

<a id="t40"></a>

### T40 — Reflet dynamique selon source et observateur

- **Avant.** Module identique, lumière simple ou environnement neutre, prévisualisation appropriée.
- **Action.** Changer la direction ou l’environnement lumineux puis le point de vue. Relever la variation du reflet à réglages comparables.
- **Attendu et preuve.** Le reflet suit source et vue selon la géométrie. Noter réglage, angle et limites de prévisualisation.

<a id="t41"></a>

### T41 — Suppression du reflet d’une source éteinte

- **Avant.** Même module et même point de vue. Deux contributions d’éclairage en prévisualisation.
- **Action.** Désactiver la source principale et vérifier que la brillance associée disparaît. Contrôler l’émission dans les nœuds.
- **Attendu et preuve.** Reflet lié à la source, émission nulle pour l’eau ordinaire. Preuve indiquée par frame et état lumineux.

<a id="t42"></a>

### T42 — Ombres de canopée et nuages : effet cohérent sur l'eau et le fond

- **Avant.** Canopée et nuage testés séparément avec même eau.
- **Action.** Comparer lumière incidente et contraste dans zone d’ombre et zone exposée.
- **Attendu et preuve.** Modulation cohérente au sein des capacités de version, sinon repli déclaré. Comparaison des états, angles et frames.

<a id="t43"></a>

### T43 — Caustiques : changement selon éclairage et surface, atténuation en profondeur

- **Avant.** Fond à plusieurs profondeurs, sources mobile et coupée, eau claire/trouble.
- **Action.** Mesurer contraste et mouvement des motifs sur galet, sable et plante.
- **Attendu et preuve.** Atténuation et mouvement plausibles dans le domaine. Aucune émission caustique permanente.

<a id="t44"></a>

### T44 — Eau claire et trouble : propriétés optiques distinctes sur même géométrie

- **Avant.** Une géométrie et cible de contraste, deux profils de transparence.
- **Action.** Comparer profondeur de visibilité et vitesse/turbidité de transition.
- **Attendu et preuve.** Réponse optique distincte à mêmes cotes et lumière. Relevés par profondeur.

<a id="t45"></a>

### T45 — Continuité des reflets hors champ

- **Avant.** Vérification réservée à une intégration Unity. Objet reflété entrant ou sortant du champ, repli configuré.
- **Action.** Déplacer le point de vue latéralement et observer le changement de contribution.
- **Attendu et preuve.** Transition vérifiée au seuil du scénario. Consigner technique, transitions et coût.

<a id="t46"></a>

### T46 — Vue sous-marine et ligne d'eau : transition stable et visibilité adaptée

- **Avant.** Point de vue traversant le niveau dans les deux sens, puis longeant la ligne.
- **Action.** Noter état, distances et seuils, inspecter sous eau claire et trouble.
- **Attendu et preuve.** Transition stable et visibilité adaptée. Hystérésis et volume documentés.

<a id="t47"></a>

### T47 — Pluie et vent : rides et ondulations pilotées par données partagées

- **Avant.** Météo connue avec deux vents/deux pluies et zones exposée et abritée.
- **Action.** Faire varier les entrées, mesurer impacts, directions et amplitudes.
- **Attendu et preuve.** Mouvement réagit aux bonnes données dans les délais retenus. Fournisseur, frames et valeurs.

<a id="t48"></a>

### T48 — Nénuphars et plantes immergées : surface, ancrage et déformation cohérents

- **Avant.** Nénuphar attaché et un taxon réellement immergé dans deux bancs adaptés.
- **Action.** Changer niveau et courant. Suivre attaches, feuilles et déformation.
- **Attendu et preuve.** Rhizomes fixes, feuilles en surface dans domaine et plantes immergées alignées selon espèces. Noter angles et frames.

## États avancés, runtime et qualité

<a id="t49"></a>

### T49 — Lentilles d'eau : dérive et accumulation en zones calmes

- **Avant.** Poche calme et lentilles libres avec source de courant/vent partagée.
- **Action.** Mesurer densité et dérive du peuplement avant et après changement de courant.
- **Attendu et preuve.** Accumulation faible énergie et dispersion plausible. Dérive mesurée et distribution.

<a id="t50"></a>

### T50 — Berges humides : persistance et séchage après baisse de niveau

- **Avant.** Berge avec montée, retrait et un matériau humide calibré.
- **Action.** Répéter avec une autre vitesse de retrait. Suivre masque, cote et reflet.
- **Attendu et preuve.** Mouillage résiduel et séchage progressifs sur le même matériau. Chronologie et vues.

<a id="t51"></a>

### T51 — Gel/dégel : transition de phase et rendu des bords cohérents

- **Avant.** Lac, rive abritée et cycle thermique défini.
- **Action.** Pister frontière glace/liquide et transition, profondeur et état optique.
- **Attendu et preuve.** Progression et dégel cohérents avec le profil. Déclaration de l’équivalent eau si utilisé.

<a id="t52"></a>

### T52 — Marée basse/haute : même support géométrique et niveau variable

- **Avant.** Terrain côtier et profil harmonique, cotes basse/haute choisies.
- **Action.** Inspecter le même support aux deux cotes et plusieurs instants intermédiaires.
- **Attendu et preuve.** Cotes et emprises compatibles, même support géométrique. Profils et frames observées.

<a id="t53"></a>

### T53 — Chenal tidal : inversion progressive du courant et ports bidirectionnels

- **Avant.** Chenal connecté et deux ports bidirectionnels.
- **Action.** Traverser la renverse en relevant gradients, flux signés et traceurs.
- **Attendu et preuve.** Passage par débit faible compatible avec conditions et connexions. Journal des signes.

<a id="t54"></a>

### T54 — Surcote : ajout météo distinct de la marée astronomique

- **Avant.** Deux scénarios ont une marée identique et seul l’un reçoit la surcote.
- **Action.** Comparer séries de niveau, retirer forcage puis refaire.
- **Attendu et preuve.** Différence égale à la composante météo dans le modèle choisi. Courbes et zone inondée.

<a id="t55"></a>

### T55 — Import et conversion des géométries de jeu

- **Avant.** Vérification réservée à une intégration Unity avec FBX si la méthode retenue en a besoin.
- **Action.** Importer, mesurer axes, pivots, UV et tangentes, vérifier slots et reconstruire matériau.
- **Attendu et preuve.** Mesures cohérentes et contenu de jeu correct. L’inventaire résume les objets importés.

<a id="t56"></a>

### T56 — Dépendances de simulation et lecture de cache

- **Avant.** Cache lié au .blend si nécessaire. Pour un échange Unity demandé, format et cible identifiés.
- **Action.** Déplacer le dossier et rejouer le cache, contrôler la plage et la dépendance requise. Mesurer une lecture Alembic ou VAT lors d’une intégration distincte si ce format est retenu.
- **Attendu et preuve.** La source rejoue depuis la copie et les chemins sont relatifs. Si aucun cache n’est requis, consigner le mode de lecture natif.

<a id="t57"></a>

### T57 — Composant Unity placé et dépendances résolues

- **Avant.** Vérification réservée à une demande d’intégration et aux composants qu’elle produit.
- **Action.** Ouvrir une scène vierge et placer le composant par ses ancrages.
- **Attendu et preuve.** Échelle, comportement et dépendances vérifiés. Consigner les contrôles d’import et de pose.

<a id="t58"></a>

### T58 — Requêtes de surface : résultat valide ou état absent explicite

- **Avant.** Vérification réservée à une mission avec un fournisseur de requêtes. Préparer corps d’eau, zone sèche, limite, volume superposé et cas de fournisseur absent.
- **Action.** Tester requêtes avec horodatage et données d’état, dont région invalide.
- **Attendu et preuve.** Retours valides ou raison explicite, profondeur/courant indépendants de la position de caméra. Journal.

<a id="t59"></a>

### T59 — Stabilité et coût selon niveau de détail

- **Avant.** Deux profils de prévisualisation ou profils du Player quand un test Unity est demandé, à même état physique.
- **Action.** Basculer entre modes, relever la latence et la lisibilité des transitions.
- **Attendu et preuve.** Niveau, direction et contacts conservés. Indiquer le coût mesuré, le mode et les angles repères.

<a id="t60"></a>

### T60 — Benchmark de réseau en jeu

- **Avant.** Vérification réservée à une mission Unity qui mesure un Player reproductible. Échantillon de 3, 10 et 30 modules et valeur de référence.
- **Action.** Mesurer CPU, GPU, VRAM, appels et passes dans plusieurs vues.
- **Attendu et preuve.** Mesures sur matériel identifié, comparées au budget du scénario.

<a id="t61"></a>

### T61 — Coût de prévisualisation et lisibilité de la cascade

- **Avant.** Une cascade, vues rapprochée et éloignée et débit renseigné. Si la mission comprend Unity, ajouter des instances selon le cas.
- **Action.** Observer la fluidité de la timeline et réduire séparément FX et détail. En Player si demandé, mesurer les transitions et le coût de chaque couche.
- **Attendu et preuve.** Géométrie, impact et raccords lisibles avec budget mesuré et matériel identifié.

<a id="t62"></a>

### T62 — Budget de la scène forestière en jeu

- **Avant.** Vérification réservée à une mission Unity. Eau, végétation, météo et lumière activables indépendamment.
- **Action.** Comparer les temps de trame avec et sans eau et isoler les couches pertinentes.
- **Attendu et preuve.** Part du budget attribuable à l’eau, configuration et dispositif de mesure identifiés.

<a id="t63"></a>

### T63 — Catalogue : 152 dossiers, 152 README, 152 PROMPT, IDs et liens vérifiés

- **Avant.** Annexe A, index, script et dossiers individuels.
- **Action.** Comparer 152 IDs et catégories, 304 fichiers attendus, métadonnées, héritage du standard V2 et liens locaux.
- **Attendu et preuve.** Un exemplaire de chaque paire, fichiers lisibles, classes, liens et scénarios vérifiés. Sortie de validation.

<a id="t64"></a>

### T64 — Audit de la source, des dépendances et des preuves

- **Avant.** Source Blender, données et statut du lot. Pour la création du skill, inventaire documentaire.
- **Action.** Vérifier le .blend éditable, l’animation, les chemins de caches, l’origine des supports, les frames et les statuts.
- **Attendu et preuve.** Un fait vérifié pour chaque réussite déclarée. Les vérifications de jeu sont suivies si l’intégration est demandée.
