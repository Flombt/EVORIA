# Pipeline graphique de The First Valley

Le [standard Model First](art/ASSET_PRODUCTION_STANDARD.md#model-first) définit la source des assets naturels et leur vérification dans Blender. Ce document s’applique aux travaux de rendu de la scène Unity et aux validations en environnement demandées.

## Référence de départ

Le projet utilise Unity `6000.6.2f1`, HDRP `17.6.0` et C#. Input System `1.19.0` et Test Framework `1.8.0` sont des dépendances directes. Le lock résout également Shader Graph et Visual Effect Graph `17.6.0` via HDRP, ainsi que Burst `2.0.0` et Collections `6.6.0` via les dépendances de rendu. Pour un essai après mise à jour, relire les versions du projet et les notes correspondantes. [Version Unity](../ProjectSettings/ProjectVersion.txt), [manifest](../Packages/manifest.json), [lock](../Packages/packages-lock.json)

La référence vérifiée pendant la Fondation est `L_PrototypeValley`, en rastérisation, avec ciel physique, soleil directionnel, brume volumétrique, exposition fixe, tonemapping ACES et TAA natif. Windows utilise DirectX 12. La validation du Player sur Metal est suivie séparément. La vallée forestière, le ruisseau et la faune entrent dans les jalons de la [feuille de route](ROADMAP.md). [Architecture de la Fondation](ARCHITECTURE.md), [preuves de validation](VALIDATION.md#rendu)

## Fabriquer la référence de la vallée

1. Mesurer l’échelle et bloquer le relief, les pentes du parcours, les zones ouvertes et boisées et les niveaux d’eau. Choisir les vues avant d’ajouter du détail. [Plan technique](ARCHITECTURE_TECHNIQUE.md)
2. Monter une portion lisible à hauteur d’yeux avec une lisière, un contact sol–rocher et des matériaux HDRP contrôlés. Calibrer le soleil, le ciel, l’exposition et les ombres. Utiliser un matériau neutre pour juger la lumière et une surface de référence pour comparer les réglages PBR.
3. Ajouter végétation, eau et effets au rythme du jalon. Pour chaque ajout, repérer la zone et la distance où sa contribution est visible. Vérifier l’intégration par une capture proche, la vue de lisière et le belvédère.
4. Pour chaque effet optionnel, vérifier l’asset HDRP actif, les paramètres Graphics et Quality, les Frame Settings de la caméra, puis les Volumes ou composants de la scène. Vérifier le résultat dans le Player de la cible. [Qualité dans Unity](https://docs.unity.com/en-us/engine/6000.6/manual/unity-editor/editor-settings-reference/comp-manager-group/class-quality-settings), [manuel HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)

## Profils graphiques cibles

| Profil | Usage | Décisions à qualifier dans le Player |
|---|---|---|
| High | Parcours jouable avec une charge plus contenue | Réduire d’abord les distances ou la résolution des passes les plus coûteuses. Vérifier le contact au sol, les transitions de LOD et l’eau depuis les points d’intérêt. |
| Ultra | Référence visuelle jouable | Calibrer la rastérisation, les ombres, le rebond, les reflets, l’eau et la végétation sur le trajet. Comparer à résolution native avant une éventuelle reconstruction. |
| Cinematic | Captures et présentations | Accorder un budget plus élevé aux ombres, réflexions et effets de lentille. Évaluer séparément les options avancées sur le matériel compatible. |

Les libellés High et Ultra de Quality Settings existent dans la Fondation et utilisent l’asset HDRP du projet par défaut. Les profils de production se qualifient sur la future scène. Le README fixe une cible indicative de 60 images/s à 1080p. Le cahier des charges ajoute une cible Ultra de 60 images/s à 2560 × 1440 sur la RTX 5070 Ti Laptop 12 Go, le Core Ultra 7 255HX et 32 Go de RAM. Chaque résultat doit identifier la résolution observée, le matériel et le build. [Protocole de profilage](../.agents/skills/evoria-performance-engineering/references/profiling-run.md)

| Option | Scène ou condition d’essai | Référence ou repli à contrôler |
|---|---|---|
| APV ou SSGI | Sous-bois et bordure éclairée, avec et sans géométrie dans le champ | Indirect issu du ciel et des techniques déjà validées, valeurs cohérentes à la lisière |
| SSR, sondes et decals | Reflets en vue rasante, objet hors champ, contact terre/roche | Couverture des sondes et lecture des surfaces si la passe est absente |
| Ombres de contact, AO et brume | Traversée de la canopée, rayons et relief lointain | Distances, stabilité temporelle et lisibilité quand le budget est réduit |
| Eau HDRP et VFX | Bassin, tronçons de ruisseau, cascade et proximité du pied | Surface et animation de repli, rives cohérentes et effet contenu sur chaque API cible |
| DXR et Path Tracing | Comparaison de capture sur support confirmé | Parcours et profils de jeu utilisables en rastérisation avec DXR désactivé |
| Résolution dynamique ou upscaler | Mouvement vers le sous-bois, feuilles fines, eau et silhouettes | Mesure à résolution native avec TAA sur le même trajet |

Pour les cibles d’Evoria, évaluer DXR dans le Player Windows avec DirectX 12 et garder un chemin en rastérisation pour Metal. Relever les restrictions de l’eau sur le package et tester les transitions sur l’API cible. [Démarrer avec le ray tracing HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Ray-Tracing-Getting-Started.html), [Eau HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/water.html)

### Premier réglage Ultra de la vallée

Le générateur de L_FirstValley applique ce réglage à la création de la scène. Pour une vallée déjà générée, ouvrir L_FirstValley puis choisir **EVORIA → First Valley → Apply Ultra rendering**. L’outil affecte à la vallée un profil HDRP dédié, en reprenant son ciel et ses réglages d’exposition.

| Effet | Réglage initial | Contrôle dans le Player |
| --- | --- | --- |
| Bassin | Sonde planaire de 512 px près du plan d’eau, capture des objets opaques et atténuation à 75 m. Matériau HDRP Lit transparent avec réflexion spéculaire et réfraction plane. | Regarder le bassin depuis une rive ensoleillée et une rive ombragée. Faire sortir un arbre du champ et vérifier que son reflet reste lisible dans la zone couverte par la sonde. |
| Ombres | Soleil doux, quatre cascades d’ombres de 2 048 px jusqu’à 135 m, ombres de contact au premier plan et micro-ombres sur les matériaux. | Observer les racines, galets et troncs proches en courbe de sentier, puis suivre une ombre pendant un déplacement. |
| Soleil | Flare SRP discret, posé sur le soleil avec occlusion et atténuation au bord de l’écran. Bloom léger sur les hautes lumières. | Vérifier l’alignement avec le disque du panorama et faire passer le soleil derrière la canopée. Ajuster la rotation du ciel ou du soleil en fonction de la capture Unity. |

Pour mesurer le coût du bassin, comparer le même trajet avec la sonde planaire active puis désactivée. Avec le ciel HDRI, l’eau garde une réflexion de l’environnement sur le second passage. Ce réglage emploie la rastérisation sur les deux plateformes. [Sondes planaires HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Planar-Reflection-Probe.html)

### Cycle jour-nuit et météo

La création de L_FirstValley installe le cycle. Pour une scène déjà ouverte, utiliser **EVORIA → First Valley → Add or refresh day-night and weather** et enregistrer la scène. Les durées et les phases se règlent sur l’objet **First Valley environment cycle** dans l’Inspecteur.

- **Jour et nuit** — 24 minutes réelles pour une journée complète, avec un départ à 16 h. Pendant Play, le soleil, la lune, l’exposition et le ciel physique HDRP suivent l’heure. Le soleil pilote aussi l’intensité du flare déjà présent.
- **Météo** — une boucle de 8 minutes fait passer le ciel clair au couvert, puis à la pluie et à l’éclaircie. La couche de nuages légère, la brume et le vent utilisent la même phase météo. Le vent fait dériver la pluie et module la canopée sonore.
- **Sous la pluie** — la boucle sonore vient du [pack audio](https://github.com/Flombt/EVORIA/pull/4), des rides apparaissent sur le ruisseau et le bassin et les rochers proches gagnent progressivement en brillance. Leur séchage se poursuit pendant l’éclaircie.
- **Référence fixe** — désactiver le composant **First Valley Environment Cycle** pour retrouver le HDRI et l’éclairage de fin d’après-midi. Cette configuration permet de répéter les comparaisons du profil Ultra sur un même cadrage.

Pour un contrôle court, lancer à 6 h, 12 h, 18 h et minuit avec une météo claire, puis à la phase météo 0,55 pour l’averse. Refaire ensuite le parcours complet avec les cycles actifs et comparer le coût du ciel, des particules et du reflet du bassin. [Ciel HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)

### Eau de la vallée

Une scène neuve reçoit l’eau à sa création. Pour une scène déjà générée, ouvrir `L_FirstValley` puis choisir **EVORIA → First Valley → Apply procedural water**, enregistrer et passer en Play. Le menu crée ou actualise les matériaux et les maillages Unity dans le dossier `FirstValley/Unity`.

- Les normales sont calculées sur l’emprise réelle de chaque plan d’eau, avec plusieurs longueurs d’onde et des variations en mètres. Le bassin est plus calme et le ruisseau porte les rides vers l’aval. Les rubans d’écume statiques répétés sur le ruisseau sont masqués.
- Les deux matériaux emploient un indice de réfraction de 1,333. Le bassin reprend sa sonde planaire Ultra. Le ruisseau conserve les reflets de l’environnement et des réglages adaptés à sa faible profondeur.
- Les pieds déclenchent un premier sillage et une éclaboussure sonore à l’entrée, puis de nouvelles rides pendant la marche. Les anneaux s’étendent, dérivent avec le courant et s’amortissent. La hauteur est interpolée sur le maillage du bassin ou du ruisseau à la position du joueur. La brume et la couleur sous l’eau se fondent progressivement à partir de la profondeur des yeux.
- Les normales sont rafraîchies jusqu’à 30 Hz près de la caméra et 10 Hz au loin, avec des mipmaps pour les vues rasantes. En cas d’indisponibilité du shader de normales, le matériau HDRP Lit conserve la transparence et les reflets. Le choix du maillage local garde les cotes du ruisseau en pente et permet d’échantillonner exactement son contour. [Validation de l’eau](VALIDATION.md#eau-procédurale-et-interactive-de-the-first-valley)

### Herbe interactive de la vallée

Le menu **EVORIA → First Valley → Create or open HDRP scene** installe l’herbe à la création ou à la prochaine ouverture par le menu. Enregistre la scène après la mise à jour. Les touffes de prairie reprennent les emplacements du FBX avec quatre variantes. En Play, une couverture instanciée par tuiles de 16 m s’étend sur les 256 × 256 m du relief explorable et rejoint progressivement la parcelle dense du départ.

- Chaque brin présente un profil effilé avec une nervure, une courbure et une teinte propres. Le matériau Lit double face combine des verts mats, quelques tiges sèches et une transmission colorée en contre-jour.
- La hauteur varie par touffe et par brin. Les prairies sont plus hautes et plus fournies. La couverture s’éclaircit sur les crêtes et les pentes en fonction de l’altitude et de la normale du terrain. Le tracé du sentier et les surfaces d’eau restent dégagés.
- Le vent suit le cycle météo. En marchant, la capsule au niveau du sol couche les brins autour des pieds dans un rayon de 72 cm. La base reste en place et les pointes se redressent progressivement en environ une seconde après le passage. En l’air, le contact courant s’interrompt.
- La déformation de sommets alimente la couleur, la profondeur, les ombres des touffes du FBX et les vecteurs de mouvement. La couverture instanciée reçoit les ombres de la scène. Les brins secondaires s’effacent entre 23 et 34 m, puis la couverture de proximité se fond dans le sol entre 78 et 104 m. [Instanciation Unity](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/graphics/rendermeshinstanced)

## Vues et parcours de référence

| Vue | Pose à relever | Critères |
|---|---|---|
| Proche | Depuis le chemin, à hauteur d’yeux, vers une rive ou le sol forestier | Racines et galets en contact, échelle des textures, mousse, eau peu profonde et ombres de contact |
| Lisière | Depuis l’ouverture, vers les groupes d’arbres et une zone éclairée | Distribution, transmission des feuilles, stabilité d’exposition, variations de densité et transitions de LOD |
| Panorama | Depuis le belvédère, vers bassin et crêtes | Lisibilité des plans, silhouettes, reflets lointains et profondeur atmosphérique |
| Mouvement | Boucle clairière–ruisseau–belvédère, avec un panoramique à la rive | Stabilité du TAA, reflets hors champ, culling, variation d’exposition et coût des zones denses |

Pour rejouer une vue, relever scène et révision, position XYZ en mètres, rotation de caméra, FOV et ratio, scénario de lumière, exposition, résolution, profil et API. Identifier départ, sens et vitesse du trajet. Répéter légèrement avant et après la transition d’intérêt. Prendre les images dans Unity et associer aux artefacts temporels un extrait de déplacement ou des instants repérables.

## Preuves et décisions

Pour comparer A et B, conserver le scénario et les paramètres communs. Consigner le paramètre changé, la zone affectée, les vues, la compatibilité et le coût. Une décision d’acceptation vérifie la continuité du parcours, la stabilité en mouvement et la réponse du repli. Pour une anomalie, noter la gravité, la reproduction, la cause établie ou l’hypothèse et le retest.

Garder les décisions de la vallée dans le [plan technique](ARCHITECTURE_TECHNIQUE.md), les droits dans le [registre des assets](ASSET_REGISTER.md) et les résultats avec leur statut dans [VALIDATION.md](VALIDATION.md). Les procédures spécialisées et leurs conditions d’usage sont dans [l’index des compétences](SKILLS_INDEX.md).
