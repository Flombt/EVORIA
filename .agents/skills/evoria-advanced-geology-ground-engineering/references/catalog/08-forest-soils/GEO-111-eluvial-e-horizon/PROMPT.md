# GEO-111 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Horizon E éluvial** dans EVORIA. Ouvre le [README de GEO-111](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe 0,65 × 0,45 m, épaisseur et ondulation de limite prises au témoin. Entre A ou O et sous-sol d’un profil compatible, comparer GEO-112. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Relier zone éluviée à profil 3D de la coupe et modeler les langues seulement sur témoin. Dessiner limite irrégulière, grains minéraux et peu d’aplats.
2. **Prépare ses variantes et sa matière.** E net et variante à limite progressive documentée en plan et en tranche. Masques contigus A/E/B, normal discrète conforme au grain, humide et éclairage de la coupe séparés de la couleur diagnostique.
3. **Si l’intégration Unity est demandée.** Patch/coupe seulement si visible, texture en bande et faible vrai relief. Un collider de coupe au besoin. Coupe de profil compatible attesté. Possibilité d’absence d’E dans la forêt et dans les coupes d’érosion. Sélectionner via profil.
4. **Vérifie le résultat spécifique dans Blender.** Refuser une bande blanche obligatoire dans toutes les berges ou une couche de sable collée sans contexte.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
