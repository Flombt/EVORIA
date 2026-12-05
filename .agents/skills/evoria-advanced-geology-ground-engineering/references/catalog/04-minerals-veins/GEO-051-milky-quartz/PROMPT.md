# GEO-051 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Quartz laiteux** dans EVORIA. Ouvre le [README de GEO-051](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Fragment 0,09 × 0,06 × 0,04 m, éclats cibles 2–15 mm. Quartz massif, composant GEO-059 et certains GEO-077. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire fragment massif à conques et éclats irréguliers. Réserver forme prismatique développée à un autre témoin sourcé.
2. **Prépare ses variantes et sa matière.** Opaque nuageux et localement plus translucide selon épaisseur. Masques de zones troubles, bords satinés vitreux, valeur claire mesurée en neutre. Relief fin au bake, transmission limitée si observée.
3. **Si l’intégration Unity est demandée.** Matériau parent et fragments proches. Pas de collision individuelle pour petits éclats. LOD conserve contours à conques. Associer au filon ou au fragment d’origine déclaré. L’angle de pose suit la forme et l’appui, pas l’orientation d’un cristal imaginé.
4. **Vérifie le résultat spécifique dans Blender.** Refuser blanc écrêté et émissif. Comparer à GEO-052 à épaisseur et exposition égales.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-11](../../../validation/scenarios.md#rg-11). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
