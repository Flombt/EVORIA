# Création et validation du skill géologie et sols forestiers

**1ᵉʳ décembre 2026** · Dépôt Unity `D:\EVORIA` · Validation documentaire

## Fichiers livrés

Le skill [evoria-advanced-geology-ground-engineering](../../.agents/skills/evoria-advanced-geology-ground-engineering/SKILL.md) contient **346 fichiers**. Le point d’entrée oriente vers la référence demandée, la famille concernée et les critères de revue.

| Ensemble | Livraison |
|---|---|
| Bibliothèque de production | 152 dossiers GEO. Chaque dossier contient un README technique et un PROMPT réutilisable. |
| Catalogue | Annexe A préservée, catalogue JSON et index Markdown avec alias FR/EN, matières parent, échelle, usages, profils, liens et statut. |
| Méthodes | 29 documents Markdown hors fiches, index et annexe compris. Ils couvrent sources, méthodes géologiques, modélisation, matériaux, placement, météo et fluides, Unity HDRP et validation. |
| Préparation de production | 9 fichiers sous `assets/`, comprenant profils d’asset et de carte, manifeste et leurs schémas, profil de préparation Reference Factory, modèle de prompt et modèle de rapport. |
| Outillage | `geo_catalog.py` pour rechercher, afficher, actualiser la vue Markdown et vérifier les liens et contenus, sur la bibliothèque standard Python. |
| Découverte | `SKILL.md` et métadonnées UI `agents/openai.yaml`. |

[Catalogue consultable](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog-index.md) · [Annexe d’origine](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/source-catalog.md) · [Recherche et validation](../../.agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py)

| Catégorie | IDs | README | Prompts |
|---|---|---:|---:|
| Roches magmatiques | GEO-001 à GEO-018 | 18 | 18 |
| Roches sédimentaires | GEO-019 à GEO-036 | 18 | 18 |
| Roches métamorphiques | GEO-037 à GEO-050 | 14 | 14 |
| Minéraux, filons et concrétions | GEO-051 à GEO-062 | 12 | 12 |
| Blocs forestiers et morphologies | GEO-063 à GEO-076 | 14 | 14 |
| Galets, cailloux et lits de rivière | GEO-077 à GEO-090 | 14 | 14 |
| Graviers, gravillons et grains | GEO-091 à GEO-102 | 12 | 12 |
| Sols forestiers et horizons | GEO-103 à GEO-116 | 14 | 14 |
| Sentiers et surfaces de transition | GEO-117 à GEO-128 | 12 | 12 |
| Dépôts meubles, boues et sédiments | GEO-129 à GEO-138 | 10 | 10 |
| Affleurements et reliefs modulaires | GEO-139 à GEO-146 | 8 | 8 |
| Interfaces naturelles et microhabitats | GEO-147 à GEO-152 | 6 | 6 |

## Architecture et standards communs

Le projet Unity est situé dans `D:\EVORIA`. Le dossier de travail initial sur le Bureau contient les sorties de travaux. Le nouveau skill reprend de la bibliothèque documentaire de [flore](../../.agents/skills/evoria-advanced-forest-flora-engineering/SKILL.md) le point d’entrée compact, l’index double JSON/Markdown, les références par famille et les protocoles de production. Les paires README/PROMPT sont rassemblées par GEO conformément à la demande. Les 152 données d’origine concordent avec le catalogue géologique local.

Le [standard commun de production](../art/ASSET_PRODUCTION_STANDARD.md) centralise édition des sources, unités, pivot, provenance, UV/export, GUID, validations et présentation. La géologie utilise le [protocole de calibration lumineuse](../../.agents/skills/evoria-advanced-lighting-engineering/references/asset-calibration.md) et y ajoute les cadrages de témoins, tuiles de sol, galets et affleurements. Fond blanc neutre, plateau blanc mat, macros à l’échelle, clay et wireframe restent des preuves de studio. Une liste d’export jeu explicite permet de contrôler les objets réellement importés.

[AGENTS.md](../../AGENTS.md) et le [registre des compétences](../SKILLS_INDEX.md) orientent vers le skill. [VALIDATION.md](../VALIDATION.md) relie le présent audit aux preuves du projet.

## Couverture scientifique et technique

Le [registre des sources](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/sources.md) rassemble **67 notices**, dont 59 utilisées par les fiches. BGS, USGS, BRGM, FAO, NRCS, Humusica, Open University, Smithsonian et les références spécialisées soutiennent classifications, textures, processus, premiers témoins et conditions géologiques. Chaque fiche précise le trait et les vues à rechercher. Les cotes de production sont identifiées comme cibles artistiques ajustables, sauf classes ou mesures rattachées à un référentiel. Les images doivent encore être sélectionnées par spécimen, localité, échelle et droit de réemploi avant une production.

Les méthodes couvrent formes, volumétries et discontinuités, sculpture, bpy, Geometry Nodes, scan, UV et bake, matière HDRP, Terrain Layers, prefabs, collisions, LOD, culling et tests en Player. Les résultats d’implantation, eau, météo, lumière, flore, racines et audio s’insèrent dans les [contrats EVORIA](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/environment/contracts.md). La Reference Factory existe et son catalogue actuel traite des essences. Le profil de préparation géologique documente le futur mapping. L’essai d’import de ce profil reste à effectuer lors d’une demande de production. [Reference Factory](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/reference-factory.md)

