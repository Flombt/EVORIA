# GEO-076 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Rocher repère monumental** dans EVORIA. Ouvre le [README de GEO-076](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Rocher 4,6 × 3,2 × 2,7 m comme cible de blockout. GEO-001 ou GEO-037/GEO-026 et raccord GEO-146. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire l’enveloppe dissymétrique, les ruptures qui structurent la masse, puis concavités et petites familles de fractures. Planifier bloc hero et raccord enterré.
2. **Prépare ses variantes et sa matière.** Trois options de composition d’enveloppe, développer la retenue avec cassure à hauteur de caméra. Combiner domaine minéral tileable en mètres et masques uniques méso. Bake/UV locaux pour les détails proches, comparer texels/m sous angle ras.
3. **Si l’intégration Unity est demandée.** LOD1 garde profil et joints d’ombre, collider simplifié à couches pour détour et seuil selon contrôleur. Mesurer ombres du hero. Choisir pose comme point d’intérêt sans ajouter un sommet. Tester vues loin et à pied, préserver les lignes de parcours du terrain.
4. **Vérifie le résultat spécifique dans Blender.** Clay/wireframe et marche rapprochée pour exclure caillou agrandi, motifs répétés et raccord flottant.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35), [RG-40](../../../validation/scenarios.md#rg-40). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
