# GEO-005 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Diorite** dans EVORIA. Ouvre le [README de GEO-005](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,20 × 0,14 × 0,11 m, domaines 2–7 mm. Assemblage de plagioclase et minéraux mafiques selon le témoin, GEO-055. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer des grains clairs à faces partiellement droites et cristaux sombres irréguliers imbriqués. Garder des amas irréguliers et des joints indépendants.
2. **Prépare ses variantes et sa matière.** Face fraîche contrastée et bord ancien plus diffus avec les mêmes volumes minéraux. Contraste de phase en Base Color, normal de relief limitée. Éviter les gradients aléatoires de metallic sur les minéraux foncés.
3. **Si l’intégration Unity est demandée.** Échantillon et matériau dans HDRP/Lit. Filtrer la ponctuation au mip pour garder la valeur moyenne sans scintillement. Fournir au profil une intrusion distincte. Prévoir une poussière fine et pâle si attestée, avec masque de contact séparé.
4. **Vérifie le résultat spécifique dans Blender.** Refuser le bruit poivre et sel à amplitude unique. Comparer au gabbro et observer la coupe de profil.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