Le [profil granitique de la Vallée de la Source](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/geology/valley-profiles.md) est une proposition articulée en huit zones. Le gneiss, le grès et les profils carbonaté, volcanique, mafique, métamorphique et tourbeux possèdent leurs propres compatibilités. La géologie finale de la carte, le rapprochement entre l’emprise de 512 × 512 m du cahier des charges et les 256 × 256 m explorables du dépôt ainsi que le plan autonome cité `evoria-map/README.md` restent à confirmer.

## Intégrité de l’annexe, des catégories et des chemins

**Réussi.** Comparaison textuelle de l’annexe livrée à l’annexe jointe. Comparaison des 152 IDs, noms, types, catégories, priorités et données de visuel et d’usage. Le validateur a trouvé 152 paires, 12 catégories, 44 scénarios et les liens relatifs résolus, sans ID en double ni entrée manquante. Les essais négatifs ont détecté ID dupliqué, source inconnue, prompt manquant et lien cassé. RG-42 est réussi sur ce catalogue initial.

## Métadonnées YAML et schémas JSON

**Réussi.** `quick_validate.py` de `skill-creator` accepte le point d’entrée. Lecture indépendante du YAML du skill, de l’interface et des 152 fiches. Validation Draft 2020-12 des trois schémas et de leurs exemples. Des entrées incompatibles ont été rejetées, dont un statut `Approved` sans preuves. Le profil de préparation Factory se lit comme JSON. Le format est conforme à la [spécification Agent Skills](https://agentskills.io/specification).

## Découverte dans Codex

**Réussi.** Le serveur de l’application de bureau `codex-cli 0.171.0-alpha.13.2`, interrogé par `skills/list` avec `forceReload`, a renvoyé une seule occurrence du skill, active et située au chemin prévu dans les deux contextes `D:\EVORIA` et `D:\EVORIA\Assets\_Project`. La description permet la sélection selon la demande et le nom permet l’invocation explicite. L’activation implicite dépend de la sélection du client et du contexte de chaque demande. [Découverte locale](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [API du serveur Codex](https://learn.chatgpt.com/docs/app-server#skills)

## Spécificité des fiches et recherche

**Réussi sur le périmètre documentaire.** Les sections diagnostic, construction Blender, matière, placement et représentation sont distinctes pour toutes les références au contrôle de duplication exacte. La revue de contenu a pris un cas par catégorie.

| Fiche | Trait vérifié dans la paire |
|---|---|
| GEO-001 | Cristaux imbriqués et distinction de taille par rapport au granite grossier |
| GEO-020 | Ooïdes coupés, ciment et échelle du grain |
| GEO-043 | Clivage, chant et relation avec le litage |
| GEO-059 | Filon traversant, hôte et vérification en coupe |
| GEO-073 | Volume enterrable, ancrage et test du collet |
| GEO-081 | Filon conservé après abrasion, appui du galet et niveau variable |
| GEO-091 | Intervalle Wentworth, relief au bake et test d’échelle |
| GEO-108 | Organisation des horizons du moder et sources pédologiques |
| GEO-123 | Rigole liée au thalweg et profil d’altitudes |
| GEO-135 | Source de versant, matrice et passage au pied de pente |
| GEO-144 | Fissure volumétrique, datum et chenal aval |
| GEO-148 | Croûte saxicole, support indépendant et distinction du foliacé |

La recherche a retrouvé l’arène granitique sans accents, le bloc à patine par alias anglais, le gravier par taille, les blocs liés au granite par parent et la fissure de résurgence par ID. Un essai indépendant a suivi le routage de GEO-081 en préparation documentaire. À partir de ce retour, RG-25 et RG-35 sont reliés directement à la paire et le contrat de test nomme les scénarios comme tels.

## Laboratoire, versions et état des productions

Le [Rock & Ground Laboratory](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/validation/rock-laboratory.md) décrit les postes, caméras, vérifications et preuves. Les [44 scénarios](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/validation/scenarios.md) portent chacun entrées, étapes, résultat attendu, défauts, preuve et statut. RG-42 porte sur les documents livrés. Les 43 autres scénarios sont à exécuter avec les futurs assets, scènes et fournisseurs. Toutes les références sont `Planned`. Les mesures de photoréalisme, d’export et de performances restent aux futures productions.

La copie inspectée déclare Unity `6000.2.13f1`, HDRP demandé `17.6.0` et HDRP verrouillé et présent dans le cache `17.2.0`. La documentation cite `6000.6.2f1`. Blender `5.2.1 LTS` a été interrogé pour sa version. L’éditeur, le package actif, la résolution des liaisons et les preuves du Player seront établis dans la copie utilisée pour produire. [Guide d’intégration](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/unity/delivery.md)

## Utilisation

Depuis un chat Codex ouvert dans `D:\EVORIA`, formuler par exemple `Utilise $evoria-advanced-geology-ground-engineering pour préparer GEO-073 et expliquer son ancrage en sous-bois.`

```powershell
rtk proxy python .agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py find "galet" --profile valley-granitic
rtk proxy python .agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py show GEO-081
rtk proxy python .agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py validate
```
