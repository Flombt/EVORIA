---
name: evoria-advanced-forest-flora-engineering
description: >-
  Dans EVORIA, créer, auditer, optimiser et intégrer la flore forestière non
  arborée dans Blender et Unity 6 HDRP. Préparer l’aperçu Blender du sujet
  isolé. Consulter les fiches par taxon, modéliser les organes et
  les stades, régler les matériaux et les LOD, placer les communautés
  selon leurs habitats et les animer avec les états de l’environnement.
  Inclut mousses, hépatiques, lichens et champignons.
---

# Flore forestière avancée d’EVORIA

Appliquer le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` du taxon, ses matériaux, l’animation utile et ses données d’ancrage, d’habitat et de variante. Consulter les planches et fiches existantes. Réserver la nouvelle planche, l’export et l’intégration Unity aux demandes qui les prévoient.

Choisir cette compétence quand le livrable porte sur un taxon non arboré, une colonie, un microhabitat végétal ou une collection de ces assets. Pour la composition globale des strates, partir de [végétation](../evoria-vegetation-engineering/SKILL.md). Pour une feuille, une racine ou la structure d’un arbre, partir des [arbres](../evoria-advanced-tree-ecosystem-engineering/SKILL.md). Les tâches de jardinage et les projets étrangers à EVORIA sont hors périmètre.

Pour la production Blender, suivre la ligne **Flore** du [coordinateur professionnel](../evoria-blender-professional-toolkit/SKILL.md#selon-le-sujet) pour instancing par organe, transmission et animation à l’attache.

Pour les méthodes ciblées, choisir [herbes et couverture](../evoria-grass-ground-cover/SKILL.md), [fructifications fongiques](../evoria-fungal-ecosystem/SKILL.md) ou [colonies de mousse, hépatiques et lichens](../evoria-moss-lichen-microflora/SKILL.md). Conserver la fiche de flore pour le taxon et ses données sources.

Si la sortie demandée comprend le substrat du microhabitat, appliquer [Soil Microstructure First V2](../evoria-advanced-soil-earth-engineering/SKILL.md). Qualifier la terre en macro à nu et asseoir les attaches du modèle sur le relief évalué. [contrat de contact](../evoria-advanced-soil-earth-engineering/references/vegetation-contact-and-transitions.md).

## Aperçu du sujet

Appliquer le [standard d’aperçu Blender](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) avec `PREVIEW_VEGETATION` pour la structure et la transmission et `PREVIEW_MACRO` pour un détail isolé. Cadrer un individu ou une unité naturelle du même taxon. Garder racines, rhizome, collet ou structures de fixation visibles quand ils déterminent le stade. Consigner habitat et support dans les données de placement. [Revue des organes dans Blender](references/blender-pipeline.md#aperçu-du-sujet)

Pour les concepts illustrés du catalogue, conserver le sujet seul à la même échelle entre variantes. Les vues d’habitat et les preuves Unity relèvent des essais de placement demandés.

## À l’ouverture

1. Lire le jalon actif et repérer les propriétaires des données utiles. Relever l’éditeur et les packages résolus si l’intervention touche Unity. Adapter la solution au périmètre demandé. [Dépôt, versions et interfaces](references/project-integration.md)
2. Identifier le taxon ou la communauté, le stade et le cadrage, et préciser la sortie attendue (étude, asset, série, audit ou placement). Pour un taxon, utiliser la recherche ciblée de l’index, ouvrir sa fiche et prendre le guide de construction indiqué. [Index](references/catalog-index.md)
3. Fixer les caractères indispensables, le support réel et les observations à acquérir. Conserver le rang et la clé catalogue. Renseigner dans le `.blend` les sources, mesures et choix utiles à l’identification ou à la reprise. Une référence synthétique sert de concept. [Provenance et observations](references/botanical-evidence.md)
4. Produire dans l’ordre silhouette métrique, architecture, organes, variantes, surfaces, réduction. Partager les organes réutilisables d’un même taxon et contrôler base, pivots, échelle et attaches à chaque passage. [Anatomie et états](references/anatomy-phenology.md) · [Blender et export](references/blender-pipeline.md)
5. Contrôler le sujet isolé sous plusieurs angles dans la vue 3D. Pour un essai d’habitat demandé, utiliser le laboratoire approprié. Indiquer brièvement les contrôles exécutés et les limites utiles. Distinguer un protocole prêt à exécuter d’un résultat obtenu. [Critères](references/validation.md)

## Ouvrir uniquement la référence qui répond à la demande

| Travail demandé | Références à ouvrir |
|---|---|
| Taxon, silhouette, organe ou variante | [Index ciblé](references/catalog-index.md), fiche obtenue, construction indiquée par la fiche |
| Détermination, homonyme, saison ou planche photo | [Provenance](references/botanical-evidence.md), [anatomie et états](references/anatomy-phenology.md) si besoin |
| Courbes, Geometry Nodes, bpy, topologie, UV ou bake | [Pipeline Blender](references/blender-pipeline.md) et fiche |
| Transmission, PBR, pluie ou surface submergée | [Matériaux et optique](references/materials.md), puis [réactions](references/environment-response.md) si la surface évolue |
| Population, berge, clairière, ancrage ou hôte | [Placement et communautés](references/placement.md) et fiches des taxons retenus |
| Vent, contact, eau, gel ou saisons | [Réactions](references/environment-response.md), [interfaces](references/project-integration.md) et fiche |
| Prefab, importeur, registre ou outil d’éditeur | [Intégration Unity](references/unity-delivery.md) et [contrat de profil](assets/species-profile.schema.json) |
| Densité, ombres, mémoire, aliasing ou LOD | [Mesures et budgets](references/performance.md), puis les scénarios concernés |
| Revue d’asset ou contrôle des fiches | [Validation](references/validation.md) et scénarios du [laboratoire](references/laboratory-scenarios.md) selon le défaut |

## Frontières de responsabilité

Pour ancrer et animer un taxon de flore dans un corps d’eau, ouvrir l’[guide des interfaces WAT avec la flore aquatique](../evoria-advanced-waterways-engineering/references/ecology/aquatic-interfaces.md). La fiche botanique porte le modèle, ses matériaux et son habitat.

La flore fournit formes, profils, ancrages, LOD et réponse locale des organes. Le terrain fournit les surfaces et les masques. La météo et les fluides fournissent les champs et leur horloge. Les arbres fournissent la géométrie et les attaches qui bougent. La caméra et la lumière définissent les conditions d’observation. Le laboratoire peut injecter des valeurs de test identifiées lorsqu’un fournisseur manque.

- Une fougère fertile demande sa fiche et l’examen des frondes. Pour un essai d’habitat demandé, utiliser le cas FL-02. Une laîche de berge demande le taxon, la disposition des épis sexués et le profil hydrique.
- Pour des nénuphars, charger les profils de profondeur et de courant avant le placement. Pour une mousse immergée, identifier la fontinale si c’est le taxon demandé et transmettre le courant au graphe ancré.
- Pour une ronce issue du catalogue, conserver la représentation d’agrégat jusqu’à la détermination d’un microtaxon. La fiche reste accessible sous la clé d’origine.
- Pour vérifier l’ensemble de l’atlas, lancer le validateur local depuis la racine du dépôt. Pour choisir un taxon, utiliser la recherche et charger une seule fiche.

```powershell
python .agents/skills/evoria-advanced-forest-flora-engineering/scripts/flora_catalog.py validate
```
