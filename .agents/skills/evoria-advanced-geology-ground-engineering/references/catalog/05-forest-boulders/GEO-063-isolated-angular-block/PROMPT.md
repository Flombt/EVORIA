# GEO-063 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc anguleux isolé** dans EVORIA. Ouvre le [README de GEO-063](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc de départ 0,85 × 0,60 × 0,48 m. GEO-001, variante compatible GEO-037 ou GEO-026. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Combiner ébauche de volumes et trois familles ou sous-familles de coupes non coplanaires choisies selon le témoin. Retoucher plans et un éclat au sculpteur.
2. **Prépare ses variantes et sa matière.** Trois silhouettes distinctes à appui bas, basculé et couvert en partie. Bake cage sur les arêtes rapprochées pour garder continuité minérale. Dissocier patine des grands pans et impacts frais, même texels/m que la roche mère.
3. **Si l’intégration Unity est demandée.** LOD garde angles francs et assise. Collider simple de masse, testé sur trajet. Comparer tri et coût d’un groupe. Deux à trois zones d’appui plausibles en pied de pente. Ancrage au terrain avec léger enfouissement de la base et lacunes préférentiellement invisibles.
4. **Vérifie le résultat spécifique dans Blender.** Refuser cube à chanfrein constant et base visible suspendue. Tester 10–30 cm et contre-plongée au sol.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-06](../../../validation/scenarios.md#rg-06), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-35](../../../validation/scenarios.md#rg-35), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
