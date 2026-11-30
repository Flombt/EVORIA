# VegetationLaboratory

Pour une étude standard, faire les contrôles d’anatomie, de silhouette et d’ancrage sur le sujet isolé sur fond blanc. Comparer les taxons et les stades dans des images distinctes. Utiliser les montages avec sol, eau, rocher, hôte ou végétation d’accompagnement uniquement pour une demande explicite de test d’habitat ou de placement.

Montage futur indépendant de la carte. Créer un fond neutre avec mire métrique, chemins de caméra enregistrés à 0,20 m, 1 m, 5 m et à la limite de chaque LOD, vue macro et profil. Utiliser une version de caméra d’inspection sans effets variables pour les plans comparatifs et le rig d’exploration réel pour la revue du parcours. Préparer en cases un sol forestier, sol mince incliné, roche humide, tronc vivant et bois mort, croisement lisière/ravin, berge avec zones de niveau et segment de courant, puis bassin calme. Fournir soleil rasant, midi, couvert, contre-jour, nuit lunaire, calme/rafale, pluie et quand pertinent neige/gel, en tant que presets identifiés.

Rejouer chaque essai en conservant prefab, variante, seed, position des caméras et preset. Depuis l’état de départ, appliquer la manipulation à vitesse connue, enregistrer une image fixe et un court extrait pour les transitions. Dans le [rapport](../assets/validation-report.template.md) consigner détails du setup, mesure, résultat et différence observée. Les cas ci-dessous sont des protocoles.

## Organes et stades

| ID | Précondition et action | Résultat attendu, défaut et mesure |
|---|---|---|
| FL-01 | Fougère avec crosse et adulte, même origine. Balayer profil à 0,20 puis 1 m | Courbure et divisions émergent du rachis. Relever longueur de fronde et distance entre bases, chercher des pennes décollées |
| FL-02 | Fronde fertile attestée et témoin stérile. Tourner la caméra sous le rachis en lumière neutre | Sores sur la bonne face et au bon endroit. Mesurer écart entre rangées et vérifier l’indusie en macro |
| FL-03 | Scolopendre et fougère pennée, réglages d’échelle et de lumière communs. Comparer silhouettes en contre-jour | Lame continue à bord ondulé et sous-face striée. Relever contour et longueur, repérer la division erronée |
| FL-04 | Prêle fertile et/ou stérile du taxon. Examiner gaine, nœud, strobile et section sur vue de profil | Organes aux nœuds adaptés et apex cohérent. Noter écart des nœuds, nombre de rameaux si applicable et erreur de stade |
| FL-05 | Patch d’anémones sur sol feuillu et dates de printemps. Comparer couvert ouvert et fermé au même cadrage | Tapis saisonnier, sol visible, aucun semis uniforme. Mesurer taux couvert et part fleurie |
| FL-06 | Angiosperme avec configurations végétative, bouton, fleur et fruit. Avancer les états à temps forcé | Séquence et jonctions propres. Taux de coexistence borné par le profil, capturer rabattement du calice ou capsule s’ouvrant |
| FL-07 | Graminée en contre-jour et profil TAA actif. Faire un panoramique calme et après rafale | Limbe et panicule stables. Comparer captures successives, noter pixels clignotants et coût alpha |
| FL-08 | Laîche de berge, vues humides et sèches. Passer le long du gradient et examiner un épi | Épis raccordés et substrat cohérent, base stable. Mesurer diamètre d’épi et déplacement du pivot |
| FL-09 | Arbuste à plusieurs axes puis variantes dense et asymétrique. Faire le tour et déclencher vent | Collet crédible, branches solidaires. Mesurer empreinte et ouverture de la silhouette |
| FL-10 | Lierre rampant ou fixé sur arbre et partie adulte fertile. Parcourir tronc et sommet en vue de côté | Crampons côté support, feuilles juvéniles lobées puis adultes entières. Noter distance aux sockets et vues d’attache |
| FL-11 | Liane fixée sur deux surfaces et une portion libre. Faire bouger le support | Ancrages suivent l’hôte et pénètrent peu. Mesurer intersections et séparation maximale pendant le mouvement |
| FL-12 | Tapis de rampantes et sol avec chemin. Traverser en vue joueur puis survoler | Colonies discontinues, stolons qui rejoignent les bases. Mesurer sol apparent et intrusion sur chemin |
| FL-13 | Fleur de clairière avec dossier métrique. Macro front/profil et contre-jour | Étamines, calice et corolle selon taxon. Mesurer rapport fleur/pédoncule et quantifier silhouette des pétales |

## Eau, roche et microhabitats

