# GEO-093 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravillon moyen 8–16 mm** dans EVORIA. Ouvre le [README de GEO-093](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** b 8–<16 mm dans pebbles, patch 0,75 × 0,55 m. GEO-096 ou GEO-097 pour origine/forme, matrice adaptée. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter deux distributions de formes sans interchanger les couches. Utiliser multi-échelle et variations d’enfouissement par cellule.
2. **Prépare ses variantes et sa matière.** Faciès anguleux, subarrondi et patch de bord avec matrice graduelle. Coupler patine et arêtes au parent, bake contraste de grains sans remplir tous les espaces d’AO. Vérifier la normal à ras du sol.
3. **Si l’intégration Unity est demandée.** Quelques instances groupées à proximité, matériau au loin. Aucun collider par grain, mesurer effet de la transition sur pixels. Mélanger sur indices de provenance et respecter lisière imbriquée. La classe est réservée à la densité prévue dans le profil.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier stabilité des contours au passage LOD, axes b et différenciation des deux origines.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
