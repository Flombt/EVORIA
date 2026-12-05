---
id: GEO-108
category: 08-forest-soils
priority: P2
---

# GEO-108 — Sol à humus de type moder

**EN** Moder humus form (alias de production). **Type** matériau/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Litière et couches organiques discernables.
- **Usage** Forêt compatible, profil vérifié.
- **Parent, composants ou comparateurs** GEO-103/GEO-105/GEO-106 et horizon minéral attendu dans le profil documenté.
- **Fiches liées** [GEO-103 Litière feuillue fraîche](../../08-forest-soils/GEO-103-fresh-broadleaf-litter/README.md) · [GEO-105 Litière fragmentée](../../08-forest-soils/GEO-105-fragmented-forest-litter/README.md) · [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md)

## Diagnostic et échelle

Forme à organisation organique reconnaissable selon horizons diagnostiques. Disposition des transitions et structure de A dépendent de la sous-forme. Qualifier avec une coupe réelle.

- **Échelle de production** Coupe témoin 0,70 × 0,50 m, OL/OF/OH selon relevé. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Choisir un profil moder légendé et macro échelle de restes OF et couche fine OH quand présente.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Façonner litière, couche de fragments et zone fine avec limites organiques irrégulières. Continuer les horizons transversalement avec variations locales.
- **PBR, UV et bake** Matières de fragment et matrice plus fine en maps séparées, roughness par couche. Bake détails organiques et volume des plus grands débris.
- **Variantes** Profil standard choisi et variante de transition locale mesurée.

## Implantation, états et rendu Unity

- **Placement** Station forestière compatible confirmée par coupe, maintien ou retrait de litière saisonnière sur données flore.
- **Représentation et collisions** Matériau de surface et coupe, collider sur emprise terrain. LOD conserve limites principales de couche au contexte.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Opposer l’organisation des horizons à mull et mor, éviter un simple dégradé brun/noir.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)

Pour engager cette production, utiliser le [prompt de GEO-108](PROMPT.md).
