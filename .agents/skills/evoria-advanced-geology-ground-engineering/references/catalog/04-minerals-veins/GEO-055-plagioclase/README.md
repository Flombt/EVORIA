---
id: GEO-055
category: 04-minerals-veins
priority: P2
---

# GEO-055 — Plagioclase

**EN** Plagioclase (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Cristaux clairs et clivages, stries éventuelles.
- **Usage** Dans roches magmatiques compatibles.
- **Parent, composants ou comparateurs** Phase GEO-004 GEO-005 GEO-006 GEO-007 et GEO-047.
- **Fiches liées** [GEO-004 Granodiorite](../../01-igneous/GEO-004-granodiorite/README.md) · [GEO-005 Diorite](../../01-igneous/GEO-005-diorite/README.md) · [GEO-006 Gabbro](../../01-igneous/GEO-006-gabbro/README.md) · [GEO-007 Tonalite](../../01-igneous/GEO-007-tonalite/README.md) · [GEO-047 Amphibolite](../../03-metamorphic/GEO-047-amphibolite/README.md)

## Diagnostic et échelle

Série de feldspaths sodico-calciques. Macles et stries sont utiles quand observables, la fiche albite ne représente qu’un membre. Deux familles de clivage sur échantillons adaptés.

- **Échelle de production** Domaine cible 2–22 mm pour témoin plutonique, 0,05 m pour la planche. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Montrer albite légendée et un plagioclase de roche à l’échelle. Distinguer traits visibles en lame polarisée et lumière naturelle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Générer domaines clairs à bords interrompus, alignés en lattes seulement si hôte approprié. Sculpter rares gradins de clivage.
- **PBR, UV et bake** Valeur du plagioclase réglée par roche parent. Ajouter stries seulement sur certaines faces et bon espace UV, éviter moiré au mip.
- **Variantes** Témoins de contexte plutonique et volcanique, jamais simple rééchelle.

## Implantation, états et rendu Unity

- **Placement** Intégrer dans la matière parent. Les fragments restent liés au site et à la matrice où ils se sont formés.
- **Représentation et collisions** Masque de phase dans matériau, aucune entité ou collision autonome. Comparer densité de lattes entre familles.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier répartition et axes sans colorer le feldspath alcalin à l’identique. Contraste avec GEO-054.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-11](../../../validation/scenarios.md#rg-11). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Extrémité sodique des plagioclases, exemple de texture, clivage et macles. © Mineral Data Publishing. [Handbook of Mineralogy — Albite](../../../sources.md#min-albite)
- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Échantillon et lame de comparaison. S339 19 est indexée dans la collection OU. Réemploi des médias à vérifier. [Open University — S339 15 Granodiorite](../../../sources.md#ou-granodiorite)

Pour engager cette production, utiliser le [prompt de GEO-055](PROMPT.md).
