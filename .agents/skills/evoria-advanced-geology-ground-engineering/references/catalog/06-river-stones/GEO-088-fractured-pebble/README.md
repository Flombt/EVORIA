---
id: GEO-088
category: 06-river-stones
priority: P2
---

# GEO-088 — Galet fracturé

**EN** Fractured pebble (alias de production). **Type** mesh/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Face fraîche et surface arrondie ancienne.
- **Usage** Berge, transport et rupture plausibles.
- **Parent, composants ou comparateurs** Claste GEO-078 ou GEO-079, parent GEO-001 ou GEO-045.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-045 Quartzite](../../03-metamorphic/GEO-045-quartzite/README.md) · [GEO-078 Galet moyen aplati](../../06-river-stones/GEO-078-medium-flattened-pebble/README.md) · [GEO-079 Galet ovoïde](../../06-river-stones/GEO-079-ovoid-pebble/README.md)

## Diagnostic et échelle

Ancienne peau arrondie visible à côté d’une cassure fraîche. Le type de cassure dépend du parent. L’état frais ne date pas la rupture à lui seul.

- **Échelle de production** a,b,c cibles 72 × 49 × 31 mm, éclat cible 1–3 cm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher le même galet sur deux faces, et si possible le fragment associé. Noter contraste sec et réglet.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Générer le galet usé d’abord, scinder au volume par onde ou plan selon parent. Préserver les éclats de contour et patine antérieure.
- **PBR, UV et bake** Bake les deux états et garder matériau cohérent. La fracture douce et la forte rugosité des micro-arêtes restent mesurées.
- **Variantes** Cassure ouverte, fragment résiduel et côté déjà légèrement usé.

## Implantation, états et rendu Unity

- **Placement** Rive où le contexte de transport et rupture est plausible. Distribution rare et support de matrice réutilisé.
- **Représentation et collisions** Petit mesh instance/patch. Aucun collider propre, LOD garde angle de rupture si visible.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier la frontière entre peau et cassure et comparer à GEO-069 en appliquant la bonne échelle.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-05](../../../validation/scenarios.md#rg-05), [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10), [RG-24](../../../validation/scenarios.md#rg-24). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Spécimen de plage pour la forme du claste et sa matière. Sélectionner des témoins fluviaux distincts pour le placement. Réemploi à vérifier. [Open University — Carbis Bay Pebble](../../../sources.md#ou-pebble)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)

Pour engager cette production, utiliser le [prompt de GEO-088](PROMPT.md).
