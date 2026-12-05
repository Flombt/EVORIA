# GEO-094 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravier grossier 16–32 mm** dans EVORIA. Ouvre le [README de GEO-094](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** b 16–<32 mm dans pebbles, patch 0,90 × 0,65 m. GEO-001, GEO-037 ou autre roche du bassin, liens GEO-089 GEO-134. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Former une population irrégulière qui conserve masques d’enterrés. Travailler avec substrat sous-jacent dans le fichier, n’exporter que le patch utile.
2. **Prépare ses variantes et sa matière.** Amas grossier ouvert et bord de gravier tassé à demi enfoui. Relief vrai pour les plus saillants, atlas de normal des éclats et matrice distincte. Lumière de contact observée en Unity.
3. **Si l’intégration Unity est demandée.** Instances ou mesh groupé près, matériau plus loin, collider du sol. Mesurer ombres du lot et biais de transition. Berges et creux érodés du chemin, répartition en amas discontinus et bords moins denses.
4. **Vérifie le résultat spécifique dans Blender.** Regarder contacts, taille, apparition des mips et absence de marche d’un patch.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-14](../../../validation/scenarios.md#rg-14), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
