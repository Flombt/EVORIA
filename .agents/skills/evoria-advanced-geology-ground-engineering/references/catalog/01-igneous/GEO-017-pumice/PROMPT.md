# GEO-017 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Pierre ponce** dans EVORIA. Ouvre le [README de GEO-017](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,17 × 0,13 × 0,09 m avec pores à plusieurs échelles à relever. Pyroclaste très vésiculaire. Comparer GEO-018. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire une écume géométrique localement ouverte avec pores fusionnés et aspect fibreux seulement si attesté. Réparer les faces non voulues avant baking.
2. **Prépare ses variantes et sa matière.** Matrice clair crème et variant plus hétérogène avec vacuoles allongées. Conserver le contraste tonal en blanc studio. Masque normal poreux en profondeur faible, grandes ouvertures en vrai volume. Coloration sèche contrôlée en exposition neutre.
3. **Si l’intégration Unity est demandée.** LOD ferme la plus fine porosité intérieure, garde ouverture au contour. Collisions au niveau d’un support global si patch de clastes. Dépôt pyroclastique ou collection dédiée. Toute flottaison éventuelle est une décision de gameplay et de physique sur données validées.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier en wireframe l’épaisseur des parois. Refuser l’éponge à trous réguliers et la réplique claire de GEO-018.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-09](../../../validation/scenarios.md#rg-09), [RG-10](../../../validation/scenarios.md#rg-10), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
