---
name: evoria-advanced-forest-flora-engineering
description: >-
  Dans EVORIA, créer, auditer, optimiser et intégrer la flore forestière non
  arborée dans Blender et Unity 6 HDRP. Consulter les fiches par taxon,
  modéliser les organes et les stades, régler les matériaux et les LOD,
  placer les communautés selon leurs habitats et les animer avec les états
  de l’environnement. Inclut mousses, hépatiques, lichens et champignons.
---

# Flore forestière avancée d’EVORIA

Choisir cette compétence quand le livrable porte sur un taxon non arboré, une colonie, un microhabitat végétal ou une collection de ces assets. Pour la composition globale des strates, partir de végétation (`evoria-vegetation-engineering` dans le projet EVORIA). Pour une feuille, une racine ou la structure d’un arbre, partir des arbres (`evoria-advanced-tree-ecosystem-engineering` dans le projet EVORIA). Les tâches de jardinage et les projets étrangers à EVORIA sont hors périmètre.

## À l’ouverture

1. Repérer la racine de travail. Depuis le dossier de partage, utiliser les fiches, les exemples et les outils fournis pour la planche, le blockout et la revue Blender. Placer les nouvelles études dans un dossier séparé, par exemple sous `Sorties/`. Pour une intervention Unity, ouvrir la copie complète du projet EVORIA, lire le jalon et relever l’éditeur et les packages résolus. [Dépôt, versions et interfaces](references/project-integration.md)
2. Identifier le taxon ou la communauté, le stade et le cadrage, et préciser la sortie attendue (étude, asset, série, audit ou placement). Pour un taxon, utiliser la recherche ciblée de l’index, ouvrir sa fiche et prendre le guide de construction indiqué. [Index](references/catalog-index.md)
3. Fixer les caractères indispensables, le support réel et les observations à acquérir. Conserver le rang et la clé catalogue. Enregistrer les sources au niveau du caractère, les données manquantes et les choix artistiques. Une référence synthétique sert de concept. [Provenance et observations](references/botanical-evidence.md)
4. Produire dans l’ordre silhouette métrique, architecture, organes, variantes, surfaces, réduction. Partager les organes réutilisables d’un même taxon et contrôler base, pivots, échelle et attaches à chaque passage. [Anatomie et états](references/anatomy-phenology.md) · [Blender et export](references/blender-pipeline.md)
5. Pour une intégration ou un audit, tester les vues et l’échelle demandées dans le laboratoire approprié. Rapporter version, état des mesures et captures réelles. Distinguer un protocole prêt à exécuter d’un résultat obtenu. [Critères](references/validation.md)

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

La flore fournit formes, profils, ancrages, LOD et réponse locale des organes. Le terrain fournit les surfaces et les masques. La météo et les fluides fournissent les champs et leur horloge. Les arbres fournissent la géométrie et les attaches qui bougent. La caméra et la lumière définissent les conditions d’observation. Le laboratoire peut injecter des valeurs de test identifiées lorsqu’un fournisseur manque.

- Une fougère fertile demande sa fiche, les frondes et le cas laboratoire FL-02. Une laîche de berge demande le taxon, la disposition des épis sexués et le profil hydrique.
- Pour des nénuphars, charger les profils de profondeur et de courant avant le placement. Pour une mousse immergée, identifier la fontinale si c’est le taxon demandé et transmettre le courant au graphe ancré.
- Pour une ronce issue du catalogue, conserver la représentation d’agrégat jusqu’à la détermination d’un microtaxon. La fiche reste accessible sous la clé d’origine.
- Pour vérifier l’ensemble de l’atlas, lancer le validateur local depuis la racine du dossier ouvert. Pour choisir un taxon, utiliser la recherche et charger une seule fiche.

```powershell
python .agents/skills/evoria-advanced-forest-flora-engineering/scripts/flora_catalog.py validate
```
