# GEO-088 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet fracturé** dans EVORIA. Ouvre le [README de GEO-088](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 72 × 49 × 31 mm, éclat cible 1–3 cm. Claste GEO-078 ou GEO-079, parent GEO-001 ou GEO-045. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Générer le galet usé d’abord, scinder au volume par onde ou plan selon parent. Préserver les éclats de contour et patine antérieure.
2. **Prépare ses variantes et sa matière.** Cassure ouverte, fragment résiduel et côté déjà légèrement usé. Bake les deux états et garder matériau cohérent. La fracture douce et la forte rugosité des micro-arêtes restent mesurées.
3. **Si l’intégration Unity est demandée.** Petit mesh instance/patch. Aucun collider propre, LOD garde angle de rupture si visible. Rive où le contexte de transport et rupture est plausible. Distribution rare et support de matrice réutilisé.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier la frontière entre peau et cassure et comparer à GEO-069 en appliquant la bonne échelle.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-05](../../../validation/scenarios.md#rg-05), [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10), [RG-24](../../../validation/scenarios.md#rg-24). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
