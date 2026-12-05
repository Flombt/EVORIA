# GEO-055 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Plagioclase** dans EVORIA. Ouvre le [README de GEO-055](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Domaine cible 2–22 mm pour témoin plutonique, 0,05 m pour la planche. Phase GEO-004 GEO-005 GEO-006 GEO-007 et GEO-047. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Générer domaines clairs à bords interrompus, alignés en lattes seulement si hôte approprié. Sculpter rares gradins de clivage.
2. **Prépare ses variantes et sa matière.** Témoins de contexte plutonique et volcanique, jamais simple rééchelle. Valeur du plagioclase réglée par roche parent. Ajouter stries seulement sur certaines faces et bon espace UV, éviter moiré au mip.
3. **Si l’intégration Unity est demandée.** Masque de phase dans matériau, aucune entité ou collision autonome. Comparer densité de lattes entre familles. Intégrer dans la matière parent. Les fragments restent liés au site et à la matrice où ils se sont formés.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier répartition et axes sans colorer le feldspath alcalin à l’identique. Contraste avec GEO-054.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-11](../../../validation/scenarios.md#rg-11). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
