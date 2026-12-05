# GEO-043 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Schiste ardoisier** dans EVORIA. Ouvre le [README de GEO-043](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,25 × 0,17 × 0,04 m, plaques et éclats de différents rapports d’axes. Roche fine métamorphique à clivage ardoisier, matière GEO-101. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer plaques issues de plans voisins, casser irrégulièrement leur pourtour et marquer quelques délaminations courtes. Ajouter la variation de tranche en géométrie.
2. **Prépare ses variantes et sa matière.** Plaque nette, plaque avec bord effrité et pile basse dissymétrique. Matière fine mate claire ou sombre selon témoin. Normal directionnelle discrète. Rotations UV liées au clivage, contrôle du contraste humide.
3. **Si l’intégration Unity est demandée.** LOD garde le chant mince et les décollements majeurs. Collider simplifié pour dalle praticable, aucun par éclat. En place, garder le champ de clivage. En talus, conserver familles d’orientation et épaisseurs sans empiler comme une pile de tuiles.
4. **Vérifie le résultat spécifique dans Blender.** Inspecter chant et clivage oblique si litage présent. Refuser un galet aplati arrondi à la place du débit.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
