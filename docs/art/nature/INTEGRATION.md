# Intégration des Skills Nature

Le pack `EVORIA_SKILLS_NATURE` a été traité dans l’ordre de son `INDEX.md`. Ses 246 clés NAT restent des entrées de conception. Les statuts ci-dessous portent sur les documents de compétence.

Pour reprendre, partir de la première ligne « À traiter ». Les lignes « Vérifié » ont leur catalogue, les paires README et PROMPT et un front matter validé. Après la dernière ligne, vérifier les renvois entre compétences et la découverte par [l’index du dépôt](../../SKILLS_INDEX.md).

| Ordre | Compétence | Entrées attendues | État | Reprise et vérification |
|---|---|---:|---|---|
| 01 | [evoria-deadwood-engineering](../../../.agents/skills/evoria-deadwood-engineering/SKILL.md) | 22 | Vérifié | 22 paires. Bois et photos des arbres V2 réutilisés. Variante `TREE_OAK_DEAD_01` historique conservée. |
| 02 | [evoria-grass-ground-cover](../../../.agents/skills/evoria-grass-ground-cover/SKILL.md) | 20 | Vérifié | 20 paires et 12 liens botaniques. Blocages de canche et de brachypode localisés dans `Sorties/`. |
| 03 | [evoria-fungal-ecosystem](../../../.agents/skills/evoria-fungal-ecosystem/SKILL.md) | 18 | Vérifié | 18 paires et 6 liens mycologiques. Blocage jeune et adulte du cèpe référencé. |
| 04 | [evoria-moss-lichen-microflora](../../../.agents/skills/evoria-moss-lichen-microflora/SKILL.md) | 20 | Vérifié | 20 paires et 16 liens historiques. Ressources et méthodes flore, arbres et WAT raccordées. |
| 05 | [evoria-forest-micro-details](../../../.agents/skills/evoria-forest-micro-details/SKILL.md) | 24 | Vérifié | 24 paires. Organes, modules de litière et accessoires des arbres conservés. Interfaces d’effets reliées aux propriétaires. |
| 06 | [evoria-forest-ground-assembly](../../../.agents/skills/evoria-forest-ground-assembly/SKILL.md) | 20 | Vérifié | 20 paires et l’ensemble des 26 GEO-103 à GEO-128 pointés. Études de sentiers locales référencées. |
| 07 | [evoria-terrain-erosion](../../../.agents/skills/evoria-terrain-erosion/SKILL.md) | 20 | Vérifié | 20 paires et 8 renvois GEO-139 à GEO-146. Échelles hypothétiques du pack et du jalon distinguées. |
| 08 | [evoria-wind-vegetation-physics](../../../.agents/skills/evoria-wind-vegetation-physics/SKILL.md) | 20 | Vérifié | 20 paires. Champ météo, courant WAT, rigs existants et diagnostic des passes réutilisés. |
| 09 | [evoria-seasonal-vegetation](../../../.agents/skills/evoria-seasonal-vegetation/SKILL.md) | 20 | Vérifié | 20 paires. États des arbres et de la flore, horloge d’autorité et réponse de surface distingués. |
| 10 | [evoria-environmental-surface-interactions](../../../.agents/skills/evoria-environmental-surface-interactions/SKILL.md) | 20 | Vérifié | 20 paires. Contrats SurfaceState, eau, stock de neige et réponse optique du projet raccordés. |
| 11 | [evoria-biome-architecture](../../../.agents/skills/evoria-biome-architecture/SKILL.md) | 20 | Vérifié | 20 paires. Huit zones de continuité GEO/flore raccordées. Épicéa, arolle et pin à crochets conservés comme candidats. |
| 12 | [evoria-ecological-placement-intelligence](../../../.agents/skills/evoria-ecological-placement-intelligence/SKILL.md) | 22 | Vérifié | 22 paires. Contrats arbres, GEO, flore et WAT réutilisés. Rejeu, manque et mise à jour locale spécifiés. |

## Vérification d’ensemble

Contrôles du 2 décembre 2026, centrés sur les compétences et leurs catalogues.

### Présence et découverte

Les 12 dossiers portent un `SKILL.md` et leurs métadonnées d’interface générées avec `skill-creator`. Le serveur local Codex a retrouvé les 12 compétences activées à la racine du dépôt et depuis `Assets/_Project/`.

### Couverture des catalogues

Les 246 clés NAT de l’index source figurent chacune dans un catalogue et mènent à une paire README et PROMPT distincte. Les types des entrées distinguent modèles, variantes, assemblages, états, règles et interfaces. Chaque paire porte les décisions de production et le contrôle propre à l’entrée.

### Références et réemploi

Les liens relatifs et leurs ancres se résolvent. Les 68 correspondances historiques citées par les cahiers des charges pointent vers leurs fiches de flore et de géologie. Les autres renvois référencent notamment les sources éditables, les planches et crédits existants, les composants d’arbres, les ports WAT et les méthodes publiques déjà installées. Les clés NAT gardent le statut de candidats de conception.

### Compatibilité des compétences

Les validateurs en lecture des catalogues historiques de flore, GEO et WAT ont confirmé leurs 152 références respectives. Le vérificateur des arbres a validé 21 fiches et le routage de 51 identifiants du registre. L’index du dépôt et les renvois des compétences généralistes distinguent l’identité de chaque asset, sa fabrication, les profils d’usage et les contrats de systèmes. Le socle Nature relie le mode `MODEL_ONLY`, le PBR, l’éclairage dynamique indépendant et la prévisualisation automatique Blender.

## Empreintes des cahiers des charges

Fichiers à retrouver dans le pack source remis par le propriétaire du projet. Empreintes SHA-256 des fichiers lus.

- `01_deadwood-engineering/README.md` · `5d5f04ca22a6c69fa0de529e56d0369ccee8fc9585c8ac34959293b35ff1c5df`
- `02_grass-ground-cover/README.md` · `e658e3dd0e4870d8d4c596c08475da976186a9fa50176d90cd42e9f13c9166df`
- `03_fungal-ecosystem/README.md` · `69f476f95c32ad3d63863f9faddf7272403459afea6294c990b5613ab0593a44`
- `04_moss-lichen-microflora/README.md` · `5ffbf5ddcd02f991df14f3ad0e5b2b0e20455f1743b6b57eee60b595a44116c0`
- `05_forest-micro-details/README.md` · `ee4b1c3e7a59018657517ddbc5f9856c1ed178eca62ccbaf820e88e474724a53`
- `06_forest-ground-assembly/README.md` · `0e061f501da6072684cf97f0aede79eaae7f667d9ee3aa8dd1dec61f01ab797f`
- `07_terrain-erosion/README.md` · `cc7f4f317c30098698305d44b9655e37ebd34f21a72b8a0e33810c81c1ee9eba`
- `08_wind-vegetation-physics/README.md` · `62929bb9c248d0a4981148e59eef27a8b053c7a0db3c674c7179f87e8fa5ab77`
- `09_seasonal-vegetation/README.md` · `621caf014560bf551f5e457effb2497ab98efcf8376b50ab263187dfbe5e5cea`
- `10_environmental-surface-interactions/README.md` · `e15bdb4ea9718d095701803e2e0fb60e7b3ee56325063931bcdb3b4515fa9cc0`
- `11_biome-architecture/README.md` · `71349f0871215455b830a557b6b23825651e681aa407d89581021415a1c4c668`
- `12_ecological-placement-intelligence/README.md` · `f1993ae9f9d54b8b077eef8a91f444ccd1510ab9debcbd66061315eb0e7d286d`
