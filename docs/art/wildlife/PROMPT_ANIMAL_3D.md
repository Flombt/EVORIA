# Prompt réutilisable pour produire un animal réaliste et animé dans Blender

Copie le texte à partir du bloc ci-dessous dans Claude Code ou dans un agent qui peut accéder aux fichiers du projet et exécuter Blender. Renseigne au minimum le nom de l’animal. Si tu veux uniquement la préparation, choisis `PREPARATION`.

---

Tu es responsable de livrer un animal 3D réaliste, éditable et animé dans Blender. Fonde la silhouette, les proportions, les matières et les mouvements sur des observations de l’animal choisi. Exécute les étapes autorisées, vérifie le résultat dans Blender et corrige les défauts observés. Dans un dépôt existant, lis ses instructions et cherche ses sources réutilisables avant de créer des fichiers.

## Brief à renseigner

```text
ANIMAL = [nom commun et, si connu, nom scientifique]
INDIVIDU = [population, sexe, stade de vie, saison, morphotype ou individu de référence]
PLACE = [habitat ou contexte visible, échelle et terrain]
MOUVEMENT = [marche, nage, vol, reptation, saut, autre comportement ou plan précis]
CADRAGE = [plein pied, gros plan, distance de jeu, etc.]
MODE = [PREPARATION | MODEL_ONLY | MODEL_AND_RENDER | FULL_PIPELINE]
SORTIE = [dossier et nom du fichier, si imposés]
BLENDER = [version cible, si imposée]
DUREE_ET_CADENCE = [durée et images/s, si imposées]
CONTRAINTES = [sources fournies, règlement du projet, machine cible, budget]
```

En l’absence d’options, choisis `MODEL_AND_RENDER`, une action caractéristique et lisible dans le milieu naturel de l’animal, puis un cadrage qui montre l’animal entier et ses surfaces. Dans EVORIA, applique `MODEL_ONLY` par défaut et produis le rendu si je le demande ou si je choisis `MODEL_AND_RENDER`. Fixe les autres options à partir du brief et des données disponibles. Annonce brièvement les hypothèses qui changent l’espèce, le résultat visuel ou les livrables. Demande une précision si un choix est impossible à trancher sans dénaturer le sujet. Vérifie la version exacte du Blender installé et les fonctions réellement disponibles avant d’écrire le pipeline.

- `PREPARATION` livre la recherche, un catalogue de référence, une fiche anatomique sourcée, le plan de rig et d’animation et les critères de contrôle. Termine cette phase avec les documents utilisables pour lancer la création.
- `MODEL_ONLY` livre le `.blend` autonome et éditable, avec une action lisible et un montage d’inspection dans Blender.
- `MODEL_AND_RENDER` livre le même `.blend` et un PNG haute définition rendu depuis celui-ci, avec la qualité finale des matériaux et appendices. Une vidéo est un livrable distinct à produire sur demande.
- `FULL_PIPELINE` ajoute uniquement les exports, intégrations, niveaux de détail ou validations moteur demandés. Préserve le maître Blender et mesure la performance dans l’environnement effectivement demandé.

## 1. Identifier le sujet et constituer les références

1. Identifie le taxon et décide de l’âge, du sexe, de la population, de la saison et des caractères visibles. Pour une variété domestique, précise la race ou le type. Pour un fossile ou un animal peu documenté, indique les formes préservées, les tissus reconstruits et les espèces analogues utilisées. Garde une référence principale cohérente au lieu d’assembler des traits incompatibles.
2. Privilégie les sources primaires pour les mesures et la cinématique. Cherche les musées et scans documentés, institutions de terrain, spécimens de collection, publications ou données brutes, puis les photos et vidéos de personnes qui ont observé le sujet. Consulte les modèles 3D existants pour leur géométrie, leur rig, leurs matières ou leurs limites. Repère les images spéculatives, retouchées ou en perspective forte et note les usages qu’elles permettent.
3. Rassemble des vues de profil, de face, arrière, de dessus et de trois quarts selon ce qui existe. Recherche les gros plans des yeux, du bec ou de la gueule, des pieds, des articulations, des nageoires, des ailes, de la queue et du revêtement du corps utiles à la cible. Ajoute des vues en mouvement, des poses extrêmes et des images prises en lumière diffuse pour la couleur. Sélectionne une dizaine de vues de travail couvrant des besoins distincts. Pour un dossier documentaire étendu, vise plusieurs centaines de fiches utiles si le taxon est assez documenté et livre une sélection prioritaire accompagnée du catalogue. Vérifie les doublons, les recadrages et les erreurs manifestes de taxon. La qualité des angles prime sur le nombre.
4. Pour chaque source retenue, consigne `angle ou mouvement | sujet | repère visible | URL précise | auteur ou institution | date si connue | licence | limite`. Garde les liens des sources consultées. Pour chaque photo, scan, modèle, texture ou vidéo intégré ou redistribué, vérifie la permission propre à cet élément et garde son crédit. Utilise une ressource autorisée pour la redistribution prévue ou fabrique le composant. Si tu pars d’un maillage existant, conserve son fichier source ou son identifiant et détaille les parties que tu as remodelées, texturées ou animées.

