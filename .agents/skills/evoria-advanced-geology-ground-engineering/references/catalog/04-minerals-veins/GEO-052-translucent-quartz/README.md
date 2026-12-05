---
id: GEO-052
category: 04-minerals-veins
priority: P2
---

# GEO-052 — Quartz translucide

**EN** Translucent quartz (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Transmission limitée aux zones fines et fractures internes.
- **Usage** Petits fragments, pas gros cristal lumineux.
- **Parent, composants ou comparateurs** Quartz GEO-051 et veine GEO-059 selon provenance.
- **Fiches liées** [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md) · [GEO-059 Veine de quartz](../../04-minerals-veins/GEO-059-quartz-vein/README.md)

## Diagnostic et échelle

La transmission dépend de l’épaisseur, des inclusions et des fractures internes. Quartz sans clivage, habitus du spécimen à confirmer.

- **Échelle de production** Fragment 0,065 × 0,045 × 0,024 m, bord mince cible 2–5 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer quartz clair Smithsonian avec lumière arrière, puis photographier un fragment naturel diffus et un bord sur fond noir/gris au réglet.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Évider visuellement par variations d’épaisseur réelles, conserver conques et facettes du fragment. Structurer quelques zones internes si la photo les montre.
- **PBR, UV et bake** Employer masque d’épaisseur et test de comparaison opaque. Contenir réflexions et classer les fissures internes séparément de la normale extérieure.
- **Variantes** Bord traversant identifiable et fragment aux inclusions plus nombreuses.

## Implantation, états et rendu Unity

- **Placement** Fragments ponctuels ou partie du filon. Aucune variation livrée comme quartz taillé si provenance brute.
- **Représentation et collisions** Essayer transmissif proche uniquement si le profil et budget le permettent. LOD opaque avec contour et valeur proches, pas de collider par éclat.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier réponse sous contre-jour et en ombre vraie sans émission ni bord lumineux artificiel.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-33](../../../validation/scenarios.md#rg-33), [RG-34](../../../validation/scenarios.md#rg-34), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Vues créditées de variétés et granite à quartz. Seuls les médias explicitement CC0 bénéficient de cette dédicace. Vérifier la notice individuelle. [Smithsonian NMNH — All Sorts of Quartz](../../../sources.md#smith-quartz)
- Données de minéralogie et références expérimentales. © Mineral Data Publishing. Citer et paraphraser. [Handbook of Mineralogy — Quartz](../../../sources.md#min-quartz)

Pour engager cette production, utiliser le [prompt de GEO-052](PROMPT.md).
