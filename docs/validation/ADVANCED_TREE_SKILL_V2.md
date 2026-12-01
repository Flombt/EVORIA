# Mise à niveau Arbres V2 d’EVORIA

Livraison locale le 1er décembre 2026 dans le dépôt principal `D:/EVORIA`. La compétence conserve son identifiant `evoria-advanced-tree-ecosystem-engineering`. Ce dépôt contient les sources de production, le registre, les guides interconnectés et Reference Factory. Le checkout Unity imbriqué et les lots de travail servent au relevé de disponibilité et de versions. [Skill](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/SKILL.md) · [Jalon](../ROADMAP.md)

## Livrables

| Ensemble | Contenu |
|---|---|
| Catalogue | 21 fiches README, 21 prompts individuels et 21 profils JSON classés en sept familles. Les 18 références historiques conservent leurs IDs. Les trois candidats alpins ont leur propre fiche. Les 51 IDs du registre, variantes comprises, débouchent sur un taxon avec leur statut réel. [Index](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/catalog-index.md) |
| Réemploi et production | Modes AUDIT, REPAIR, CREATE, VARIANT et OPTIMIZE, décisions par composant, retour arrière, contrôle de Blender, matériaux, vent, studio, export, performances et HDRP. [Routage](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/routing.md) · [Matrice de migration](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/migration/reuse-and-compatibility.md) |
| Preuve visuelle | Accès en lecture seule aux index et sessions Factory. Recherche de chemin, statut, type, provenance, résolution, qualité technique, modèle et seed. Déduplication exacte et perceptuelle sur sélection, vérification ciblée et planches locales. [Guide](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/evidence/reference-factory.md) · [Index d’images ouvertes](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/evidence/curated-references.json) |
| Alpes et placement | Profils de station, lectures WSL, SLF et Info Flora, profil de placement et sélection déterministe parmi les actifs et variantes approuvés. [Guide](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/workflows/alpine-placement.md) |
| Validation et continuité | 48 protocoles T01–T48, neuf gabarits JSON, consignes de dossier de reprise locale, inventaire et audit du chêne. [Scénarios](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/validation/scenarios.md) · [Contrats et gabarits](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/workflows/data-contracts.md) · [Audit du chêne](trees/TREE_OAK_HERO_01_V2_READONLY.md) |
| Entrées du dépôt | [AGENTS.md](../../AGENTS.md), [SKILLS_INDEX](../SKILLS_INDEX.md), [bibliothèque](../art/trees/README.md) et [journal de validation](../VALIDATION.md) relient la compétence, le catalogue et les preuves. |

## Catalogue réel et conservation

Les 17 README botaniques historiques correspondent aux membres d’origine de `EVORIA_17_Arbres_README.zip`, octet par octet. Le dépôt établit `TREE_OAK_HERO_01` pour le chêne pédonculé. Les 18 HERO historiques repérés par fiche ou fichier couvrent les références arboricoles constatées. Les 68 taxons de l’atlas exploratoire continuent de servir à la recherche. Les sources du projet et le cahier joint distinguent les données scientifiques et les dimensions de composition. [Sources historiques et empreintes](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/source-catalog.md)

| Candidats à approuver | ID prévu |
|---|---|
| Épicéa commun, *Picea abies* | TREE_NORWAY_SPRUCE_HERO_01 |
| Arolle, *Pinus cembra* | TREE_SWISS_STONE_PINE_HERO_01 |
| Pin à crochets, *Pinus mugo* subsp. *uncinata* | TREE_MOUNTAIN_PINE_HERO_01 |

La recherche de sources, FBX et prefabs dans les racines EVORIA inspectées n’a repéré aucun HERO portant ces IDs. Les taxons exploratoires existants sont reliés. Le pin à crochets accepte le nom *Pinus uncinata*. Aucune entrée candidate ne porte un statut de placement approuvé.

## Fichiers et images contrôlés

- **Inventaire**. Sept sources .blend HERO et neuf exports FBX HERO dans le dépôt principal. Chêne et hêtre ont les trois éléments locaux, dont le prefab. Le banian et le sapin pectiné ont des sources HERO dans des lots distincts. D’autres arbres ont des preuves historiques ou scripts de construction et des chemins à résoudre. Les statuts Unity historiques sont conservés comme états du registre. [Inventaire détaillé](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/migration/inventory.md)
- **Factory**. 6 893 jobs, dont 1 548 enregistrements à fichier résolu, avec 1 463 dans la campagne nocturne. Les jobs avec fichier sont synthétiques. Les preuves authentiques locales et les rendus historiques entrent par leurs chemins et dossiers de provenance. [Reference Factory](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/evidence/reference-factory.md)
- **Audit**. Ouverture en lecture seule du .blend du chêne avec Blender 5.2.1 LTS, auto-exécution coupée. Quatre collections LOD, 17 images empaquetées, courbes et sculpture éditable ont été constatées. Les empreintes de la source, du FBX, du prefab et de leurs deux .meta concordent avant et après. Sept images ont été ouvertes : trois concepts Factory, deux vues Blender historiques, une capture Unity historique et une photographie authentique de pin. La jonction de grain du chêne mérite un retest local en clay, UV et normales. Le collet, les courbes et le port sont conservés comme base de cette vérification. [Audit complet](trees/TREE_OAK_HERO_01_V2_READONLY.md)

