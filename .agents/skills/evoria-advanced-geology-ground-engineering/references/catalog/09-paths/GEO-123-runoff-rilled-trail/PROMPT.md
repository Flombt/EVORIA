# GEO-123 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier à ornière de ruissellement** dans EVORIA. Ouvre le [README de GEO-123](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 3,8 × 1,8 m, rigoles cibles 2–8 cm largeur et 1–3 cm profondeur. GEO-117/GEO-118 et dépôts GEO-131/GEO-135 selon profil. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Tracer le chemin de descente sur la surface, creuser des profils asymétriques et ajouter éventails fins aux sorties si plausibles.
2. **Prépare ses variantes et sa matière.** Rigole unique et deux branches avec petits seuils documentés. Masque de sédiments et d’humidité lié aux creux, normal de faible profondeur avec positions de vrai relief pour grandes rigoles.
3. **Si l’intégration Unity est demandée.** Terrain/patch en mesh lorsque la rigole exige relief, collision plane localement adaptée à la marche. Aucune spline eau jouée depuis la fiche. Incorporer à topographie locale et au profil hydro. Vérifier qu’aucune portion affichée comme écoulement ne remonte le relief global.
4. **Vérifie le résultat spécifique dans Blender.** Sonder altitude du thalweg et prendre vue au ras de la pente. Refuser incision de largeur et de profondeur constantes.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-22](../../../validation/scenarios.md#rg-22), [RG-23](../../../validation/scenarios.md#rg-23), [RG-26](../../../validation/scenarios.md#rg-26), [RG-36](../../../validation/scenarios.md#rg-36). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
