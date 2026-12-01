# Création et validation du skill Hydrologie d’EVORIA

Ce rapport décrit le lot initial V1. Pour la production et les vérifications courantes, consulter le [standard V2](../../.agents/skills/evoria-advanced-waterways-engineering/references/production/physics-first.md) et l’[audit V2](WATERWAYS_PHYSICS_FIRST.md).

Travail effectué le 1er décembre 2026 dans le projet Unity `D:/EVORIA`. La demande collée fixe le périmètre de création du skill. Le cahier des charges joint fournit les 48 chapitres, l’annexe des 152 entrées et les 64 scénarios. Les scènes, clips et composants de jeu font partie des futurs lots de production.

## Catalogue et fichiers créés

Le [SKILL.md](../../.agents/skills/evoria-advanced-waterways-engineering/SKILL.md) et ses métadonnées donnent le routage par ID et besoin. Le point d’entrée est placé dans le dossier du jeu `D:/EVORIA/.agents/skills/` pour une découverte au niveau du projet Codex. L’[index lisible](../../.agents/skills/evoria-advanced-waterways-engineering/references/index.md) et l’[index machine](../../.agents/skills/evoria-advanced-waterways-engineering/references/catalog-index.json) donnent les intitulés français, alias anglais, types d’origine, types de livraison, priorités et états. Les 152 dossiers dans les douze catégories contiennent **152 README et 152 PROMPT**. Le skill compte 345 fichiers, dont 335 Markdown, huit JSON, un YAML d’interface et un script Python. L’[annexe conservée](../../.agents/skills/evoria-advanced-waterways-engineering/references/source-catalog.md) permet une comparaison avec les titres et descriptions d’origine.

| Catégorie | ID | Fiches et prompts par famille |
| --- | --- | ---: |
| Sources et émergences | WAT-001 à WAT-012 | 12 |
| Ruisseaux et petits chenaux | WAT-013 à WAT-030 | 18 |
| Rivières, jonctions et transitions | WAT-031 à WAT-046 | 16 |
| Cascades, chutes et torrents | WAT-047 à WAT-062 | 16 |
| Mares, étangs, bassins et lacs | WAT-063 à WAT-078 | 16 |
| Zones humides et eaux diffuses | WAT-079 à WAT-090 | 12 |
| Berges, fonds et raccords | WAT-091 à WAT-102 | 12 |
| Interfaces de flore | WAT-103 à WAT-112 | 10 |
| Écoulement de surface, mousse et optique | WAT-113 à WAT-124 | 12 |
| États et événements hydrologiques | WAT-125 à WAT-134 | 10 |
| Marées et littoraux | WAT-135 à WAT-144 | 10 |
| Mers, océans et vagues | WAT-145 à WAT-152 | 8 |

Chaque fiche traite son gabarit d’essai, ses interfaces et supports, sa source Blender, ses observables, ses états et matériaux, son runtime, ses LOD et ses critères. Les fiches de nénuphars, potamots et autres taxons aquatiques relient les dix identifiants botaniques existants. Un effet, un état, un profil ou une interface prévoit une démo Blender et des paramètres réutilisables. Les références WAT sont au statut initial `Planned`.

## Couverture des 48 chapitres