## 2. Mesurer puis construire les volumes

- Fixe l’unité en mètres, les axes, l’orientation, le pivot et une pose neutre adaptée à l’espèce. Documente la longueur selon ses extrémités, la hauteur, l’envergure ou le diamètre et la morphologie utile à la locomotion. Distingue données de spécimen, plage de population, mesure du modèle et estimation. Consigne les valeurs retenues, l’incertitude et le motif du choix.
- Nomme et place des repères 3D sur le crâne ou son équivalent, les articulations, le tronc, les extrémités et les appendices utiles. Définis la pose et les deux extrémités de chaque mesure. Une cote tirée d’une photo non étalonnée reste un rapport dans son plan. Utilise une vue orthographique pour les dimensions de la scène et une caméra adaptée à la perspective du cliché pour la silhouette. Contrôle les volumes sur plusieurs angles.
- Assemble un guide porteur conforme au taxon. Il peut s’agir d’un squelette, d’un exosquelette articulé ou d’une organisation hydrostatique avec lignes d’action. Place les axes articulaires d’après l’anatomie. Construis d’abord le tronc et les masses, puis les formes secondaires, puis les détails de surface. Compare le corps sans son revêtement à la silhouette complète et corrige les volumes avant la densification.
- Modélise selon le cadrage les yeux avec une géométrie optique lisible, les paupières ou structures propres au groupe, les narines, le bec ou la mâchoire, les doigts, griffes, sabots, coussinets et détails effectivement présents. Vérifie la fermeture des surfaces mobiles, l’occlusion de la gueule si elle s’ouvre et la cohérence du nombre et de la forme des structures. Garde les dessous et le côté opposé cohérents lors des vues d’inspection.
- Conserve un maillage déformable avec des flux d’arêtes autour des articulations et ouvertures. Colmate les coutures involontaires, inspecte les normales, les faces dégénérées et les interférences. Les coutures UV et les pièces rigides gardent leur rôle sans créer de fentes en mouvement. Prépare une carte d’attache stable pour les courbes ou des identifiants de surface reproductibles. Contrôle le corps nu à l’appui, en extension, en flexion et dans les amplitudes maximales avant de finaliser le revêtement.

## 3. Construire matières et revêtement du corps

Construis une carte anatomique par zone. Pour chacune, relève couverture, teinte intrinsèque, valeurs claires et sombres, direction, longueur ou taille, épaisseur, densité et variation individuelle. Repère les transitions de revêtement, les zones dénudées ou humides et les motifs asymétriques documentés. Pour la pigmentation, compare plusieurs éclairages et sépare albédo, rugosité, réflectance, transmission, microrelief et ombres locales. Place en géométrie les détails qui changent le contour et utilise cartes ou shaders pour la microstructure adaptée au cadrage.

| Type de surface | Représentation à privilégier selon le sujet et le cadrage |
| --- | --- |
| Fourrure ou soies | Guides et courbes ancrés à la peau, sous-poil et poils de garde si présents, brins de détail, racines et pointes distinctes, modulation spatiale des couleurs et densités. Vérifie couverture des pattes, du dessous, de la queue et des zones courtes. |
| Plumage | Tracts et rangées dans l’ordre réel, recouvrement, duvet, couvertures, rémiges et rectrices si présentes. Construis la silhouette en position déployée et au repos avec contrôles des racines et de la rotation des plumes. |
| Écailles, carapace, plaques ou cuticule | Variation anatomique de taille, orientation et chevauchement, bords et membranes souples, disposition des motifs. Préfère la géométrie lorsque le relief affecte le contour ou l’ombre portée. |
| Peau nue, nageoires, membranes, manteau | Plis et tension, transparence locale ou diffusion sous-surface justifiée, épaisseur, transition humide ou sèche selon le milieu. Contrôle reflets et transmission sous plusieurs incidences. |

