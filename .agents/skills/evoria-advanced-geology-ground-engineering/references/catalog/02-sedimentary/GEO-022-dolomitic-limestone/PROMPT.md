# GEO-022 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Calcaire dolomitique** dans EVORIA. Ouvre le [README de GEO-022](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,11 m avec macro de la frontière, si présente. Calcaire avec composante dolomitique, GEO-019/GEO-023 comme comparateurs. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Scinder un domaine carbonaté fin et un domaine recristallisé selon témoin. Donner des ruptures naturelles, sans bord de couleur en relief forcé.
2. **Prépare ses variantes et sa matière.** Frais homogène ou mosaïque de remplacement, variantes conditionnées au spécimen. Configurer matière continue et micro-texture différentielle zonée. Échantillonner une zone altérée séparément de la coupe.
3. **Si l’intégration Unity est demandée.** Matériau et éprouvette de comparaison, UV calibrés en mètres. Collisions suivant l’asset consommateur. Limiter à l’unité carbonatée choisie, possibilité de variation graduelle si documentée.
4. **Vérifie le résultat spécifique dans Blender.** Comparer à GEO-023 et traiter la teneur minérale comme à vérifier si seul un visuel est disponible.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
