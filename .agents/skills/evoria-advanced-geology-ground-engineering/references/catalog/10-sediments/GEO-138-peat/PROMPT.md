# GEO-138 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Tourbe** dans EVORIA. Ouvre le [README de GEO-138](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Coupon 1 × 1 m et coupe 0,5 m de haut comme présentation, vraie profondeur à relever. Matière végétale partiellement décomposée, comparaison GEO-106 GEO-109 GEO-132. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer masse organique stratifiée ou fibreuse selon coupe. Réserver fractures de dessiccation à fenêtre de surface compatible.
2. **Prépare ses variantes et sa matière.** Tourbe fibreuse et matière plus humifiée avec deux références documentées. Base sombre nuancée, transmission/normal des fibres différenciées, varier l’état humide par données partagées. Conserver lecture de coupe.
3. **Si l’intégration Unity est demandée.** Patches et coupe, collider de sol construit par terrain. Cibles de portance seulement sur données et besoin gameplay autorisé. Seulement dans zone tourbeuse plausible avec hydrologie et couvert confirmés du profil. Matière peu adaptée aux sols ordinaires de la vallée.
4. **Vérifie le résultat spécifique dans Blender.** Distinguer de mor et de vase en coupe. Rejeter texture brun-noir unique et plateau flottant sur eau.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-30](../../../validation/scenarios.md#rg-30). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