## Vérifications réalisées

| Contrôle | Résultat et périmètre |
|---|---|
| T01, découverte et format | `quick_validate.py` accepte le paquet. L’app-server de Codex CLI 0.166.0 lit la description V2 et les métadonnées UI depuis `D:/EVORIA`. Le checkout imbriqué conserve sa propre entrée. |
| T02–T04, catalogue et archive | Le catalogue séparé concorde avec l’annexe du cahier des charges. Les 21 fiches et les 51 IDs de registre sont routables. Les 17 README correspondent aux octets du ZIP. Le validateur de l’atlas d’origine accepte les 68 entrées exploratoires. |
| T05–T06 et T10, index et provenance | La présence des 1 548 chemins a été vérifiée. Le décodage et les empreintes des sept images effectivement ouvertes sont contrôlés, avec provenance, qualité technique et licence lorsqu’elle est documentée. |
| T07–T09, robustesse | Un lot temporaire vérifie doublons exacts/proches, PNG corrompu, image absente, chemin hors racine, génération de planche et refus d’écraser une planche existante. Les originaux et la base du lot conservent leurs empreintes. |
| T13, fichiers du chêne | Le manifeste de l’audit relit cinq fichiers et les deux GUID, à partir de la baseline mesurée. Le validateur rejette un SHA erroné et un doublon de catalogue. [Manifeste](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/migration/oak-asset-manifest.json) |
| T14, leçons du réemploi | Audit limité au chêne et aux composants vus. Les décisions et leurs retests sont décrits dans le rapport de l’arbre. |
| T45 et T48, revue indépendante | `TREE_LARCH_SLOPE_01` résout vers le mélèze adulte de référence, avec statut `Planned` pour la variante. Une revue indépendante a sélectionné deux concepts de racines Factory (`14248f0295625710d1a6` et `20c040119401613cc128`) et consulté les vues historiques du collet et d’hiver. Le profil de diffusion, le prefab et les matériaux déclarés du HERO restent à résoudre. L’admissibilité exige les preuves et l’approbation du modèle et de la variante. |

Les 48 protocoles sont disponibles. La table indique ceux éprouvés et leurs limites. Les autres restent au statut `NOT RUN`. Les preuves de 17.6 dans les rapports historiques restent liées à leurs versions.

### Recherche botanique

Info Flora confirme les aiguilles tétragones et les cônes pendants de l’épicéa, les faisceaux de cinq aiguilles raides de l’arolle et les cônes asymétriques du pin à crochets dressé. La fiche de l’arolle a été ajustée sur la rigidité des aiguilles, séparément du volume visuel de sa couronne. L’Atlas du JRC, le National Park Service et Kew étayent les références hors des communautés suisses. WSL et SLF ont servi à qualifier l’usage des données sur neige, station et limite forestière. [Sources et annexe historique](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/source-catalog.md)

## Compatibilité et étapes au jalon

Le Unity du projet principal déclare `6000.2.13f1`, avec HDRP `17.2.0` dans le lock et le cache et `17.6.0` demandé par le manifest. Le checkout imbriqué résout `6000.6.2f1` et HDRP `17.6.0`. Les preuves historiques et les choix de passe restent liés à leur configuration. Les mesures de performance, les passes de vent et de lumière, l’import des versions présentes et les placements restent à éprouver en Unity sur une configuration résolue. Les dépendances internes des autres .blend s’inspectent au fil des missions. [Compatibilité](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/migration/reuse-and-compatibility.md)

## Lancer une mission individuelle

Dans un chat ouvert depuis `D:/EVORIA`, invoquer `$evoria-advanced-tree-ecosystem-engineering`, préciser le mode et l’ID, par exemple `AUDIT TREE_OAK_HERO_01 : comparer le collet à la sélection existante`. Charger la fiche et le prompt de cet ID. Pour un alias ou un modèle hérité, lancer l’outil de recherche et garder le statut et l’ID de la variante dans le dossier. [Index et prompts](../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/catalog-index.md)
