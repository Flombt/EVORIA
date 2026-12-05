# GEO-071 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc à veine traversante** dans EVORIA. Ouvre le [README de GEO-071](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 0,92 × 0,68 × 0,55 m, ruban 0,01–0,05 m cible. Hôte GEO-001, GEO-037 et veine GEO-059. GEO-060 seulement avec preuve. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Appliquer GEO-059 à la forme avant sculpture des cassures et de la pose. Faire se rétrécir le ruban à son bord et conserver la profondeur du segment visible.
2. **Prépare ses variantes et sa matière.** Ruban diagonal pincé, branche partielle et portion relue sur une cassure fraîche. Rugosité distincte de l’hôte et du filon. Ajouter un ressaut différentiel seulement si le témoin le montre et maintenir UV/masque continu.
3. **Si l’intégration Unity est demandée.** Collider de bloc seulement. LOD fige la position de la veine et contrôle fin de son masque à distance. Placer au voisinage d’une unité à filons. Pour un bloc isolé transporté, déterminer orientation par appui et chaîne de provenance.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier la traversée de deux arêtes et la relation volume–masque après baking. Refuser trait décoratif et halo.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
