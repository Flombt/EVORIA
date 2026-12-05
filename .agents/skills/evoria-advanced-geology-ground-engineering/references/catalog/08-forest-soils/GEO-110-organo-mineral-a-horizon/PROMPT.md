# GEO-110 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Horizon A organo-minéral** dans EVORIA. Ouvre le [README de GEO-110](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe 0,80 × 0,45 m, épaisseur A à mesurer par profil. Au-dessus d’E/B/C éventuels, lien GEO-106 et GEO-107. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Générer agrégats mêlés à matrice minérale, racines à partir d’attaches réelles et petites poches. Sculptures de coupe en volume léger.
2. **Prépare ses variantes et sa matière.** A riche en structure grumeleuse et A à grains plus visibles selon deux profils. Lier Base Color et roughness aux agrégats et particules, bake pores fins. Masques de litière du dessus hors couleur de coupe.
3. **Si l’intégration Unity est demandée.** Terrain Layer/patch et volume court sur coupe exposée. Collider de berge global, aucun par agrégat. Utiliser seulement visible sur sol nu ou coupe. Continuer vers zones végétalisées et parent pédologique avec masques alignés.
4. **Vérifie le résultat spécifique dans Blender.** Contrôler texture et limites, ni terre brun uniforme ni O par simple teinte. Vérifier raccord vers GEO-111 ou GEO-112 seulement si le pédon le prévoit.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
