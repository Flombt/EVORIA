# GEO-085 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gros caillou de torrent** dans EVORIA. Ouvre le [README de GEO-085](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 260 × 185 × 120 mm. GEO-001/GEO-037 ou parent source en amont et GEO-086. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Combiner pans de choc et usure partielle, garder un creux taillé et plusieurs axes distincts. Former une base d’appui inclinable.
2. **Prépare ses variantes et sa matière.** Plus fraîche, plus émoussée et appui partiellement enfoui dans gravier. Bake contraste de peau, quartz résiduel et arêtes fraîches si présentes. Échelle UV identique à la roche mère.
3. **Si l’intégration Unity est demandée.** Petit collider seulement si obstacle de trajet et taille utile, sinon proxy du lit. Mesurer ombre/densité au premier plan. Placer en amont et rapides associés à source de claste, distinguer zones mobilisables et amas d’appui par profil. Données de courant environnementales.
4. **Vérifie le résultat spécifique dans Blender.** Contrôler contact et ne pas plaquer cette classe en grille dans tout le torrent. Comparer à GEO-077 et GEO-086.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-35](../../../validation/scenarios.md#rg-35), [RG-36](../../../validation/scenarios.md#rg-36). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
