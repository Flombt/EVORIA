# GEO-048 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Serpentinite** dans EVORIA. Ouvre le [README de GEO-048](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,11 m, veines cibles 2–15 mm si présentes. Transformation de roche ultramafique en assemblage à serpentines. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un volume irrégulier à domaines verts distribués suivant la fabrique observée. Faire traverser les veines dans les plans appropriés.
2. **Prépare ses variantes et sa matière.** Massive patinée, fissurée à remplissage identifié et coupe fraîche. Éclat cireux local ou surface mate altérée, conserver taches fines au bake. Aucune identification de remplissage par teinte seule.
3. **Si l’intégration Unity est demandée.** Matériau parent et témoin, slots selon texture réelle. LOD préserve la cartographie de veines lisibles. Uniquement profil ultramafique transformé documenté. Exclure les lacs blancs et veines d’un granite générique de comparaison.
4. **Vérifie le résultat spécifique dans Blender.** Refuser le marbre vert poli générique. Comparer GEO-042 sur fabrique et source de minéraux.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-03](../../../validation/scenarios.md#rg-03), [RG-08](../../../validation/scenarios.md#rg-08). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
