---
id: GEO-011
category: 01-igneous
priority: P3
---

# GEO-011 — Basalte vacuolaire

**EN** Vesicular basalt (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Cavités issues de bulles, tailles et distribution irrégulières.
- **Usage** Coulée volcanique compatible.
- **Parent, composants ou comparateurs** Basalte à vésicules, GEO-010.
- **Fiches liées** [GEO-010 Basalte compact](../../01-igneous/GEO-010-compact-basalt/README.md)

## Diagnostic et échelle

Les vésicules enregistrent les bulles de gaz de la lave. Elles varient selon le faciès et peuvent être étirées ou remplies secondairement. Conserver une matrice cohérente entre cavités.

- **Échelle de production** Témoin 0,26 × 0,18 × 0,13 m, ouvertures 2–22 mm à confirmer sur photo. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer OU basalt et le catalogue USGS de laves vacuolaires. Chercher tranche, bord et photo au réglet des cavités du témoin choisi.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Soustraire des volumes irréguliers regroupés par domaine de porosité. Ouvrir sur des faces distinctes, conserver lèvres inégales, fond et parois internes. Contrôler épaisseur de matière résiduelle.
- **PBR, UV et bake** Les ouvertures qui prennent la lumière restent géométriques. Bake les plus petits pores et un masque de dépôt interne séparé. Éviter l’AO pleine noire.
- **Variantes** Gradient de vésicules, bande moins poreuse et version avec remplissage documenté.

## Implantation, états et rendu Unity

- **Placement** Réserver à la portion vacuolaire d’une coulée. Eau d’un creux seulement si une forme le retient et si l’environnement est actif.
- **Représentation et collisions** LOD garde les ouvertures de silhouette. Collider enveloppe les cavités trop petites pour la capsule. Contrôler coût de la découpe et des ombres.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `preferred` · mafic-intrusion = `alternate` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer porosité et volume à GEO-017/018. Regarder les lèvres et la lisibilité des fonds sous lumière rase.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Collection de témoins basaltiques, dont S339 01. Lire la notice de l’échantillon choisi avant de transférer texture ou minéraux. Réemploi des médias à vérifier. [Open University — S339 01 Basalt et collection OU](../../../sources.md#ou-basalt)
- Banque d’observations géologiques. Chercher plan large, détail et spécimen identifié. Domaine public indiqué sauf mention contraire, confirmer le crédit du fichier. [USGS — Multimedia Gallery](../../../sources.md#usgs-gallery)
- Ponce, scorie et vésicules, galerie légendée. Vérifier qui a produit chaque photo et son droit. [NPS — Pyroclasts and Pyroclastic Rocks](../../../sources.md#nps-pyroclasts)

Pour engager cette production, utiliser le [prompt de GEO-011](PROMPT.md).
