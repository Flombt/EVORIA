# GEO-148 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Pierre à lichens crustacés** dans EVORIA. Ouvre le [README de GEO-148](README.md), puis les méthodes nécessaires. [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Bloc 0,50 × 0,36 × 0,28 m, colonies cibles 1–12 cm à vérifier sur taxon. GEO-072 ou GEO-067 et lichen saxicole crustacé identifié. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Définir plages à bords irréguliers, zones disjointes et microrelief physiquement attaché. Réserver petit relief géométrique à colonie atteignant la silhouette et justifiée.
2. **Prépare ses variantes et sa matière.** Colonie isolée et coexistence de deux morphologies uniquement si sources compatibles. Overlay distinct appliqué par masque aux UV du vrai support. Base Color, normal et rugosité propres au thalle. Vérifier transitions et coût decal versus masque.
3. **Si l’intégration Unity est demandée.** Masque plutôt que objets par îlot. Collision du seul support, mips préservant contours principaux sans scintillement. Trait de station défini par flore, contexte d’illumination et roche adaptés à l’espèce. Éviter saturation de colonies dans chaque face.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier que l’état désactivé restitue la roche, pas de foliacé et pas de couches opaques épaisses en bord.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-17](../../../validation/scenarios.md#rg-17), [RG-27](../../../validation/scenarios.md#rg-27), [RG-33](../../../validation/scenarios.md#rg-33). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
