# GEO-114 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sol sableux forestier** dans EVORIA. Ouvre le [README de GEO-114](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Patch 1 × 1 m, classe texturale pédologique vérifiée sur terre fine. GEO-102 et GEO-110 selon site, distinguer GEO-129. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer surface faiblement cohésive à grains et faibles traces, hauteurs discrètes et petits débris de litière hors matrice.
2. **Prépare ses variantes et sa matière.** Sable grain visible en clairière et sable avec litière en bord, texture du site conservée. Normal granulaire fine, teinte du parent et masque d’organique. Moduler roughness humide de façon non uniforme selon profil.
3. **Si l’intégration Unity est demandée.** Terrain Layer et patch de macro. Collider terrain, pas de grain séparé. Contrôler mips et échelle. Substrat compatible, zones sans engorgement durable sauf conditions locales démontrées. Raccord vers O ou sentier arène.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier à proximité que sol garde structure et organique, sans ressembler à plage uniforme.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26), [RG-37](../../../validation/scenarios.md#rg-37). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
