# GEO-052 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Quartz translucide** dans EVORIA. Ouvre le [README de GEO-052](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Fragment 0,065 × 0,045 × 0,024 m, bord mince cible 2–5 mm. Quartz GEO-051 et veine GEO-059 selon provenance. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Évider visuellement par variations d’épaisseur réelles, conserver conques et facettes du fragment. Structurer quelques zones internes si la photo les montre.
2. **Prépare ses variantes et sa matière.** Bord traversant identifiable et fragment aux inclusions plus nombreuses. Employer masque d’épaisseur et test de comparaison opaque. Contenir réflexions et classer les fissures internes séparément de la normale extérieure.
3. **Si l’intégration Unity est demandée.** Essayer transmissif proche uniquement si le profil et budget le permettent. LOD opaque avec contour et valeur proches, pas de collider par éclat. Fragments ponctuels ou partie du filon. Aucune variation livrée comme quartz taillé si provenance brute.
4. **Vérifie le résultat spécifique dans Blender.** Vérifier réponse sous contre-jour et en ombre vraie sans émission ni bord lumineux artificiel.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-33](../../../validation/scenarios.md#rg-33), [RG-34](../../../validation/scenarios.md#rg-34), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
