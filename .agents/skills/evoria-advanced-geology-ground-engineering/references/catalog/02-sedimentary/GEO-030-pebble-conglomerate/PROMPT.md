# GEO-030 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Conglomérat à galets** dans EVORIA. Ouvre le [README de GEO-030](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,40 × 0,27 × 0,24 m, clastes cibles 8–55 mm. Clastes variés et ciment. Comparer GEO-031 et l’assemblage libre GEO-090. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire clastes arrondis non sphériques ancrés dans un volume de matrice. Fracturer ensemble et simuler le déchaussement sélectif des bords.
2. **Prépare ses variantes et sa matière.** Forte proportion de clastes ou matrice plus lisible si les deux sont sourcées. Masques de claste, ciment et pores, orientations et teintes cohérentes avec la provenance. Baker une tranche et une peau érodée.
3. **Si l’intégration Unity est demandée.** Module ou témoin consolidé à collision continue. LOD garde grandes saillies, jamais collider par claste. Banc conglomératique validé. Employer ses clastes source comme palette des fragments libérés, indépendamment du lit mobile.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier absence de vides flottants au clay et distinguer clastes rondis d’une brèche. Contrôler la section sans faux halo.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-11](../../../validation/scenarios.md#rg-11), [RG-13](../../../validation/scenarios.md#rg-13). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
