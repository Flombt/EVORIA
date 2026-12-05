# GEO-092 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravillon fin 4–8 mm** dans EVORIA. Ouvre le [README de GEO-092](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** Subdivision catalogue dans pebbles Wentworth, b 4–<8 mm. Patch 0,60 × 0,60 m. GEO-001/GEO-051 ou parent de sentier, matrice GEO-117. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Générer trois familles de clastes asymétriques, distribuer avec espace minimum variable. Baker la hauteur des groupes et garder quelques grains d’arête au premier plan.
2. **Prépare ses variantes et sa matière.** Dense peu enterré, bord clairsemé et taches appuyées dans fines. Sommet, flanc et interstices donnent des normales stables. Garder la taille du motif quand le matériau passe en tiling.
3. **Si l’intégration Unity est demandée.** Terrain Layer ou patch léger, collision du terrain. Vérifier mémoire et mips face aux meshes de groupe. Taches d’accumulation et bord d’éclaircie du chemin, variation de densité couplée à la terre.
4. **Vérifie le résultat spécifique dans Blender.** Compter classes au réglet et regarder le bord. Écarter espacement de grille et normal dominante après transition.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
