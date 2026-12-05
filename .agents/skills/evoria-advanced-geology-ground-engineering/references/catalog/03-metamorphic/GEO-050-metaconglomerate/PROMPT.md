# GEO-050 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Métaconglomérat** dans EVORIA. Ouvre le [README de GEO-050](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,38 × 0,25 × 0,18 m, clastes cibles 10–70 mm. Ancien conglomérat GEO-030 métamorphisé selon historique local. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Appliquer la même déformation aux clastes et à la matrice porteuse, varier l’intensité par domaines. Recouper en roche consolidée.
2. **Prépare ses variantes et sa matière.** Deux coupes d’un bloc et un faciès moins déformé si source locale. Masques de clastes déformés, rugosité de matrice recristallisée et détail orienté. Continuité échardes-clefs au bake.
3. **Si l’intégration Unity est demandée.** Collider continu et LOD préserve les grandes inclusions. Vérifier qualité des coutures du matériau orienté. Unité métamorphique comprenant le banc correspondant. Aligner fabrique des modules, laisser les blocs libres suivant appuis.
4. **Vérifie le résultat spécifique dans Blender.** Refuser la compression uniforme d’une texture de galets. Comparer dimensions a,b,c aux deux coupes et à GEO-030.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-13](../../../validation/scenarios.md#rg-13). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
