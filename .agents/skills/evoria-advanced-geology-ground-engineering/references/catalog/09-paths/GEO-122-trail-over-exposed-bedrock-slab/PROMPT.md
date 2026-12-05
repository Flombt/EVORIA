# GEO-122 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier à dalle affleurante** dans EVORIA. Ouvre le [README de GEO-122](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 3,2 × 1,9 m, dalle émergente cible 1,2 × 0,8 m. Dalle GEO-140 et matière GEO-001, GEO-037 ou GEO-026 selon profil. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Installer terrain reconstruit autour de la dalle, moulurer les limites comme profondeur et non ruban. Relier la dalle au repère des structures voisines.
2. **Prépare ses variantes et sa matière.** Dalle incisée par joint et arête latérale couverte de terre. Matériau roche aux UV structurales, sol par blend de hauteur et masques de fissures. Détail méso de contrepente en géométrie.
3. **Si l’intégration Unity est demandée.** Mesh de dalle raccordée, collider unifié ou deux surfaces propres sans chevauchement utile. Test marche et stabilité LOD. Pente avec sol mince et socle compatible. Réserver litière aux niches et herbes aux poches de vraie terre.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier dalle/terrain en rasant, passage entre proxies, normale de détail et structure qui continue hors chemin.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-14](../../../validation/scenarios.md#rg-14), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-36](../../../validation/scenarios.md#rg-36). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
