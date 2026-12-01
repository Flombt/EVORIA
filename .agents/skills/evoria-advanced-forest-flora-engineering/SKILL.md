---
name: evoria-advanced-forest-flora-engineering
description: >-
  Dans EVORIA, créer, auditer, optimiser et intégrer la flore forestière non
  arborée dans Blender et Unity 6 HDRP. Produire des vues du sujet isolé
  sur fond blanc. Consulter les fiches par taxon, modéliser les organes et
  les stades, régler les matériaux et les LOD, placer les communautés
  selon leurs habitats et les animer avec les états de l’environnement.
  Inclut mousses, hépatiques, lichens et champignons.
---

# Flore forestière avancée d’EVORIA

Appliquer le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md) au modèle, aux cartes de matière, aux états et aux exports de flore.

Choisir cette compétence quand le livrable porte sur un taxon non arboré, une colonie, un microhabitat végétal ou une collection de ces assets. Pour la composition globale des strates, partir de [végétation](../evoria-vegetation-engineering/SKILL.md). Pour une feuille, une racine ou la structure d’un arbre, partir des [arbres](../evoria-advanced-tree-ecosystem-engineering/SKILL.md). Les tâches de jardinage et les projets étrangers à EVORIA sont hors périmètre.

## Présentation sur fond blanc

- **Un sujet par image.** Montrer le taxon demandé au stade choisi. Cadrer un individu ou une unité naturelle du même taxon, comme une touffe, une colonie ou un thalle. Pour les comparaisons, garder une image par sujet au même cadrage et à la même échelle.
- **Rendu studio blanc.** Appliquer un fond blanc uni, opaque, sans texture ni horizon aux concepts, illustrations générées, vues Blender et gros plans. Cadrer la silhouette entière pour la vue d’ensemble. Écarter du cadre les arbres voisins, les autres plantes, le sol naturel, les mottes, la litière, les rochers, les cailloux, l’eau, les pots et le décor.
- **Scène studio Blender.** Créer un plan blanc mat sous la base dans chaque blockout et modèle final. Faire lire le contact par une ombre douce. Éclairer avec une grande source diffuse en trois quarts, un remplissage plus faible et un contre-jour subtil. Ajuster l’éclairage aux volumes, aux nervures et aux reflets propres au taxon. Garder le plan et les éclairages dans la scène de présentation.
- **Première vue.** Enregistrer le `.blend` sur la caméra studio de trois quarts avec l’éclairage de la scène. Rendre et inspecter un PNG haute définition de cette vue, puis rouvrir le fichier pour vérifier que le sujet, le plan blanc et la caméra sélectionnée sont prêts à l’ouverture. [Montage studio réutilisable](references/blender-pipeline.md#rendu-studio-du-sujet)
- **Ancrage.** Garder les racines, le rhizome, le collet ou les structures de fixation propres au sujet. Consigner le support et le milieu dans les données de placement. Le modèle exporté contient la géométrie du seul taxon et ses données d’animation.
- **Contrôle.** Appliquer ce format aux contrôles d’organe et de silhouette des fiches et des prompts. Traiter les indications d’habitat de ces ressources comme des données de placement. Réserver les scènes avec décor aux demandes explicites d’une vue d’habitat ou d’un test de placement. Inspecter chaque rendu studio et corriger toute présence de décor ou de taxon voisin avant livraison. [Montage studio et référence de la fougère](references/blender-pipeline.md#rendu-studio-du-sujet)

Appliquer le [standard d’aperçu Blender](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) avec `PREVIEW_VEGETATION` pour la structure et la transmission et `PREVIEW_MACRO` pour un détail isolé. Cadrer un individu ou une unité naturelle du même taxon. Garder racines, rhizome, collet ou structures de fixation visibles quand ils déterminent le stade. Consigner habitat et support dans les données de placement.

## À l’ouverture

1. Lire le jalon actif, relever l’éditeur et les packages résolus puis repérer les propriétaires des données utiles. Adapter la solution au périmètre demandé. [Dépôt, versions et interfaces](references/project-integration.md)
2. Identifier le taxon ou la communauté, le stade et le cadrage, et préciser la sortie attendue (étude, asset, série, audit ou placement). Pour un taxon, utiliser la recherche ciblée de l’index, ouvrir sa fiche et prendre le guide de construction indiqué. [Index](references/catalog-index.md)
3. Fixer les caractères indispensables, le support réel et les observations à acquérir. Conserver le rang et la clé catalogue. Enregistrer les sources au niveau du caractère, les données manquantes et les choix artistiques. Une référence synthétique sert de concept. [Provenance et observations](references/botanical-evidence.md)
4. Produire dans l’ordre silhouette métrique, architecture, organes, variantes, surfaces, réduction. Partager les organes réutilisables d’un même taxon et contrôler base, pivots, échelle et attaches à chaque passage. [Anatomie et états](references/anatomy-phenology.md) · [Blender et export](references/blender-pipeline.md)
5. Contrôler les nouvelles vues et leur échelle avec le sujet isolé sur fond blanc. Pour un essai d’habitat demandé, utiliser le laboratoire approprié. Rapporter version, état des mesures et captures réelles. Distinguer un protocole prêt à exécuter d’un résultat obtenu. [Critères](references/validation.md)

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

Pour ancrer et animer un taxon de flore dans un corps d’eau, ouvrir l’[interface WAT correspondante](../evoria-advanced-waterways-engineering/references/index.md#08-aquatic-flora). La fiche botanique porte le modèle, ses matériaux et son habitat.

La flore fournit formes, profils, ancrages, LOD et réponse locale des organes. Le terrain fournit les surfaces et les masques. La météo et les fluides fournissent les champs et leur horloge. Les arbres fournissent la géométrie et les attaches qui bougent. La caméra et la lumière définissent les conditions d’observation. Le laboratoire peut injecter des valeurs de test identifiées lorsqu’un fournisseur manque.

- Une fougère fertile demande sa fiche, les frondes et le cas laboratoire FL-02. Une laîche de berge demande le taxon, la disposition des épis sexués et le profil hydrique.
- Pour des nénuphars, charger les profils de profondeur et de courant avant le placement. Pour une mousse immergée, identifier la fontinale si c’est le taxon demandé et transmettre le courant au graphe ancré.
- Pour une ronce issue du catalogue, conserver la représentation d’agrégat jusqu’à la détermination d’un microtaxon. La fiche reste accessible sous la clé d’origine.
- Pour vérifier l’ensemble de l’atlas, lancer le validateur local depuis la racine du dépôt. Pour choisir un taxon, utiliser la recherche et charger une seule fiche.

```powershell
python .agents/skills/evoria-advanced-forest-flora-engineering/scripts/flora_catalog.py validate
```
