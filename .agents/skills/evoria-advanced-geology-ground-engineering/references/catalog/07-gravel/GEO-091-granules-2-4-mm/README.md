---
id: GEO-091
category: 07-gravel
priority: P2
---

# GEO-091 — Granules 2–4 mm

**EN** Granules 2–4 mm (alias de production). **Type** granulat/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Petits grains individualisés près de la caméra.
- **Usage** Matériau de sentier ou berge.
- **Parent, composants ou comparateurs** Grains de GEO-001/GEO-051 ou parent local.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md)

## Diagnostic et échelle

Granules, fraction de diamètre nominal Wentworth. Rondeur et minéralogie indépendantes. Échantillonner le tri, la matrice et les clastes qui émergent.

- **Échelle de production** Classe Wentworth 2–<4 mm, patch comparatif 0,40 × 0,40 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre réglet millimétrique en macro zénithale et rasante, tamis ou histogramme du lot si disponible.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Utiliser une distribution bornée et un champ de densité. Générer peu de grains sur la bordure pour le rendu macro, baker la majorité à hauteur physique.
- **PBR, UV et bake** Normal et height à échelle mesurée. Garder petites valeurs de relief stables aux mips. Différencier vide et grain par clarté graduelle.
- **Variantes** Fin bien trié et granules mêlés de fines pour comparaison de densité.

## Implantation, états et rendu Unity

- **Placement** Sentier ou berge avec dépôt approprié, accumuler dans quelques poches par masques de terrain.
- **Représentation et collisions** Terrain Layer/patch à hauteur faible, groupe instancié facultatif en macro. Aucun collider par grain. Mesurer stabilité et détail.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vue avec règle, vérifier axe b et partition avec GEO-092. Refuser microgalets de taille œuf, scintillement et bruit d’ombre.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)

Pour engager cette production, utiliser le [prompt de GEO-091](PROMPT.md).
