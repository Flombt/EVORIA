# GEO-082 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet gneissique rubané** dans EVORIA. Ouvre le [README de GEO-082](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 87 × 58 × 35 mm. GEO-037 et potentiellement GEO-038 suivant provenance. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un champ de foliation dans le galet avant troncature arrondie. Garder de légers reliefs différentiels là où présents.
2. **Prépare ses variantes et sa matière.** Bandes larges traversantes et bande fine localisée, même parent. Orienter normal et masques dans le repère du galet. Diminuer le contraste de peau si la perte est observée, sans teinte arbitraire.
3. **Si l’intégration Unity est demandée.** Instance ou patch, filtrer fines bandes au mip sans effacer les principales. Aucune collision par galet. Bassin métamorphique validé, ou provenance allogène documentée pour une autre vallée. Éviter un mélange gratuit avec des galets granitiques.
4. **Vérifie le résultat spécifique dans Blender.** Faire tourner le claste et comparer à GEO-037. Écarter rayures copiées dans l’espace monde des instances.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-24](../../../validation/scenarios.md#rg-24). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
