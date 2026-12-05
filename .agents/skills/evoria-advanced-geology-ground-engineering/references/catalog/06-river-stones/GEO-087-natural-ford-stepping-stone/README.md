---
id: GEO-087
category: 06-river-stones
priority: P1
---

# GEO-087 — Pierre de gué

**EN** Natural ford stepping stone (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Sommet naturellement praticable, base stable.
- **Usage** Traversée naturelle.
- **Parent, composants ou comparateurs** GEO-067 ou GEO-086, converti en traversée test.
- **Fiches liées** [GEO-067 Bloc tabulaire](../../05-forest-boulders/GEO-067-tabular-block/README.md) · [GEO-086 Bloc de rivière émoussé](../../06-river-stones/GEO-086-rounded-river-boulder/README.md)

## Diagnostic et échelle

Pan supérieur naturellement assez continu pour un appui crédible. La stabilité dépend du lit et de la configuration. Traversée qualifiée avec le contrôleur réel.

- **Échelle de production** a,b,c cibles 0,62 × 0,43 × 0,22 m, hauteur émergée selon niveau. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre un gué analogue et des photos de pose montrant différence hauteur d’eau–sommet et ruptures des bords.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire sommet en pente faible irrégulière, base de deux appuis et faces usées. Éviter tablier artificiel et pierre de même taille partout.
- **PBR, UV et bake** Retopo les surfaces jouables et garder normal fine distincte. Paramétrer état mouillé selon immersion sans modifier la géométrie de marche.
- **Variantes** Trajet à deux ou trois pierres asymétriques lors du test, assets distincts.

## Implantation, états et rendu Unity

- **Placement** Position et pas validés en contexte avec hydro et caméra. Prévoir retour de trajet avant et après variation de niveau, avec marge de sécurité du jeu.
- **Représentation et collisions** Collider de marche simplifié avec test pentes, petit seuil de marche et absence de collision flottante. Comparer stats Player.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter bord raide invisible ou capsule bloquée. Vérifier montée, mouvement latéral et sortie de l’eau.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-36](../../../validation/scenarios.md#rg-36), [RG-38](../../../validation/scenarios.md#rg-38). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-087](PROMPT.md).
