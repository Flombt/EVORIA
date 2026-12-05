# GEO-099 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravier mêlé au sable** dans EVORIA. Ouvre le [README de GEO-099](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** Patch 1,1 × 0,80 m, sable 0,0625–<2 mm et b cible 5–35 mm. Matrice GEO-129/GEO-130 et fractions GEO-092–GEO-095. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer matrice sableuse et petits chenaux d’inflexion, coloniser les interstices de clastes par plages plutôt qu’un bruit partout.
2. **Prépare ses variantes et sa matière.** Gravier dominant à fines protégées et lentilles sableuses avec rive irrégulière. Appliquer surfaces multi-grains ancrées en mètres, filtre propre des normales et rugosité plus douce du sable humide selon preuve.
3. **Si l’intégration Unity est demandée.** Patch hybride à premier plan et Terre/Terrain Layer plus loin. Collider de surface, benchmark du mélange et de la couche humide. Uniquement zones de dépôt appropriées, orientation de microformes selon site. Niveau d’eau et reflets fournis par fluides.
4. **Vérifie le résultat spécifique dans Blender.** Vue du bord et au-dessus, vérifier tris locaux et pas de grain isolé au-dessus du sable.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-39](../../../validation/scenarios.md#rg-39). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
