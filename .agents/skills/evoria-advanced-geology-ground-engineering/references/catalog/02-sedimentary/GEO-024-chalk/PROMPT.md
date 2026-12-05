# GEO-024 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Craie** dans EVORIA. Ouvre le [README de GEO-024](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,20 × 0,14 × 0,10 m, petits éclats friables 3–20 mm. Carbonate tendre et fin. Nodule possible GEO-062. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter des cassures mates irrégulières et micro-écailles à l’angle, avec effritement local. Épargner des pans plus continus entre ruptures.
2. **Prépare ses variantes et sa matière.** Face fraîche, surface pluvio-altérée et section à contact silex si demandé. Base claire conservant du modelé. Normal subtile, dissocier dépôt poudreux et salissure de pied. Ajuster l’exposition studio sur la matière.
3. **Si l’intégration Unity est demandée.** Matériau + échantillon, proxy collision uni si bloc d’usage. Vérifier la lisibilité proche en mips sans amplifier le relief. Réserver au paysage crayeux. Utiliser GEO-062 seulement dans le niveau porteur associé à la source.
4. **Vérifie le résultat spécifique dans Blender.** Refuser la blancheur écrêtée et les blocs à grain granitique. Comparer la pâte crayeuse au cortex et au cœur du silex.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
