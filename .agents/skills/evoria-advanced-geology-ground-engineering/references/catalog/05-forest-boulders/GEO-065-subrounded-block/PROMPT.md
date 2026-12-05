# GEO-065 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc subarrondi** dans EVORIA. Ouvre le [README de GEO-065](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 0,72 × 0,57 × 0,43 m. GEO-001 ou GEO-037, comparer GEO-064 GEO-066. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter l’enveloppe autour de trois axes inégaux et combiner lobes et aplats résiduels. Ajouter un éclat vieux/frais dissymétrique.
2. **Prépare ses variantes et sa matière.** Profil trapu et asymétrique plus allongé avec pan restant. Microrelief et patine anisotropes par exposition. Éliminer le changement de densité UV sur les pans adoucis.
3. **Si l’intégration Unity est demandée.** Proxy convexe simplifié qui couvre la base et LOD réduit les lobes faibles sans arrondir toute la silhouette. Pente basse ou dépôt ancien. Légers basculements selon le pan le plus porteur, garder fondation enterrée hors visibilité.
4. **Vérifie le résultat spécifique dans Blender.** Refuser ellipsoïde lissé au bruit. Vérifier silhouette lisible et effet de lumière en profil à ras de terre.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
