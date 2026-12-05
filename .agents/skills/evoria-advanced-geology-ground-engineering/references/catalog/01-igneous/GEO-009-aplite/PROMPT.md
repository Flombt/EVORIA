# GEO-009 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Aplite** dans EVORIA. Ouvre le [README de GEO-009](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Hôte 0,40 × 0,30 × 0,24 m, veinules cibles 1–8 cm et grain inférieur aux grains de l’hôte. GEO-001 et GEO-002, matériau fin quartzo-feldspathique. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Définir une lamelle à épaisseur graduellement variable et possible ramification. Couper la lamelle par le même plan de rupture que le bloc. Granulation fine solidaire de la lamelle.
2. **Prépare ses variantes et sa matière.** Veinule simple, branche ramifiée, rupture qui décale visuellement la continuité si justifiée. Contraster échelle des grains et rugosité satinée ou mate selon le témoin. Garder le facetage quartz-feldspath discret et des UV continues sur le ruban.
3. **Si l’intégration Unity est demandée.** Modifier le matériau parent par masque filonien en évitant les surfaces coplanaires. Le LOD simplifie la ramification tout en gardant son entrée et sortie. Employer filon local attesté dans le profil artistique. Affecter à un petit sous-ensemble des blocs avec orientation liée à la structure.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier l’écart d’échelle avec GEO-008 et l’ancrage des deux bords dans la tranche. Refuser un trait blanc uniforme.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
