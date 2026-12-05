# Catalogue des profils de sol EVORIA

Les 60 entrées documentent des profils, composantes, états, raccords et usages. Chaque fiche porte sa méthode et son prompt. Les références GEO et NAT restent propriétaires des sources. Le statut des modèles est consultable dans le [registre Blender](../../../../../docs/ASSET_REGISTER.md#bibliothèque-blender-prête). Les alias ouvrent la fiche et le prompt canoniques.

**P0** désigne les références de conception prioritaires pour prairie et sous-bois lorsque la station et les sources sont compatibles. **P1** couvre les états et raccords complémentaires. **P2** désigne les cas spécialisés. Choisir les profils utiles à la demande.

Toutes les entrées appliquent [Soil Microstructure First V2](../../SKILL.md). Vérifier le point propre à la fiche sous le couvert masqué lorsque la production comporte une terre. Les recettes paramétriques et matériaux restent communs. [Contrôle macro](../quality-and-performance.md#inspection-dans-blender)

## Matrices, textures pédologiques et substrats

| Fiche | Usage | Correspondances |
|---|---|---|
| [SOIL-001 — Terre brune organo-minérale](SOIL-001.md) | Application · P0 | GEO-110, GEO-118 |
| [SOIL-002 — Humus forestier sombre](SOIL-002.md) | Alias · P0 | GEO-106, GEO-105 |
| [SOIL-003 — Terre sableuse claire](SOIL-003.md) | Application · P1 | GEO-114 |
| [SOIL-004 — Arène granitique](SOIL-004.md) | Application · P0 | GEO-102, GEO-113, GEO-002 |
| [SOIL-005 — Terre sablo-limoneuse](SOIL-005.md) | Profil · P1 | GEO-114, GEO-115 |
| [SOIL-006 — Terre limoneuse](SOIL-006.md) | Application · P1 | GEO-115, GEO-131 |
| [SOIL-007 — Terre limono-argileuse](SOIL-007.md) | Profil · P1 | GEO-115, GEO-116 |
| [SOIL-008 — Terre argileuse](SOIL-008.md) | Application · P1 | GEO-116, GEO-133 |
| [SOIL-009 — Terre caillouteuse](SOIL-009.md) | Application · P0 | GEO-098, GEO-096, GEO-073 |
| [SOIL-010 — Terre acide à matière organique](SOIL-010.md) | Profil · P2 | GEO-107, GEO-108, GEO-109 |
| [SOIL-011 — Terre sur substrat calcaire](SOIL-011.md) | Profil · P2 | GEO-019, GEO-020, GEO-021 |
| [SOIL-012 — Terre minérale pauvre en organique](SOIL-012.md) | Profil · P2 | GEO-113, GEO-096 |

## Agrégats, pores et fractions grossières

| Fiche | Usage | Correspondances |
|---|---|---|
| [SOIL-013 — Microagrégats granuleux](SOIL-013.md) | Composant · P1 | GEO-110 |
| [SOIL-014 — Agrégats grumeleux](SOIL-014.md) | Composant · P0 | GEO-106, GEO-110 |
| [SOIL-015 — Mottes polyédriques](SOIL-015.md) | Composant · P1 | GEO-116 |
| [SOIL-016 — Mottes fragmentées](SOIL-016.md) | Composant · P2 | GEO-118 |
| [SOIL-017 — Matrice à pores apparents](SOIL-017.md) | Composant · P1 | GEO-110 |
| [SOIL-018 — Mélange de grains sableux](SOIL-018.md) | Composant · P2 | GEO-114, GEO-102 |
| [SOIL-019 — Gravillons anguleux enchâssés](SOIL-019.md) | Composant · P0 | GEO-091 à GEO-102 |
| [SOIL-020 — Petits galets inclus](SOIL-020.md) | Composant · P1 | GEO-077, GEO-081, GEO-090 |
| [SOIL-021 — Éclats plats de roche](SOIL-021.md) | Composant · P2 | GEO-101, GEO-096 |
| [SOIL-022 — Surface mixte à plusieurs granulométries](SOIL-022.md) | Profil · P1 | GEO-098, GEO-099, GEO-100, GEO-134 |

## États physiques de surface

| Fiche | Usage | Correspondances |
|---|---|---|
| [SOIL-023 — Terre meuble sèche](SOIL-023.md) | État paramétrique · P0 | GEO-118 |
| [SOIL-024 — Terre naturellement tassée](SOIL-024.md) | État paramétrique · P1 | GEO-117 |
| [SOIL-025 — Terre à croûte fine](SOIL-025.md) | État paramétrique · P1 | GEO-115 |
| [SOIL-026 — Croûte fragmentée](SOIL-026.md) | État paramétrique · P1 | GEO-115, GEO-116 |
| [SOIL-027 — Argile sèche fissurée](SOIL-027.md) | État paramétrique · P1 | GEO-116, GEO-133 |
| [SOIL-028 — Terre fraîche légèrement humide](SOIL-028.md) | État paramétrique · P0 | Profil source et environnement |
| [SOIL-029 — Terre humide après pluie](SOIL-029.md) | État paramétrique · P1 | NAT-10-10, NAT-10-19 |
| [SOIL-030 — Terre saturée](SOIL-030.md) | État paramétrique · P2 | NAT-10-04, NAT-10-11 |
| [SOIL-031 — Boue fine](SOIL-031.md) | État paramétrique · P1 | GEO-124, GEO-133, NAT-10-05 |
| [SOIL-032 — Boue à cailloux](SOIL-032.md) | État paramétrique · P1 | GEO-100, GEO-124 |
| [SOIL-033 — Terre en cours de séchage](SOIL-033.md) | État paramétrique · P1 | NAT-10-06, NAT-10-19 |
| [SOIL-034 — Terre gelée ou en dégel](SOIL-034.md) | État paramétrique · P2 | NAT-10-18, NAT-10-17 |

## Sols biologiques et supports végétaux

| Fiche | Usage | Correspondances |
|---|---|---|
| [SOIL-035 — Terre de prairie dense](SOIL-035.md) | Application · P0 | GEO-110, NAT-02-05, NAT-02-11 |
| [SOIL-036 — Terre de prairie fleurie](SOIL-036.md) | Application · P0 | GEO-110, NAT-02-11, NAT-05-18 |
| [SOIL-037 — Terre de clairière](SOIL-037.md) | Alias · P1 | NAT-06-06, NAT-02-11 |
| [SOIL-038 — Terre sous herbes hautes](SOIL-038.md) | Application · P1 | NAT-02-05, NAT-02-10, GEO-110 |
| [SOIL-039 — Sous-bois feuillu](SOIL-039.md) | Application · P1 | GEO-103, GEO-105, GEO-106, NAT-06-01, NAT-06-02 |
| [SOIL-040 — Sous-bois de conifères](SOIL-040.md) | Application · P1 | GEO-104, GEO-105, GEO-106, NAT-06-03, NAT-05-06, NAT-05-07 |
| [SOIL-041 — Terre à racines fines](SOIL-041.md) | Composant · P1 | GEO-110, GEO-074 |
| [SOIL-042 — Terre au collet d'arbre](SOIL-042.md) | Application · P1 | NAT-06-16, GEO-074 |
| [SOIL-043 — Terre à bois décomposé](SOIL-043.md) | Application · P1 | NAT-06-18, NAT-05-16, GEO-150 |
| [SOIL-044 — Terre à mousse discontinue](SOIL-044.md) | Alias · P1 | NAT-06-19, NAT-04-19 |

## Reliefs locaux, drainage et dépôts

| Fiche | Usage | Correspondances |
|---|---|---|
| [SOIL-045 — Terre à microdépressions](SOIL-045.md) | Profil · P0 | NAT-07-09, NAT-07-18 |
| [SOIL-046 — Terre à micro-rigoles](SOIL-046.md) | Application · P1 | GEO-123, NAT-07-15, NAT-06-14 |
| [SOIL-047 — Terre de pente érodée](SOIL-047.md) | Profil · P2 | GEO-113, GEO-128, NAT-07-03 |
| [SOIL-048 — Terre de pied de pente](SOIL-048.md) | Application · P1 | GEO-135, NAT-07-05 |
| [SOIL-049 — Terre de berge humide](SOIL-049.md) | Application · P1 | NAT-06-17, GEO-145, GEO-077, NAT-10-12 |
| [SOIL-050 — Terre à dépôt de fines](SOIL-050.md) | Profil · P2 | GEO-131, GEO-134, NAT-07-14 |
| [SOIL-051 — Petite coupe de terre](SOIL-051.md) | Profil · P2 | GEO-110, GEO-111, GEO-112, GEO-113 |
| [SOIL-052 — Terre entre affleurements](SOIL-052.md) | Profil · P2 | GEO-140, GEO-073, NAT-07-03 |

## Interfaces et raccordements

| Fiche | Usage | Correspondances |
|---|---|---|
| [SOIL-053 — Transition terre–herbe courte](SOIL-053.md) | Raccord · P0 | GEO-126, NAT-02-13, NAT-02-11 |
| [SOIL-054 — Transition terre–herbe haute](SOIL-054.md) | Raccord · P1 | GEO-126, NAT-02-05, NAT-02-10 |
| [SOIL-055 — Transition terre–gravier](SOIL-055.md) | Raccord · P1 | GEO-098, GEO-120, GEO-127 |
| [SOIL-056 — Transition terre–litière](SOIL-056.md) | Raccord · P1 | GEO-103, GEO-105, NAT-05-04, NAT-06-07 |
| [SOIL-057 — Transition terre–roche](SOIL-057.md) | Raccord · P1 | GEO-140, GEO-073, GEO-128 |
| [SOIL-058 — Transition terre sèche–humide](SOIL-058.md) | Raccord · P1 | NAT-10-04, NAT-10-19, NAT-07-18 |
| [SOIL-059 — Bord de sentier naturel](SOIL-059.md) | Alias · P1 | NAT-06-12, GEO-126, GEO-127 |
| [SOIL-060 — Raccord universel de parcelles](SOIL-060.md) | Contrat · P1 | NAT-07-20 |
