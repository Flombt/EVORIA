# GEO-054 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Feldspath potassique** dans EVORIA. Ouvre le [README de GEO-054](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Domaine cible 4–35 mm dans hôte, témoin isolé 0,08 m max. Alimente GEO-001 GEO-003 GEO-008 et certains GEO-039. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Former prismes/plaquettes partiellement terminés, escaliers de clivage sur certains pans. Imbriquer la majorité dans l’hôte.
2. **Prépare ses variantes et sa matière.** Feldspath pâle, variante rose et altérée uniquement sous témoin. Couleur crème, rose ou autre suivant trace minérale source. PBR diélectrique, micro-arrachement le long du contour, projection partagée avec l’hôte.
3. **Si l’intégration Unity est demandée.** Slot ou masque dans rock parent. Normal fine au mip. Pas de GameObject par cristal. Utiliser comme phase ou éclat local. Choisir altération pierreuse séparée de la boue et du dépôt.
4. **Vérifie le résultat spécifique dans Blender.** Comparer à plagioclase et quartz. Ne jamais identifier un feldspath par le rose seul.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
