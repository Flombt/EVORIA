---
id: GEO-007
category: 01-igneous
priority: P3
---

# GEO-007 — Tonalite

**EN** Tonalite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Texture grenue claire à minéraux foncés, quartz et plagioclases.
- **Usage** Massif plutonique alternatif.
- **Parent, composants ou comparateurs** Plutonique à quartz et plagioclase, pauvre en feldspath alcalin selon niveau de classification.

## Diagnostic et échelle

La tonalite se reconnaît dans un ensemble quartz-plagioclase avec feldspath alcalin très minoritaire et phases mafiques éventuelles. La distinction avec granodiorite repose sur le mode.

- **Échelle de production** Témoin 0,22 × 0,16 × 0,10 m, faces 2–6 mm par grain cible. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Associer une fiche BGS et un échantillon nommé avec surface fraîche, puis comparer à S339 15 comme contrôle voisin.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Faire une mosaïque claire à plagioclases et ports sombres en groupes clairsemés. Choisir quelques plages de quartz sans clivage qui se poursuivent d’une face à l’autre.
- **PBR, UV et bake** Plagioclase légèrement mat et quartz vitreux distinct. Réserver les motifs d’orthose rose à l’échantillon qui les atteste.
- **Variantes** Face fraîche grise ou crème selon spécimen, liseré d’altération fin et irrégulier.

## Implantation, états et rendu Unity

- **Placement** Afficher comme lithologie propre. Un mélange avec granite requiert une limite de corps ou une provenance de clastes.
- **Représentation et collisions** Témoin collision désactivée et matériau à échelle partagée. Contrôler compression de la petite fraction sombre.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `alternate` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `alternate` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser d’étiqueter une photo de plutonite grise à la seule couleur. Comparer les phases à GEO-004.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Échantillon et lame de comparaison. S339 19 est indexée dans la collection OU. Réemploi des médias à vérifier. [Open University — S339 15 Granodiorite](../../../sources.md#ou-granodiorite)

Pour engager cette production, utiliser le [prompt de GEO-007](PROMPT.md).
