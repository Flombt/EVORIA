# GEO-125 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier à empreintes anciennes** dans EVORIA. Ouvre le [README de GEO-125](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 2 × 1,45 m, traces cibles 0,20–0,29 m si empreintes humaines retenues. GEO-117 ou GEO-124 selon substrat et histoire du lieu. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer empreintes partielles variées par déformation locale ou bake, enfoncement non répétitif. Casser la continuité d’empreintes sur sol plus dur.
2. **Prépare ses variantes et sa matière.** Une paire de traces incomplètes et une lacune érodée, éclairage comparable. Height et normal à amplitude faible mesurée, Base Color atténuée. Pas de brillance isolée en signature d’empreinte sauf humidité observée.
3. **Si l’intégration Unity est demandée.** Patch ou decal à coût mesuré, terrain collision identique. Aucun système dynamique de suivi demandé. Option activée uniquement selon fréquentation décidée. Famille de pas distincts, espacement et effacement plausibles.
4. **Vérifie le résultat spécifique dans Blender.** Rejeter tampon dupliqué, code de gameplay ou empreintes trop profondes. Tester disparition à distance logique.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-22](../../../validation/scenarios.md#rg-22), [RG-26](../../../validation/scenarios.md#rg-26), [RG-33](../../../validation/scenarios.md#rg-33), [RG-37](../../../validation/scenarios.md#rg-37). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
