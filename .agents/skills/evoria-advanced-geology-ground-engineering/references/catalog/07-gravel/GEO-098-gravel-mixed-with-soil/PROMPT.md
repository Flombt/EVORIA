# GEO-098 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravier mélangé à terre** dans EVORIA. Ouvre le [README de GEO-098](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** Patch 1,0 × 0,80 m, b cible 4–25 mm et fraction émergée variable. GEO-092/GEO-094 et matrice GEO-110/GEO-117. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Masquer la hauteur de la matrice et ensevelir des grains à profondeur variable, garder poche de pierre dégagée et transition litière.
2. **Prépare ses variantes et sa matière.** Tassé à grains peu saillants, décompacté en bord et amincissement vers sol nu. Mélange de normal/height en espace commun, conserver fine matrice entre clastes. Tag gravier ou terre selon dominance du contact.
3. **Si l’intégration Unity est demandée.** Terrain Layer, patch proche en bord et test de pas. Aucun collider par claste, mesurer coutures et fréquence de détails. Sentier fréquenté sur profil local, contraste du centre et des bords localisé. Réutiliser humidité et ombres du projet.
4. **Vérifie le résultat spécifique dans Blender.** Au ras, vérifier qu’aucun halo du gravier ne flotte au-dessus. Rejouer marche et humidité graduelle.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-38](../../../validation/scenarios.md#rg-38). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