| Chapitres | Connaissances et fichiers |
| --- | --- |
| 1–5 | Vision, organisation, responsabilités, formats et standard commun. [Compétence](../../.agents/skills/evoria-advanced-waterways-engineering/SKILL.md) · [Intégration](../../.agents/skills/evoria-advanced-waterways-engineering/references/integration/ownership.md) · [Standard commun](../art/ASSET_PRODUCTION_STANDARD.md) |
| 6–11 | Unités, forces, écoulement à surface libre, choix des solveurs, stabilité, bilan, stock et graphe. [Physique](../../.agents/skills/evoria-advanced-waterways-engineering/references/physics/open-channel-and-solvers.md) · [Hydrologie](../../.agents/skills/evoria-advanced-waterways-engineering/references/hydrology/network-and-states.md) |
| 12–16 | Ports, profils, splines, sections, tolérances, bathymétrie et sélection dans le catalogue approuvé. [Contrats](../../.agents/skills/evoria-advanced-waterways-engineering/references/modular/ports-and-profiles.md) · [Assemblage](../../.agents/skills/evoria-advanced-waterways-engineering/references/modular/assembly.md) |
| 17–28 | Sources et chenaux, rivières, cascades, impacts, bassins, milieux humides, sédiments et flore, littoraux, vagues et états. [Guides par famille](../../.agents/skills/evoria-advanced-waterways-engineering/references/index.md#familles) |
| 29–32 | Fresnel, absorption, diffusion, reflets, caustiques, sous-marin et ligne d’eau. [Optique](../../.agents/skills/evoria-advanced-waterways-engineering/references/optics/water-optics.md) |
| 33–38 | Sources Blender, animation réelle, double validation, export et requêtes HDRP, audio. [Animation](../../.agents/skills/evoria-advanced-waterways-engineering/references/animation/blender-and-runtime.md) · [Successeur du protocole de preuve](../../.agents/skills/evoria-advanced-waterways-engineering/references/validation/viewport.md) · [Livraison](../../.agents/skills/evoria-advanced-waterways-engineering/references/unity/delivery.md) · [Requêtes](../../.agents/skills/evoria-advanced-waterways-engineering/references/unity/hdrp-and-queries.md) · [Audio](../../.agents/skills/evoria-advanced-waterways-engineering/references/integration/audio.md) |
| 39–44 | Quatre profils de qualité et benchmark, scène de laboratoire, bibliothèque future, provenance et diagnostic, 64 protocoles. [Performances](../../.agents/skills/evoria-advanced-waterways-engineering/references/unity/performance.md) · [Laboratoire](../../.agents/skills/evoria-advanced-waterways-engineering/references/validation/water-laboratory.md) · [Scénarios](../../.agents/skills/evoria-advanced-waterways-engineering/references/validation/scenarios.md) · [Reference Factory](../../.agents/skills/evoria-advanced-waterways-engineering/references/assets-reference-factory.md) |
| 45–48 | Ordre de production de la vallée, livrables et données, sources techniques, règles de validation et périmètre. [Vallée](../../.agents/skills/evoria-advanced-waterways-engineering/references/integration/valley.md) · [Sources](../../.agents/skills/evoria-advanced-waterways-engineering/references/sources.md) · [Procédures de contrôle](../../.agents/skills/evoria-advanced-waterways-engineering/references/validation/catalog-checks.md) |

Les [gabarits de profil et de port](../../.agents/skills/evoria-advanced-waterways-engineering/assets/module-profile-template.json), le [schéma JSON](../../.agents/skills/evoria-advanced-waterways-engineering/assets/module-profile.schema.json), le [manifest](../../.agents/skills/evoria-advanced-waterways-engineering/assets/manifest-template.json), le [prompt type](../../.agents/skills/evoria-advanced-waterways-engineering/assets/production-prompt-template.md) et le [rapport type](../../.agents/skills/evoria-advanced-waterways-engineering/assets/report-template.md) fournissent les formats du premier lot.

## Existant et décisions

- Le dépôt principal contient `L_PrototypeValley` et les laboratoires des galets GEO-077 et GEO-081. GEO-081 a déjà montré une surface HDRP Pool, une réfraction et deux hauteurs d’eau en Player sous Unity 6000.2.13f1/HDRP 17.2.0. La preuve concerne le galet avec des caustiques désactivées. Les localisations et méthodes des rendus existants sont consignées ici. [GEO-077](../art/geology/GEO-077/RAPPORT.md) · [GEO-081](../art/geology/GEO-081/RAPPORT.md)
- La copie de travail `.evoria-work/first-valley-398be64` contient `RiverSurface.fbx`, `BasinSurface.fbx`, `StreamFoam.fbx` et `FirstValleyWaterMotion.cs`. Le script anime un décalage d’UV de matériau. Les fiches WAT de production exigent un inventaire et de vrais observables pour reconnaître un support réutilisable.
- La proposition de carte couvre 512 × 512 m avec environ 100 m de dénivelé. Le README et le jalon du dépôt décrivent environ 256 × 256 m explorables. La proposition de 512 m et la zone explorable de 256 m restent deux hypothèses à confirmer avant l’assemblage réel. Les informations de carte disponibles viennent du README, de la feuille de route et des documents d’architecture. [README](../../README.md) · [Plan technique](../ARCHITECTURE_TECHNIQUE.md)
- Reference Factory est déjà présent et son classement est surtout botanique. Le guide WAT fournit des catégories hydrologiques et des données de provenance à reprendre dans une future extension. [Outil existant](../../EVORIA_Reference_Factory/README.md)
- Le test de poste a relevé Intel Core Ultra 7 255HX, RTX 5070 Ti Laptop GPU à 12 227 MiB et 33 731 043 328 octets de RAM rendus visibles par le système. Les budgets et la cible en QHD/QHD+ sont des critères de benchmark. [Profils et budget](../../.agents/skills/evoria-advanced-waterways-engineering/references/unity/performance.md)

## Compétences et standard mis à jour

[AGENTS.md](../../AGENTS.md) et le [registre des compétences](../SKILLS_INDEX.md) orientent vers WAT pour la production et les raccordements. Les deux compétences historiques sur l’eau conservent leurs usages. [Eau des paysages](../../.agents/skills/evoria-water-simulation/SKILL.md) porte le placement et les réglages courants. [Fluides avancés](../../.agents/skills/evoria-advanced-fluid-engineering/SKILL.md) porte les principes, propriétés et solveurs mutualisés.

Les guides d’[éclairage](../../.agents/skills/evoria-advanced-lighting-engineering/references/water-optics.md), de [météo](../../.agents/skills/evoria-advanced-atmosphere-weather-engineering/references/hydrological-cycle.md), de [génération procédurale](../../.agents/skills/evoria-procedural-generation/SKILL.md), de [géologie](../../.agents/skills/evoria-advanced-geology-ground-engineering/SKILL.md) et de [flore](../../.agents/skills/evoria-advanced-forest-flora-engineering/SKILL.md) ont reçu des liens ciblés. Le standard commun centralise la séparation géométrie, propriétés, matière, états et lumière. Il mène à la procédure de validation aquatique, depuis remplacée par la preuve V2 dans la vue 3D. [Standard commun](../art/ASSET_PRODUCTION_STANDARD.md)

## Vérification des outils et limites

- **Blender.** En arrière-plan sous 5.2.1 LTS, le contrôle bpy a instancié un domaine liquide, lu FLIP/APIC, activé cache Modular et mesh, vérifié le support Alembic et lu une transformation animée de 0,8 à 0,1 m à 30 i/s. Il s’agit d’un test de fonctionnalité d’édition.
- **Unity.** Dans un projet temporaire sous 6000.2.13f1 et HDRP 17.2.0, l’éditeur sans GPU a compilé et instancié `WaterSurface`, appliqué les trois types de surface natifs et vérifié la projection, la direction de recherche et les propriétés `geometryType`, `scriptInteractions` et `caustics`. Le test a terminé avec le code 0. Le manifest du dépôt vise 17.6.0 et son lock/cache résolvent 17.2.0. L’écart est à résoudre ou à réévaluer avant un import de production. L’asset HDRP principal sélectionné par GUID dans Graphics Settings a eau, SSR et SSR transparents désactivés. Les niveaux de qualité n’indiquent pas d’autre asset HDRP. [Matrice détaillée](../../.agents/skills/evoria-advanced-waterways-engineering/references/integration/version-matrix.md)
- **Sources consultées.** Documentation officielle Unity et Blender, OpenAI et Agent Skills, hydrologie et hydraulique USGS, USACE et BRGM, marées NOAA et SHOM, propriétés IAPWS et sources scientifiques sur l’optique et les solveurs. Les mesures de terrain, illustrations authentiques précises et licences d’un asset seront ajoutées au moment de sa production. [Bibliographie et périmètres](../../.agents/skills/evoria-advanced-waterways-engineering/references/sources.md)

## Tests du catalogue et du contrat

| Contrôle | Résultat et preuve |
| --- | --- |
| Format Agent Skills et YAML | `quick_validate.py` réussi. PyYAML lit les 152 fiches WAT, le YAML d’interface et les 36 points d’entrée de compétences du dépôt. |
| Découverte Codex | `skills/list` avec `forceReload` renvoie une occurrence active depuis `D:/EVORIA` et depuis `D:/EVORIA/Assets/_Project`. La découverte s’effectue dans le projet qui a ce dossier comme racine. [API Codex](https://learn.chatgpt.com/docs/app-server#skills) |
| Exhaustivité et navigation | T63 réussi pour ce catalogue. 152 paires, 12 catégories, 64 IDs de scénarios, dix taxons aquatiques, 5 322 occurrences de liens locaux et leurs ancres. L’annexe du skill est identique à l’annexe jointe. |
| Profils JSON | Le validateur Draft 2020‑12 accepte le schéma, les quatre profils de démonstration et le port autonome. Il rejette un état incomplet et une approbation sans preuves. Un manifeste témoin se relie au profil WAT-014. |
| Catalogue et gabarit métrique | 17 assertions de ligne de commande réussies, dont recherche FR/EN, ID absent, raccord droit, rotation, approche–chute et chute–bassin. Le gabarit WAT-014 utilise 0,12 m³/s, 0,12 m² et des vitesses signées de 1 m/s en valeur absolue. L’impact de la chute et celui du bassin concordent à (0, −0,50, 0,72) m dans le repère de la chute. |
| Cas rejetés | Décalage de 0,10 m contre tolérance de 0,005 m dans le banc, angle de 10° contre 2°, classes incompatibles, incohérence `Q = A v`, volume décroissant avec la cote et temps répété dans une courbe d’humidité. Les commandes retournent 1 et une raison. |
| Lecture indépendante | Essai sur WAT-047 et WAT-088. Il a conduit à rendre le statut visible dans l’index et en console, à préciser l’UTF‑8 sur Windows, à relier directement les contrôles d’optique et à fournir les gabarits de chute, de bassin et de séchage. |

[Procédure et commandes de reproduction](../../.agents/skills/evoria-advanced-waterways-engineering/references/validation/catalog-checks.md)

## Éléments à valider en production

Les 64 scénarios sont documentés et les validations d’assets restent à réaliser dans les conditions définies par leurs fiches. Le Water Laboratory et l’interface Editor de la Waterway Library sont des conceptions. Des quantités et tolérances chiffrées dans les gabarits servent aux démonstrations et à la comparaison, puis devront être calibrées par classe. Les rendus des modules, la lecture de caches dans Unity, les effets optiques de scène complète, les mesures GPU/CPU et les vérifications de plateforme restent ouverts.
