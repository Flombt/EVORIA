# GEO-136 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Éboulis grossier** dans EVORIA. Ouvre le [README de GEO-136](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Module 3,0 × 2,2 m, clastes b cibles 0,12–0,70 m. Débit GEO-139, GEO-141 et blocs GEO-063/GEO-075. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Assembler lots de solides issus de la même fracture, ancrer quelques gros et combler localement de plus petits. Préparer pièces terminales de pente.
2. **Prépare ses variantes et sa matière.** Langue étroite, zone plus ouverte et lisière à fines du pied. PBR parent, patine et fines rares conditionnées au site. Garder vraies ombres dans les interstices, LOD simplifie cavités invisibles.
3. **Si l’intégration Unity est demandée.** Secteurs pour culling, colliders des masses seulement ou exclusion navigable à régler via terrain. Mesurer draw/ombre. Sous la zone de chute et hors trajectoire accessible si obstacles trop sévères. Ajuster densité et tri selon topo testée.
4. **Vérifie le résultat spécifique dans Blender.** Rejeter empilement sans appui et zone de marche bloquée par colliders invisibles. Comparer pente de l’éboulis à la source.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-35](../../../validation/scenarios.md#rg-35), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
