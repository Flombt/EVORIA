# EVORIA — Forêt alpine 10 × 10 m

Scène de test **MODEL_ONLY** du 6 décembre 2026, assemblée dans Blender 5.2.1 LTS. La caméra d’entrée est à **1,65 m** du sol et le carré évalué couvre **100 m²**. Les couronnes gardent leur échelle adulte. Le fichier contient les géométries, matériaux et dépendances utiles. [Scène Blender](../../ENVIRONMENT_PROTOTYPES/EVORIA_FORET_ALPINE_10x10_INTEGRATION_V01.blend)

## Ressources et composition

L’inventaire a recensé les 567 fichiers Blender de la bibliothèque centrale, puis examiné les collections et organes utiles. Le choix des sources reprend les acquis M01 pour les appuis, M03 pour la litière, M05 pour la diversité, M07 pour les mousses et M08 pour l’éclairage. Les cinq collections HD sont incorporées sous forme de variantes locales. Les empreintes SHA-256 et les dates des fichiers maîtres correspondent aux relevés avant livraison. [Registre](../ASSET_REGISTER.md#bibliothèque-blender-prête) · [Parcelle de référence](../art/nature/STANDARDS.md#parcelle-graphique-de-référence)

| Essence | Implantation XY (m) | Hauteur du maître | Lecture et amélioration à poursuivre |
|---|---:|---:|---|
| *Acer pseudoplatanus* | −4,07 / 0,06 | 23,44 m | Couronne feuillue étalée à l’ouest. Plaques d’écorce encore très découpées de près. |
| *Larix decidua* | −4,46 / 4,79 | 29,00 m | Flèche haute en arrière-plan. Les fibres du collet gagneraient à rester plus fines après fusion du bois. |
| *Pinus uncinata* | −0,49 / 2,45 | 10,73 m | Port bas et couronne compacte au centre. Les faisceaux très serrés se fondent en masses dans l’ombre. |
| *Pinus cembra* | 4,25 / −0,88 | 15,29 m | Fût de bordure et couronne de pin en surplomb. Des nuances entre cohortes mûres resteraient utiles sous la canopée. |
| *Picea abies* | 4,29 / 4,18 | 30,38 m | Étagement au nord-est. Les pousses terminales plus claires se lisent sur les rameaux exposés. Le couvert dense concentre le coût d’affichage. |

- **Sol.** SOIL-002, humus forestier sombre selon le témoin GEO-106, construit avec le relief et le matériau éditables Soil V2. Altitudes mesurées de −0,694 à +0,770 m. Les 50 362 agrégats et 4 884 éléments minéraux réutilisent les prototypes granulaires de la prairie V2. Une légère dépression fraîche rejoint une épaule mieux drainée.
- **Sous-bois.** 33 fougères mâles et 14 myrtilliers dans le secteur d’étude et son raccord immédiat. La graminée utilise les 15 morphologies du maître EVORIA, issues de la canche et du brachypode, avec 96 009 brins instanciés, dont 75 586 dans la parcelle. Les six groupes floraux comptent 169 plantes. Ils associent oxalis, fraisiers, bugles, primevères, silènes et violettes des bois. Les 5 487 pousses de mousse reprennent les prototypes `Hypnum cupressiforme` de M07.
- **Matière organique.** GEO-103, GEO-104, GEO-105 et GEO-150 fournissent 2 979 feuilles, 10 372 aiguilles, 5 676 fragments et 956 éclats d’écorce ou brindilles. Le pack EVORIA apporte 12 cônes et cinq branches mortes. La variante de bois mort ajoute des fibres mates et une patine brune. Les dépôts suivent les essences, les creux et des secteurs irréguliers au pied des fûts.
- **Minéral et périphérie.** Quatorze roches reprennent GEO-037, GEO-042, GEO-147 et GEO-148. Les appuis sont inclinés et enfoncés sur le relief. Le raccord des lisières emploie les sapins, bouleaux et érables L2 du prototype EVORIA. Le choix de station est un sous-bois drainant avec quelques creux frais.

## Implantation et racines

Le collet anatomique est posé sur le terrain évalué. La bande d’évasement est définie par taxon. À l’extérieur de cette bande, un déplacement vertical progressif appliqué après le relief d’écorce ramène les racines sous terre, sur des maillages locaux dont la topologie est conservée. L’attribut de rôle identifie les sommets à vérifier au rejeu. Les couronnes gardent leurs proportions et leur ramification.

Les dix couples de fûts et charpentières testés par intersection de triangles évalués sont libres de croisement dans le périmètre de la mesure. L’orientation finale du mélèze et du pin à crochets a été ajustée après le premier contrôle. Le feuillage et les rameaux fins peuvent se recouvrir dans les couronnes. Les cinq collets ont été revus à deux azimuts.

| Essence | Sommets racinaires sondés | Plus faible profondeur mesurée | Végétation et matière organique à moins de 22 cm du bois | Secteurs vides sur 12 |
|---|---:|---:|---:|---:|
| *Acer pseudoplatanus* | 345 877 | 32,4 mm | 1 203 / 278 | 0 |
| *Larix decidua* | 118 875 | 49,6 mm | 483 / 382 | 0 |
| *Pinus uncinata* | 96 745 | 56,6 mm | 646 / 316 | 0 |
| *Pinus cembra* | 113 488 | 42,9 mm | 528 / 261 | 0 |
| *Picea abies* | 91 974 | 51,9 mm | 705 / 343 | 0 |

## Couvert, litière et contacts

La graine 487123 et les cellules métriques rendent la distribution rejouable. Le relief, l’humidité, le dégagement solaire, le tassement et des groupes de station gouvernent la densité. Les sections directionnelles du bois sont lues à trois hauteurs. Les témoins géométriques de chaque candidat sont tournés et mis à l’échelle avant le test. Les graminées, mousses et débris approchent l’écorce à des distances différentes. Le contrôle de continuité compte les origines des instances dans la bande extérieure au contour du bois. La revue de détail contrôle l’aspect des recouvrements.

## Éclairage

Le soleil est à **39°** de hauteur et **308°** d’azimut compté depuis +X dans le sens trigonométrique. L’intensité Blender vaut **4,12** et le diamètre apparent **0,72°**. Le ciel physique utilise la même orientation, avec un disque désactivé et une force de **0,375**. Cycles conserve quatre rebonds diffus et cinq de transmission, sous AgX avec exposition **+0,20 EV**. Les éclairages de présentation des sources sont écartés. La palette d’écorce et les microfibres ont été ajustées localement. Les matériaux végétaux des maîtres, dont les cohortes de l’épicéa à une proportion printanière de 0,80, pilotent la transmission.

La revue a comparé six directions du soleil et un passage isolant le direct, puis repris le cadrage d’entrée et les vues de sous-bois, de contre-jour et de couronnes. Les ombres des houppiers différencient la terre exposée et les poches fraîches. La densité du couvert reste particulièrement forte sous le pin à crochets et l’épicéa. La transmission du sycomore demeure discrète à distance sur les zones les plus épaisses du houppier.

## Vérification dans Blender et performances

Le profil embarqué rejoue **15 contrôles**. Il a sondé **766 959 sommets racinaires** sur le relief évalué, sans dépassement de la limite ni support indéterminé. Les 641 positions communes de chacun des quatre bords donnent un écart inférieur à 0,1 mm. Les vues de lumière ont été contrôlées dans Cycles sur la RTX 5070 Ti Laptop. Les vues répétées de la version livrée en 960 × 640 à 18 échantillons débruités ont pris 12 à 18,4 s. Le pic de mémoire de travail du processus relevé lors de cette reprise était de 12,9 Gio. La VRAM totale mesurée après les vues de reprise était d’environ 4,3 Gio. À l’ouverture, la caméra est en mode Solide ombré pour la navigation. Le profil de lumière complet est disponible en mode Rendu Cycles au même cadrage.

Le fichier pèse **1,66 Go**. La génération complète a pris environ **44 s** sur ce poste. Les géométries répétées restent instanciées. Les 579 maillages et 235 matériaux sont répartis en collections dédiées. Les fichiers d’images externes et objets liés ont été contrôlés à la réouverture. Le calque et la caméra `PREVIEW_SOIL` permettent de revoir le sol nu à **14 cm**. La revue a distingué le maillage, la réponse diffuse et l’incidence rasante. Les caméras 02 à 08 et `Collar` permettent d’inspecter les strates et les pieds des arbres.

La canopée d’érable dépasse à elle seule le carré évalué. Le peuplement de raccord au sud laisse passer la lumière vers le sol de la scène. Cette densité de tiges adultes teste le recouvrement à une échelle volontairement serrée. Les repousses et arbres L2 élargissent la lecture à l’extérieur du carré. Leur intégration est moins détaillée que celle des cinq maîtres.

## Règles intégrées aux compétences EVORIA

| Compétence | Fichiers et mise à jour |
|---|---|
| Arbres | [SKILL.md](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/SKILL.md) et [terrain-root-integration.md](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/terrain-root-integration.md) définissent le collet évalué, l’enfouissement par défaut et la conservation du maître. |
| Placement NAT-12 | [SKILL.md](../../.agents/skills/evoria-ecological-placement-intelligence/SKILL.md), [grounding.md](../../.agents/skills/evoria-ecological-placement-intelligence/references/grounding.md) et [blender-contact-audit.md](../../.agents/skills/evoria-ecological-placement-intelligence/references/blender-contact-audit.md) documentent la collision par catégorie, les appuis et les deux nouveaux contrôles. |
| Génération procédurale | [SKILL.md](../../.agents/skills/evoria-procedural-generation/SKILL.md) et [deterministic-placement.md](../../.agents/skills/evoria-procedural-generation/references/deterministic-placement.md) relient placement, sections occupées et rejeu des contrôles. |
| Végétation basse | Les points d’appui au collet et la revue à hauteur d’œil sont intégrés aux compétences [Végétation](../../.agents/skills/evoria-vegetation-engineering/SKILL.md) et [Herbes](../../.agents/skills/evoria-grass-ground-cover/SKILL.md). |
| Matière organique | [SKILL.md](../../.agents/skills/evoria-forest-micro-details/SKILL.md) et [organic-wear.md](../../.agents/skills/evoria-forest-micro-details/references/organic-wear.md) précisent les dépôts contre le bois par taxon, selon l’abri et le relief. |
| Sol et assemblage | [Sols naturels](../../.agents/skills/evoria-advanced-soil-earth-engineering/SKILL.md), [vegetation-contact-and-transitions.md](../../.agents/skills/evoria-advanced-soil-earth-engineering/references/vegetation-contact-and-transitions.md) et [Assemblage forestier](../../.agents/skills/evoria-forest-ground-assembly/SKILL.md) publient la reprise des appuis et le contact avec les couches végétales. |
| Éclairage | [SKILL.md](../../.agents/skills/evoria-advanced-lighting-engineering/SKILL.md) et [blender-environmental-noon.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/blender-environmental-noon.md) rendent bloquante la revue à hauteur humaine de l’éclairage dans Blender. |
| Routage | Le [socle Nature](../art/nature/STANDARDS.md#raccords-arbres-et-éclairage) et [l’index des compétences](../SKILLS_INDEX.md#skills-nature) relient la règle commune aux méthodes qui l’appliquent. |

Le [module NAT-12](../../Tools/Blender/nature_tree_grounding.py) applique les règles de pose et de collision. Le [générateur](../../Tools/Blender/Environment/build_alpine_forest.py) et son [assemblage du sous-bois](../../Tools/Blender/Environment/alpine_understory.py) reconstruisent la parcelle avec les sources locales. Le [validateur](../../Tools/Blender/audit_nature.py) exécute les contrôles `root_burial` et `collar_cover` à partir du bloc Texte `EVORIA · NAT-12 profile.json` embarqué dans le fichier.
