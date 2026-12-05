---
id: GEO-085
category: 06-river-stones
priority: P1
---

# GEO-085 — Gros caillou de torrent

**EN** Coarse torrent cobble (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Axes irréguliers, arrondi partiel.
- **Usage** Amont et rapides.
- **Parent, composants ou comparateurs** GEO-001/GEO-037 ou parent source en amont et GEO-086.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-086 Bloc de rivière émoussé](../../06-river-stones/GEO-086-rounded-river-boulder/README.md)

## Diagnostic et échelle

Grossier claste torrentiel peu à moyennement émoussé selon témoin. Fracture et usure peuvent coexister. La taille n’encode pas seule la puissance du torrent.

- **Échelle de production** a,b,c cibles 260 × 185 × 120 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer cobbles de lit à repère USGS, macro d’une arête et grandeur de l’appui dans matrice.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Combiner pans de choc et usure partielle, garder un creux taillé et plusieurs axes distincts. Former une base d’appui inclinable.
- **PBR, UV et bake** Bake contraste de peau, quartz résiduel et arêtes fraîches si présentes. Échelle UV identique à la roche mère.
- **Variantes** Plus fraîche, plus émoussée et appui partiellement enfoui dans gravier.

## Implantation, états et rendu Unity

- **Placement** Placer en amont et rapides associés à source de claste, distinguer zones mobilisables et amas d’appui par profil. Données de courant environnementales.
- **Représentation et collisions** Petit collider seulement si obstacle de trajet et taille utile, sinon proxy du lit. Mesurer ombre/densité au premier plan.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Contrôler contact et ne pas plaquer cette classe en grille dans tout le torrent. Comparer à GEO-077 et GEO-086.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-35](../../../validation/scenarios.md#rg-35), [RG-36](../../../validation/scenarios.md#rg-36). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)

Pour engager cette production, utiliser le [prompt de GEO-085](PROMPT.md).
