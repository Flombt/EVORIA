# GEO-107 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sol à humus de type mull** dans EVORIA. Ouvre le [README de GEO-107](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe témoin 0,70 × 0,50 m, épaisseurs à recopier d’un pédon relevé. Interface GEO-103 et GEO-110 sur substrat compatible. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un profil d’A agrégé avec litière éventuelle mince et transition adaptée au pédon. Sculpter des racines fines comme sous-pièces.
2. **Prépare ses variantes et sa matière.** Un profil de référence et variante avec plus de litière saisonnière du même site documentée. Se séparer de la couleur canonique. Masquer agrégats, fragments et racines, UV de section inchangées sous mouillage.
3. **Si l’intégration Unity est demandée.** Livrer éprouvette de coupe démontable et Terrain Layer de surface utile. Collider de coupe global uniquement si accessible. Conditionner à activité de mélange biologique, couvert et sol mesurés. Un socle calcaire peut être compatible, cas non imposé.
4. **Vérifie le résultat spécifique dans Blender.** Comparer à moder et mor en coupe sur même profondeur. Différencier A organo-minéral et couche OH.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