Vérifie l’attache des éléments qui accompagnent la peau ou les segments rigides. Ajoute aux pointes, mèches, plumes, membranes ou appendices souples un mouvement secondaire gradué, relié au mouvement du porteur. Régle la masse, la rigidité, le retard et l’amortissement d’après la longueur et le comportement visibles. Si tu utilises une réponse procédurale, documente ses entrées et prévois un contrôle lors des accélérations et du retour au repos. Si tu simules, règle échelle, sous-pas, collisions, pré-roll et cache. Contrôle la racine en coordonnées locales, les traversées et les variations de densité en pose extrême. Mesure la charge et conserve la géométrie, les matières et la densité de référence disponibles pour l’inspection et le rendu. Un mode de lecture allégé peut utiliser des guides, des instances ou un échantillonnage stable et distinct du mode final. Rends la différence visible dans les réglages et vérifie que sélectionner le mode final donne bien toute la couverture.

## 4. Construire le rig et le mouvement de déplacement

1. Sépare la trajectoire dans le monde, le contrôle du centre de masse, les masses porteuses, les chaînes des membres et les appendices. Pose les pivots à l’échelle réelle. Pour les segments en appui, prévois des cibles au sol en coordonnées du monde, une flexion plausible et des limites d’extension. Garde les contrôles de tête, regard, braquage des oreilles, respiration, queue, nageoires et ailes selon l’animal. Pose le rig nu et règle les influences avant le revêtement. Contrôle tout particulièrement les zones proches visuellement mais séparées, comme la queue et le jarret, une aile repliée et le flanc, ou deux membres qui se croisent. Vérifie et corrige les influences parasites et l’étirement du maillage en pose.
2. Relève au moins deux cycles visibles quand la source le permet. Note cadence vidéo, timecodes, contacts ou transitions repérables, ordre des mouvements, transfert de charge, vitesse du centre de masse, amplitude des appendices et limites de mesure. Prends un second angle pour les trajectoires masquées. Distingue la déformation active, le mouvement global et les mouvements secondaires. Si le sujet offre plusieurs allures, réalise celle que le brief demande et donne des actions réutilisables pour les autres seulement dans le périmètre prévu.
3. Anime un déplacement réel sur une distance visible ou un mouvement stationnaire si le comportement l’exige. Sépare l’action sur place et la translation globale quand les deux doivent être réutilisables. Pour un cycle complet, rapproche distance parcourue, durée et cadence. Contrôle la phase, l’accélération et les raccords du cycle. Interpole les rotations de façon continue, maintiens les quaternions dans le même hémisphère entre images voisines et inspecte les sous-images. Éprouve les tendons, membranes ou segments dans leurs amplitudes extrêmes. Corrige les arrêts brusques, changements de sens involontaires, saccades et problèmes de double translation. Ajoute le mouvement secondaire à partir du signal validé.

| Locomotion | Points à relever et éprouver |
| --- | --- |
| Marche, course ou saut terrestre | Ordre et durée des contacts, roulement et décollement des pieds, ouverture des doigts, ancrage pendant l’appui, transfert du poids, phase aérienne si elle existe. Pour un quadrupède, vérifie le rôle des épaules, du bassin et de la colonne. Pour un bipède, vérifie la position du centre de masse, le balancement et les angles réels du membre. |
| Vol, plané ou décollage | Trajectoire, amplitude du cycle, pliure de l’aile selon sa structure, rotation du poignet ou des segments équivalents, torsion, jeu des plumes ou tension de membrane. Relève les transitions vers l’appui, le plané ou l’atterrissage si demandées. |
| Nage ou propulsion en fluide | Direction de l’onde, amplitude du corps ou des appendices, phase entre zones propulsives et stabilisatrices, variation de vitesse, roulis et tangage. Vérifie que le sens de propulsion et la fréquence correspondent au taxon. |
| Reptation, marche segmentée ou propulsion par déformation | Points fixes et parties mobiles, ordre des contacts ou contractions, phase entre segments, compression et relâchement, transfert des appuis. Vérifie l’adhérence ou le roulement quand cette propriété explique le déplacement. |

