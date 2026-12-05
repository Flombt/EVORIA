# GEO-079 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet ovoïde** dans EVORIA. Ouvre le [README de GEO-079](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 76 × 50 × 36 mm. Parent local choisi, GEO-001 ou GEO-045 possibles. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Ébaucher sections inégales le long du grand axe, déplacer un renflement et sculpter un aplatissement d’appui. Limiter bruit de forme.
2. **Prépare ses variantes et sa matière.** Renflement décalé à gauche ou en diagonale, terminal plus effilé sur une variante non miroir. Bake peau usée et défauts peu profonds. Le même matériau interne continue sur les deux pans, sans bruit isotrope amplifié.
3. **Si l’intégration Unity est demandée.** Instance groupée, pas de rigidbody ni de collider autonome. LOD garde désaxement du contour. Positionner via appui et matrice, varier lacet et inclinaison modérément. Comparer galets du même banc.
4. **Vérifie le résultat spécifique dans Blender.** Refuser œuf parfait. Vérifier rapport a,b,c et géométrie d’appui à ras du lit.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
