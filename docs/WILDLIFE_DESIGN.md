# Intelligence et animation de la faune d’Evoria

La conception prend pour premier sujet un **chevreuil européen adulte à la lisière d’une prairie**. Le joueur peut le surprendre au milieu d’une activité, lire sa réaction dans son corps et, s’il reste à distance, le voir reprendre sa routine. La [feuille de route](ROADMAP.md) prévoit une première espèce animée pour *Living World*.

## Prototype jouable

`WildlifeLaboratory` contient un adulte et trois refuges à tester. La faim, la soif et la fatigue varient assez vite pour observer les transitions en quelques dizaines de secondes. L’animal alterne repas, eau et repos et satisfait ses besoins sur place. Il détecte les pas du joueur à proximité, même hors de son champ de vision. En cas de fuite, il garde en mémoire le lieu où il a été surpris. Après s’être calmé, il peut privilégier une autre activité pendant que ce souvenir s’atténue sur 24 secondes de simulation.

Pour atteindre une ressource, le chevreuil teste le trajet direct puis les détours par les refuges de la scène. En cas de danger, il cherche un couvert accessible ou une direction de retrait. La pose C# anime un modèle géométrique d’essai avec appuis procéduraux. La nourriture, la berge et le couchage sont définis dans la scène.

Les sections suivantes décrivent la cible de conception, dont la mémoire à long terme, la navigation étendue, le rig avec déformation de peau et la reproduction. [Lancer le prototype](SETUP.md#observer-le-chevreuil) · [Vérifications](VALIDATION.md#prototype-de-faune)

## Une vie dans la vallée

Chaque individu a un état propre avec faim, soif, fatigue, vigilance et énergie. Son âge, son tempérament, son rythme d’activité et ses lieux familiers influencent ses choix. Une même prairie peut attirer deux chevreuils pour ses pousses et en faire fuir un troisième qui vient d’y être surpris. Les besoins continuent d’évoluer hors de la vue du joueur.

| But | Ce qui motive le choix | Ce que le joueur peut observer |
|---|---|---|
| Se nourrir | Faim, végétaux adaptés à l’espèce, accès et exposition du site | Cherche une pousse, la saisit, mâche, relève la tête entre deux prises |
| Boire | Soif, berge accessible et pente compatible avec une posture stable | Ralentit, se place, abaisse le cou, boit par séquences puis relève la tête |
| Se reposer | Fatigue, calme du lieu et couverture | Choisit un couchage, plie les pattes, se couche, rumine ou dort et se relève si le risque augmente |
| S’entretenir | Pelage mouillé, irritation ou opportunité pendant une pause | Se secoue, se gratte ou se toilette à couvert |
| Se protéger | Bruit, silhouette, approche rapide, danger mémorisé ou couverture perdue | Oriente la tête et les oreilles, se fige, s’éloigne ou fuit puis reste à couvert |
| Explorer | Ressource épuisée, trajet bloqué ou lieu familier indisponible | Inspecte un passage et découvre une autre zone de nourriture, d’eau ou de repos |
| Interagir | Rencontre avec un congénère, lien mère–jeune ou comportement territorial selon l’espèce et la saison | Garde une distance, suit, prévient, évite un rival ou rejoint son petit |
| Se reproduire | Saison, maturité, état des adultes et partenaire disponible | Cherche un partenaire, interagit, puis la femelle cherche un lieu de mise bas lorsque son cycle l’exige |

Chaque lieu utilisable possède une position d’approche et un emplacement d’action. Une berge peut être visible et rester inaccessible à cause d’un rebord. Un buisson sert de refuge si l’animal peut l’atteindre et y réduire son exposition. Les sources de nourriture peuvent se vider et se renouveler. Un emplacement pris ou devenu dangereux provoque un nouveau choix, avec libération de la place à l’interruption.

Les profils d’espèce réutilisent les besoins, la perception et la mémoire. Chacun propose ses propres gestes, terrains franchissables et réponses au risque. Pour un renard, le prototype suivant pourrait introduire la recherche de proie et l’approche lente. Pour un oiseau de sous-bois, les mêmes besoins mèneraient au picorage, au perchage, à l’envol et au retour au nid. Leurs animations seraient construites sur leurs morphologies respectives.

## Perception, mémoire et décision

- **Vue.** Tester le champ de perception, la distance et les obstacles entre l’animal et le signal. La posture compte. Une silhouette en mouvement est plus facile à repérer lors d’un balayage de la tête que pendant une prise de nourriture.
- **Ouïe.** Utiliser des événements localisés, comme un pas, une branche cassée ou un appel, chacun avec une intensité et une durée. Une alerte sonore donne une direction approximative. Les premiers scénarios peuvent émettre ces signaux depuis la scène d’essai.
- **Odorat, dans une extension.** Utiliser le vent et des sources d’odeur localisées pour accroître le soupçon dans un secteur. L’animal cherche ensuite d’autres indices pour préciser ce qui se trouve dans ce secteur.
- **Mémoire locale.** Garder les dernières ressources rencontrées, l’endroit et l’heure du dernier danger, ainsi que la confiance accordée au souvenir. La confiance baisse avec le temps. Si le joueur disparaît derrière un obstacle, l’animal réagit à la dernière observation et aux signaux reçus depuis.

Pour les activités ordinaires, calculer une priorité à partir de l’urgence du besoin, de la qualité de la cible, du risque et du coût du trajet. Écarter les actions dont les conditions échouent, comme boire sur une berge inaccessible. Garder une activité engagée tant qu’une autre offre peu de bénéfice, afin d’éviter les allers-retours entre deux cibles. Le danger immédiat interrompt les activités ordinaires. Un signal faible peut seulement provoquer une pause ou un mouvement d’oreille.

Une action suit le même déroulement de base, du choix de la cible jusqu’à l’approche, l’alignement, le geste et sa sortie. La faim et la soif baissent au moment de la prise ou de la gorgée. En cas d’interruption par la peur ou par un trajet devenu impraticable, l’animal libère la cible et réévalue les options disponibles. Le prototype doit pouvoir afficher le besoin dominant, le signal déclencheur, l’action et la raison d’un abandon.

## La peur dans le corps

| Situation d’essai | Réaction et mouvement |
|---|---|
| Petit bruit isolé | Une oreille pivote vers le bruit, la mastication marque une pause, le corps continue de respirer. Le chevreuil reprend sa prise si le signal retombe. |
| Signal incertain ou répété | L’encolure se relève, le regard cherche la source, les oreilles balaient et la foulée s’interrompt sur un appui crédible. |
| Approche visible persistante | Le corps se tend, le poids se déplace vers les appuis de départ. L’animal peut prendre quelques pas de retrait vers un couvert. |
| Approche rapide ou danger proche | Le bassin et les épaules préparent le pivot, une poussée des pattes lance la fuite. L’animal prend un trajet franchissable qui l’éloigne du danger et réduit son exposition. |
| Refuge atteint et signal perdu | L’allure diminue, l’animal reste vigilant, observe et laisse sa respiration se calmer. Il reprend une activité quand la vigilance a suffisamment baissé. |

Un danger soudain peut mener directement à la fuite. Une perte de contact visuel entraîne une décroissance progressive du risque perçu. Si le premier refuge est bloqué, choisir une autre issue accessible. Si toutes les issues immédiates sont bloquées, freiner, garder une posture d’alerte et réévaluer sans franchir l’obstacle. Le tempérament et le couvert font varier la réponse. L’étude de terrain documente l’effet du contexte sur la distance de fuite. Les distances et les durées d’Evoria seront calibrées dans la vallée. [Étude sur les distances de fuite du chevreuil](https://nsojournals.onlinelibrary.wiley.com/doi/10.2981/wlb.2004.007)

## Articulation du chevreuil

Le rig couvre chaque région qui participe à la pose, à l’équilibre, aux contacts ou à l’expression. Les bois suivent le crâne avec une attache rigide. Les détails souples utilisent des déformations adaptées à leur taille et à leur visibilité.

| Région | Contrôle à prévoir | Pose ou geste de validation |
|---|---|---|
| Racine, bassin et colonne | Translation de la racine, flexion et torsion distribuées dans le dos, bascule du bassin | Poussée au départ, virage serré, coucher et lever |
| Thorax et omoplates | Respiration du thorax et glissement des omoplates en phase avec les antérieurs | Respiration après la fuite, marche en descente |
| Quatre membres et sabots | Chaînes distinctes, amplitudes anatomiques, flexion des articulations distales et orientation des sabots | Appuis sur sol plat, pente et caillou. Descente contrôlée du corps lors du coucher |
| Encolure, tête et nuque | Rotation distribuée et amplitudes contrôlées en fonction de la posture | Regarder de côté à l’arrêt, saisir une pousse, atteindre l’eau |
| Oreilles, yeux et paupières | Oreilles indépendantes, regard borné, clignements et fermeture au repos | Une oreille écoute pendant que la tête regarde ailleurs |
| Mâchoire, lèvres, naseaux et langue | Mâchoire articulée, mouvements de bouche et déformations locales du museau | Prise de feuille, mastication, inspiration et gorgée en plan rapproché |
| Queue courte, peau et pelage | Queue animable avec amplitude propre à l’espèce. Déformations de peau aux articulations et mouvements secondaires du pelage si lisibles | Transition repos–alerte sans torsion visible au cou, à l’aine ou aux épaules |

Prévoir les cycles de repos debout et couché, marche, trot et galop, puis les clips de départ, freinage, pivot, écoute, retrait, prise alimentaire, boisson, coucher et lever. Les gestes de tête et de face se superposent à la posture en respectant ses limites. Caler les transitions sur les phases d’appui et réserver la correction de pied aux pattes effectivement posées. Le bassin absorbe une partie du dénivelé et la correction s’efface progressivement quand une patte se lève. Vérifier le résultat de profil et à hauteur de joueur, y compris lorsque la peur interrompt une gorgée ou un coucher.

## Reproduction et cycle de vie

Le profil d’espèce donne la saison de reproduction, les conditions de maturité, le déroulement de la gestation et les étapes de croissance. Chez le chevreuil, la recherche d’un partenaire s’inscrit dans la période du rut. Un contact peut être interrompu par le danger ou la perte du partenaire. La mise bas résulte d’une gestation et d’un site adapté. Le faon commence par rester caché et reçoit des visites de la mère. En grandissant, il devient progressivement mobile puis indépendant. Les adultes vieillissent et l’état de la population évolue avec les naissances, les départs et la capacité de l’habitat à fournir nourriture et abris. [Déplacements pendant le rut](https://pubmed.ncbi.nlm.nih.gov/18555619/) · [Suivi des interactions mère–faon](https://link.springer.com/article/10.1186/s40462-024-00514-5)

Pour une vallée explorable d’environ 256 × 256 m, le domaine d’un individu peut s’étendre hors du parcours. Les entrées et départs passent par des zones de couvert et les animaux conservent leur état pendant leur absence. Ce choix permet de tester des visites et des retours sans transformer le parcours en territoire fermé. [Échelle de la vallée](../README.md#carte-de-référence) · [Étude GPS sur la variation du domaine vital](https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2656.12105)

## Intégration Unity

Le prototype cible Unity `6000.6.2f1`, HDRP `17.6.0` et C# sous `Evoria`, à un mètre par unité. Prévoir une scène d’essai dédiée `WildlifeLaboratory` avec lisière, pente, obstacle, zone de nourriture, accès à l’eau et deux couverts. L’admission d’un modèle et de ses clips dépend de l’échelle, de la qualité du skinning, du rig et des droits d’utilisation. [Registre des assets](ASSET_REGISTER.md)

| Responsabilité | Données et résultat |
|---|---|
| Profil et état | Un `ScriptableObject` contient les réglages communs à l’espèce. Chaque individu possède son état, sa mémoire et sa graine de variation. |
| Perception et décision | Le C# reçoit les signaux du monde, choisit une action et transmet la cible, l’allure et les intentions de regard. |
| Trajet et déplacement | Commencer par des passages reliés dans la scène d’essai. Le contrôleur C# pilote le déplacement et la rotation de la racine. Les clips locomoteurs sur place suivent la vitesse réellement parcourue. Si le choix de trajets entre obstacles l’exige, évaluer AI Navigation `2.0.17`, publiée pour Unity 6.6. [AI Navigation](https://docs.unity.com/en-us/engine/6000.6/manual/packages-list/packages-all/pack-safe/com-unity-ai-navigation) |
| Pose | Importer en rig `Generic` avec une racine explicite. L’`Animator` mélange les allures dans un `Blend Tree` et compose les réactions. Évaluer Animation Rigging si les mesures montrent que les contacts ou le regard nécessitent des contraintes. Les deux packages optionnels sont absents du manifest et du lock actuels. [Import du rig](https://docs.unity.com/en-us/engine/6000.6/manual/assets-and-media/asset-types/models/importing/fbximporter-rig) · [Blend Trees](https://docs.unity.com/en-us/engine/6000.6/manual/animation-section/animation-mecanim/animation-animator-controller/animation-state-machines/animation-blend-trees) · [Animation Rigging](https://docs.unity.com/en-us/engine/6000.6/manual/packages-list/packages-all/pack-core/com-unity-animation-rigging) |

À proximité, garder les appuis, le regard et les détails du corps visibles. À distance, espacer les évaluations de perception et simplifier la pose selon la taille à l’écran. Hors champ, faire progresser besoins et actions à une cadence réduite, puis restaurer l’état, le lieu et l’allure de façon cohérente au retour. Les ressources et le danger suivent le même temps de simulation à toutes les distances.

## Ordre de réalisation et critères d’essai

| Étape | Résultat observable | Vérification prévue |
|---|---|---|
| 1. Corps et allures | Un adulte marche, trotte, s’arrête, pivote et se couche sur le terrain d’essai | Filmer de profil et depuis la caméra à 1,65 m. Contrôler les sabots pendant la phase d’appui, les contacts avec le relief et les transitions de pose à vitesse normale et au ralenti. |
| 2. Alerte, fuite et retour au calme | Un petit bruit provoque une écoute. Une approche directe interrompt l’activité et la fuite rejoint un couvert atteignable. | Rejouer séparément bruit faible, approche rapide, obstacle visuel et refuge bloqué, depuis des positions fixes. Afficher le signal, le seuil franchi, la cible choisie et le moment de reprise d’activité. |
| 3. Routine autonome | L’adulte alterne nourriture, eau, repos et exploration pendant une observation sans intervention du joueur. | Épuiser une ressource, bloquer la berge, puis interrompre une gorgée. Vérifier le choix d’une cible accessible, la quantité consommée et la libération de la place. |
| 4. Individus et cycle de vie | Plusieurs individus réagissent à leur rythme. Le calendrier permet une rencontre, une gestation, une naissance puis les soins au faon. | Accélérer l’horloge en scène d’essai. Rejouer la même séquence avec la même graine, tester les refus hors saison et vérifier la continuité hors champ. |

Consigner les résultats de chaque prototype dans [VALIDATION.md](VALIDATION.md) avec la version exacte de l’éditeur, le scénario rejoué et les captures Unity. Pour évaluer la densité, comparer un et plusieurs animaux dans un Player identifié en mesurant le coût CPU de la perception, de la navigation et de l’animation ainsi que le coût GPU du rendu. [Protocole graphique](GRAPHICS_PIPELINE.md)
