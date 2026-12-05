---
id: GEO-096
category: 07-gravel
priority: P2
---

# GEO-096 — Gravier anguleux local

**EN** Local angular gravel (alias de production). **Type** granulat/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Fragments à faces de rupture, même lithologie.
- **Usage** Pied d'affleurement.
- **Parent, composants ou comparateurs** Parent de l’affleurement GEO-001/GEO-139 ou équivalent.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md)

## Diagnostic et échelle

Éclats anguleux dérivés d’une même source par rupture. Les fragments peuvent conserver des pans structuraux et des surfaces plus fraîches dans le dépôt.

- **Échelle de production** b cible 5–40 mm selon coupe et histogramme. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photographier roche mère et tas correspondant dans le même éclairage, puis mesurer des fragments sur réglet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Scinder petits volumes par les plans du parent. Réutiliser une famille de géométries d’éclat et une variation de pointe qui ne s’aligne pas universellement.
- **PBR, UV et bake** Même grain minéral que l’hôte. Distinguer quelques arêtes fraîches et mats du pan. Masques UV de côté sans étirement.
- **Variantes** Éclats fines, prismes de rupture et pièces plus trapues conformes au parent.

## Implantation, états et rendu Unity

- **Placement** Pied d’affleurement et baisse de densité en s’éloignant du point source, suivant topographie. Choisir enfoncement en matrice locale.
- **Représentation et collisions** Patch ou quelques instances, pas de collision individuelle. Mesurer rendu proche des arêtes et aliasing.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Opposer aux coins arrondis GEO-097 et vérifier correspondance lithologique visuelle et coupe.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-12](../../../validation/scenarios.md#rg-12), [RG-15](../../../validation/scenarios.md#rg-15), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)

Pour engager cette production, utiliser le [prompt de GEO-096](PROMPT.md).
