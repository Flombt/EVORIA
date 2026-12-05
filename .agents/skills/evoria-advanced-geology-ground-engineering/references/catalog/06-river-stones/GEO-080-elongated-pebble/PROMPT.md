# GEO-080 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet allongé** dans EVORIA. Ouvre le [README de GEO-080](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 110 × 41 × 26 mm. Parent local cohérent, selon profil GEO-037/GEO-026/GEO-001. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter axe dévié et section différente à chaque extrémité. Ajouter de rares pans hérités de la rupture si l’usure le permet.
2. **Prépare ses variantes et sa matière.** Variante arquée, terminal émoussé et section mince plus aplatie. Texture à continuité longitudinale sans étirement du grain. Masque abrasion des extrémités séparé de profondeur humide.
3. **Si l’intégration Unity est demandée.** Instances du même matériau par lot, collider collectif, LOD conserve asymétrie longueur/bout. Banc alluvial local, orientations relatives modélisées à partir d’un témoin. Éviter tous parallèles au courant par simple heuristique.
4. **Vérifie le résultat spécifique dans Blender.** Refuser capsule cylindrique et repère a,b,c incohérent entre export et fiche. Vérifier test de groupe.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