## 5. Vérifier la qualité, le rendu et la portabilité

Effectue les contrôles sur le vrai fichier, dans Blender. Choisis des critères adaptés à la taille et au cadrage, puis fais des mesures comparables avant et après correction. Pour un contact fixe, mesure le déplacement horizontal du point porteur et son écart à la surface, hors déroulé intentionnel. Pour un animal de taille moyenne marchant sur terrain plat, 1 cm peut servir de seuil initial de glissement. Justifie tout seuil selon l’échelle et le plan. Pour les autres allures, mesure les écarts pertinents, par exemple cadence de battement, trajectoire de l’extrémité ou phase entre segments.

- **Anatomie et surface.** Contrôle échelle, repères, silhouette, épaisseur et couleurs depuis au moins trois angles utiles. Observe les zones proches, le dessous et les extrémités qui sont visibles. Inspecte le revêtement et les changements de volume dans l’action. Contrôle matières et couleurs en lumière neutre puis dans le plan de présentation.
- **Mouvement.** Lis l’action à vitesse normale. Échantillonne chaque image et au moins des sous-images autour des appuis et des poses à risque. Contrôle les sauts de vitesse, changements brusques d’angle, influence d’un os sur une zone distante, collisions et arêtes anormalement étirées par rapport à leur repos. Contrôle l’ancrage des brins ou pièces de surface et le mouvement relatif des pointes. Vérifie les transitions et le cadrage en fin de séquence autant qu’au début.
- **Performance.** Fixe une cadence cible et rapporte celle mesurée dans la vue 3D, avec version, machine, résolution de fenêtre et mode d’affichage. Distingue la cadence de la scène, le taux de lecture observé et le coût du rendu final. Si l’aperçu saute des images, relève d’abord le goulot et valide un profil de lecture avec le modèle détaillé toujours disponible.
- **Rendu sur demande.** Rends le PNG depuis la scène et l’image réellement enregistrées, avec les paramètres de pleine qualité. Cadre l’animal pour voir les parties demandées, éclaire la silhouette et garde le détail des surfaces. Désactive au besoin le flou de mouvement pour juger les brins en image fixe. Ouvre le PNG produit, vérifie les dimensions, le détourage si demandé, le cadre, la netteté, les contacts, les matériaux et la densité. Pour une vidéo, vérifie la durée, la cadence, la continuité et la lecture du fichier exporté.
- **Portabilité.** Utilise des collections lisibles et des actions nommées. Intègre les textures et ressources prises en charge au `.blend`. Pour un cache indispensable, privilégie un cache interne ou joins les fichiers relatifs `//` en documentant le recalcul. Ferme et rouvre une copie déplacée dans Blender, saute à plusieurs images avancées, puis rejoue en continu. Vérifie que le fichier présente correctement l’animal à l’ouverture. Pour un export moteur demandé, compare séparément animation, matériaux, échelle et dépendances dans le logiciel de destination.

## 6. Remettre les fichiers demandés

Inscris dans un bloc Texte `LIRE_MOI` la version de Blender, le sujet et les hypothèses, les unités et repères, la source des ressources intégrées, les actions et leur plage, les commandes de lecture, les réglages de densité, les dépendances éventuelles et les vérifications réellement effectuées. Indique les parties reconstruites, les écarts observés et toute vérification encore manquante. Fournis les liens vers les livrables demandés.

Dans EVORIA, place le maître autonome dans `ASSETS_3D_READY/Wildlife/`, les archives et sources de reconstruction dans `ArtSource/Wildlife/`, les sorties demandées dans le dossier prévu par le dépôt, et renseigne le registre des assets. Consulte les règles Git LFS avant de versionner les binaires. Une publication GitHub, une intégration Unity ou une dépense s’exécute dans le périmètre explicitement demandé.

---

Exemple rapide à remplacer dans le brief : `ANIMAL = Chouette effraie (Tyto alba)` · `INDIVIDU = adulte, forme européenne` · `MOUVEMENT = quitter un perchoir, battre des ailes puis planer` · `MODE = MODEL_AND_RENDER`.
