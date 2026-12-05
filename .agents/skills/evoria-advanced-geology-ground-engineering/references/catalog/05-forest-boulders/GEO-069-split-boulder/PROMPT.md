# GEO-069 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc fendu en deux** dans EVORIA. Ouvre le [README de GEO-069](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Paire issue de 1,05 × 0,73 × 0,62 m, ouverture cible 3–12 cm. GEO-001 recommandé, GEO-037 ou GEO-026 selon structure. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un volume puis le diviser par un même champ de coupe. Conserver transformée d’origine, dériver deux lèvres homologues et petits éclats.
2. **Prépare ses variantes et sa matière.** Fente entrouverte, deux fragments écartés avec même signature de surfaces. Bake par demi-bloc en appariant le matériau parent et en donnant aux faces internes la rugosité fraîche appropriée. Éviter une AO noire constante quand le jour passe.
3. **Si l’intégration Unity est demandée.** Deux proxies simplifiés ou un proxy composite testé selon accessibilité. Préserver ouverture visible au LOD jusqu’à perte réelle en pixels. Décaler selon gravité et support. Garder axes du parent et fente vers un coin stable, eau conditionnelle si rétention réelle.
4. **Vérifie le résultat spécifique dans Blender.** Réassembler virtuellement pour vérifier faces homologues. Refuser deux cailloux indépendants rapprochés et la fente collidante si la capsule la traverse.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-05](../../../validation/scenarios.md#rg-05), [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
