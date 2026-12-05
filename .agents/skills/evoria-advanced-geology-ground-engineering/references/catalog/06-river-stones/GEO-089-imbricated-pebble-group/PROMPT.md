# GEO-089 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Groupe de galets imbriqués** dans EVORIA. Ouvre le [README de GEO-089](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Patch cible 1,0 × 0,7 m, clastes b 25–140 mm. GEO-077 GEO-078 GEO-085, matrice liée au dépôt. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Composer patch à clastes non uniformes, garder quelques vides et orientations liées aux appuis. Cas sans imbrication directionnelle si contexte variable.
2. **Prépare ses variantes et sa matière.** Assemblage ouvert, serré à imbrication et bord graduel vers sédiment fin. Partage des parents, mélange de matières et fine matrice en atlas ou blend. Bake AO par patch de test uniquement en occlusion matérielle réutilisable.
3. **Si l’intégration Unity est demandée.** Instances groupées près ou mesh de groupe. Proxy de surface si accessible. LOD conserve densité et silhouette, test culling de patch répété. Banc alluvial avec champs de support et de courant si fournis. Finir bords irréguliers vers sable, terre ou liquide.
4. **Vérifie le résultat spécifique dans Blender.** Comparer hauteurs, vides et lecture du courant sans pavage. Détecter galets suspendus en clay.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
