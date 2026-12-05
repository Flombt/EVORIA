# GEO-139 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Affleurement rocheux fracturé** dans EVORIA. Ouvre le [README de GEO-139](README.md), puis les méthodes nécessaires. [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Module principal cible 4,0 × 2,7 × 1,4 m avec pièces de bord et d’angle. Socle GEO-001, GEO-037 ou GEO-026 selon profil. Débit GEO-063. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Définir repère structural partagé, construire pièces principales puis transitions. Soustraire des joints volumétriques à ouvertures variées et garder vraie profondeur au bord.
2. **Prépare ses variantes et sa matière.** Face ouverte, pièce d’angle, terminaison enterrée et liaison vers dalle. Uniformiser échelle minérale entre pièces. Bakes de joints directement dans la géométrie retenue, UV mondiales orientées et masques de couture discrets.
3. **Si l’intégration Unity est demandée.** Collider continu simplifié sur surfaces accessibles. LOD1 conserve directions majeures, bounds testés au culling depuis le chemin. Sommet/pentes en continuité avec la roche mère. Éviter la rotation de motifs modulaires qui désaxe les joints. Planifier recouvrement contrôlé caché.
4. **Vérifie le résultat spécifique dans Blender.** Assembler deux pièces plus un angle, contrôler continuité et absence de z-fighting/collider doublé. Auditer à 10–30 cm et au panorama.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35), [RG-40](../../../validation/scenarios.md#rg-40). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
