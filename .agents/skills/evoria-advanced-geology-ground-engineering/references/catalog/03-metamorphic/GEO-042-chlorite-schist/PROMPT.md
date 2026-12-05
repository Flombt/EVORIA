# GEO-042 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Schiste chloriteux** dans EVORIA. Ouvre le [README de GEO-042](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,15 × 0,09 m avec feuillets fins à relever. Schiste/roche foliée à chlorite confirmée, comparer GEO-041 et GEO-048. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter feuillets peu ondulés et petites interruptions. Ajouter des domaines verdâtres liés à la fabrique, clairs/sombres selon témoin.
2. **Prépare ses variantes et sa matière.** Amenée verte localisée et aspect sombre feuilleté selon deux morceaux légendés. Masque minéral non uniforme avec éclat satiné local. Épargner azur vif et veines blanches ajoutées arbitrairement.
3. **Si l’intégration Unity est demandée.** Bake feuilletage fin, LOD conserve cisaillements de contour, collision de bloc hôte. Réserver à unité métamorphique vérifiée. Positionner les éclats de même fabrique dans sa zone de transport.
4. **Vérifie le résultat spécifique dans Blender.** Comparer à la serpentinite, vérifier la foliation réelle en tranche et l’identification du minéral source.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
