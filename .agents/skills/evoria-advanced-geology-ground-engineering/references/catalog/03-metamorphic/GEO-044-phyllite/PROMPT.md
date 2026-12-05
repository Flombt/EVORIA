# GEO-044 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Phyllade** dans EVORIA. Ouvre le [README de GEO-044](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,23 × 0,16 × 0,07 m, ondulations cibles mm–cm. Métamorphite fine foliée. Comparer GEO-043 et GEO-041. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter ondulations longues peu amples et plis mineurs attestés. Casser les bords en feuillets fins irréguliers, éviter la répétition de lamelles.
2. **Prépare ses variantes et sa matière.** Plan satiné, zone ondulée et tranche cassée mate avec même composition apparente. Reflet doux localisé suivant tangente et courbure. Mips éviter scintillement. Bake petits plis, préserver ceux qui modifient l’angle de lumière.
3. **Si l’intégration Unity est demandée.** LOD garde les vagues principales, collider enveloppant si proche d’un chemin. Vérification en rotation de caméra. Profil métamorphique faible degré compatible. Relier l’orientation aux surfaces de la même paroi.
4. **Vérifie le résultat spécifique dans Blender.** Opposer l’aspect soyeux à l’ardoise et la taille de grain au micaschiste. Refuser brillance métallique.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-33](../../../validation/scenarios.md#rg-33). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