| ID | Précondition et action | Résultat attendu, défaut et mesure |
|---|---|---|
| FL-14 | Touradon avec sol vaseux et berge humide, inspection basse 20 cm et épaisseur de sédiment connue | Souche volumique et ancrée, feuilles attachées. Mesurer hauteur du dôme et interstices au sol |
| FL-15 | Roseaux dans triple réglage calme, rafale et retour, même caméra | Tiges solidaires du fond, déphasage et ombres plausibles. Mesurer angle maxi et temps de retour |
| FL-16 | Nénuphar dans bassin calme et près d’une limite d’eau. Inspecter air/eau | Limbe suit interface, pétiole relié au fond. Mesurer delta vertical, roulis et erreur d’ancrage |
| FL-17 | Plante submergée ancrée et champ orientable. Enregistrer arrêt, faible flux, forte vitesse de test | Alignement aval continu et pivot stable. Mesurer décalage du pied et amplitude segmentaire |
| FL-18 | Lentilles en cellules voisines et murets dans l’eau. Jouer advection avec débit et traversée de cellules | Patches cohérents sans duplication. Compter lames et taux couvert aux temps fixés |
| FL-19 | Bassin avec trois niveaux d’eau sur même parcelle. Forcer variation continue | Morphotypes cohérents au nouveau niveau ou transition d’état. Vérifier temps d’immersion des organes et erreur de suivi |
| FL-20 | Plante de fissure sur pente et plusieurs épaisseurs de sol. Parcourir sommet et profil rasant | Attaches dans le contact et pousse orientée, pas de flotte. Mesurer distance base/roche et écart à la verticale |
| FL-21 | Mousse près d’un rocher et sur souche. Déplacer caméra de 0,20 m au LOD de tapis | Densité et silhouette continues, pas de couture. Comparer taux de couvert et taille des pousses |
| FL-22 | Hépatique thalloïde de provenance déterminée. Macro du bord, dessus et dessous sur support humide | Thalle, attaches/organes conformes. Mesurer largeur de lame et distinguer pores d’un simple motif de feuilles |
| FL-23 | Lichen sur substrat attesté et surface témoin. Basculer support et lumière | Relief et contacts adaptés, pas de présence sur surface exclue. Vérifier appuis et densité depuis l’œil |
| FL-24 | Deux sporophores à dessous diagnostique différent. Caméra dessous, 3/4, face et profil | Tubes, plis, lamelles, pores ou aiguillons spécifiques. Mesurer aire et échelle du microrelief, chercher les substitutions |
| FL-25 | Présence et absence d’un hôte compatible, puis bois vivant/mort. Rejouer placement à seed fixe | Densités et supports cohérents, rejets expliqués. Reporter comptes posés/rejetés par hôte |

## Réactions et continuité

| ID | Précondition et action | Résultat attendu, défaut et mesure |
|---|---|---|
| FL-26 | Feuille, thalle et sol sous même lumière. Appliquer pluie puis arrêt et séchage | Roughness et couleur changent selon les tissus. Relever temps de réponse et différence de luminance |
| FL-27 | Nuit et matin, deux jeux de température et humidité avec état propriétaire. Balayer la limite de condensation/gel | Rosée/givre localisés, disparition continue. Mesurer couverture et temps de transition selon le preset |
| FL-28 | Pousses, feuilles horizontales et branches abritées. Ajouter une charge puis lancer la fonte | Neige attachée aux supports, fonte progressive. Mesurer déplacement sous charge et surface restante, examiner dessous |
| FL-29 | Zone de contact du rig sur une bordure d’herbes. Traverser, s’arrêter et refaire à fréquence de frame différente | Flexion locale et retour amorti sans collider par brin. Mesurer portée, angle et temps de retour |
| FL-30 | Vent avec lumière rasante et mouvement caméra. Capturer shadow/depth et motion vectors au même temps | Ombres et silhouettes synchronisées. Mesurer écart en pixels, observer traînées TAA |
| FL-31 | Cohortes à phases enregistrées et quatre presets de saison. Parcourir un changement d’état | Transition répartie sans perte de pivot, pas de pic de visibilité artificiel. Mesurer changements de couvert par seconde |
| FL-32 | Tige fine, fougère, arbuste et mousse du LOD0 au lointain. Faire aller-retour en vent faible | LOD continu, silhouette conservée, aucun trou d’ancrage. Noter ratio coût/qualité et oscillations à chaque seuil |

## Série mixte et performance

| ID | Précondition et action | Résultat attendu, défaut et mesure |
|---|---|---|
| FL-33 | 25 références [prioritaires](catalog-index.md#première-série) disponibles, habitat de démonstration composé en zones. Parcelle 30 × 30 m et trajet à hauteur d’œil | Identité, diversité et coexistence crédibles par station. Relever couverture et répartition par zone, et prouver les exceptions non disponibles |
| FL-34 | Chemin, eau libre, courant faible et rapide, substrat et hôtes explicites. Jouer le même placement avec perturbation des masques | Chemin traversable, espèces incompatibles absentes des rapides, rivières et domaine de densité respectés. Compter violations et rejets |
| FL-35 | Versions de données et seed figées. Recalculer deux fois et dans un ordre de cellules différent | Identifiants et positions stables à tolérance définie. Comparer empreinte, ensembles et retouches manuelles |
| FL-36 | Registre et assets de test versionnés sur copie de travail. Réimporter puis refaire depuis l’instantané | Les GUID et dépendances se résolvent. Comparer export, prefab, `.meta`, reprise des versions et références |
| FL-37 | Build identifié, base sans flore, isolé, parcelle mixte et densité représentative. Trois passages identiques à réglages figés | CPU/GPU et VRAM dans le budget mesuré, lecture et stabilité en mouvement. Relever médiane, p95/p99, ombres, overdraw, résidences et captures |

Des scénarios de biotope différents peuvent occuper des cases dédiées dans la même parcelle de revue. Les 25 taxons forment un banc d’essai technique et esthétique par station d’accueil. Voir [contrôles d’admission](validation.md).
