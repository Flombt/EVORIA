# GEO-083 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet calcaire clair** dans EVORIA. Ouvre le [README de GEO-083](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 74 × 52 × 34 mm, creux cibles 1–4 mm. GEO-019, possible GEO-020 si banc correspondant. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Arrondir contours de façon irrégulière et modeler quelques creux naturels, sans porosité uniforme. Ajouter pan d’appui érodé.
2. **Prépare ses variantes et sa matière.** Pâle massif, variante piquée seulement si source site et patine au pied. Valeur claire non écrêtée, normal faible et map de dissolution distincte de l’eau. Filtrer les creux minuscules en mips.
3. **Si l’intégration Unity est demandée.** Instance ou patch. LOD garde silhouette, pas de collider par galet. Contrôler contraste sous réfraction fournie par l’eau. Utiliser dans rivière carbonatée et regrouper avec apport de même bassin, exclure l’inférence à la couleur seule.
4. **Vérifie le résultat spécifique dans Blender.** Opposer à quartz laiteux et contrôler fonte des contours au blanc studio. Regarder sans et avec eau.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
