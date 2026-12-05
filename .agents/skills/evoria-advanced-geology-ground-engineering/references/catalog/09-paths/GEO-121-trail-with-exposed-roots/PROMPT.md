# GEO-121 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier à racines apparentes** dans EVORIA. Ouvre le [README de GEO-121](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 3,0 × 2,0 m, cotes des racines héritées de l’arbre et du contrôleur. Arbre source, GEO-110/GEO-117 et éventuel appui rocheux GEO-074. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Former ravinement du sol autour de racines externes, communiquer courbes de surface et exclusions au skill arbres. Séparer chaque pièce livrable.
2. **Prépare ses variantes et sa matière.** Racine de travers et racine oblique contournée avec deux bords distincts. Terre érodée et litière en masques, écorce depuis parent arbre. Éviter double AO et normal de peau étirée au contact.
3. **Si l’intégration Unity est demandée.** Collider de terrain et proxy des grosses racines si test contrôleur. Tag au contact effectif, pas de fusion rigide des racines et du sol. Sous-bois, aligner la racine sur son arbre et les appuis du chemin. Garder les marges de chemin praticables si le trajet l’exige.
4. **Vérifie le résultat spécifique dans Blender.** Masquer l’arbre et vérifier volumes, intersections et continuité de la terre. Tester passage caméra et état de pluie.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-16](../../../validation/scenarios.md#rg-16), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-36](../../../validation/scenarios.md#rg-36), [RG-38](../../../validation/scenarios.md#rg-38). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
