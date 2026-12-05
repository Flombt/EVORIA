# GEO-067 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc tabulaire** dans EVORIA. Ouvre le [README de GEO-067](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 0,96 × 0,62 × 0,18 m. Plan de lit GEO-029 ou clivage GEO-043, granite uniquement si joints tabulaires observés. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Modéliser une plaque décentrée et gauchie. Découper crans latéraux liés aux joints et petits décollements seulement aux marges fragiles.
2. **Prépare ses variantes et sa matière.** Plat à bords cassés et dalle gauchie à deux appuis. Cartographier dans le plan structural, UV de chant à densité cohérente. Bake clivage ou sédimentation interne suivant le parent.
3. **Si l’intégration Unity est demandée.** Collider de chemin à rampe simplifiée si accessible. LOD garde vrai chant et angles porteurs. Stabiliser par le dessous, comparer à dalle en place GEO-140. Respecter pendage pour un groupe issu d’un même banc.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier sur profil que le chant n’est ni parfaitement rectangulaire ni fondu au sol. Contrôler marche si utilisé en passage.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-14](../../../validation/scenarios.md#rg-14), [RG-36](../../../validation/scenarios.md#rg-36). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
