# GEO-056 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Muscovite** dans EVORIA. Ouvre le [README de GEO-056](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Paillettes cibles 1–8 mm en roche, carnet 0,05 m pour macro. Mica dans GEO-008 et GEO-041 selon assemblage. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Former lamelles irrégulières alignées par fabrique de l’hôte, quelques sorties visibles à l’arête avec pas variable.
2. **Prépare ses variantes et sa matière.** Feuillets affleurants, livre plus épais documenté dans pegmatite et micas fins de schiste. Rugosité directionnelle contrôlée seulement sur masque de mica, filtrer les paillettes au mip. Bake les minuscules plans de rupture.
3. **Si l’intégration Unity est demandée.** Fondu en normal/roughness au loin. Suivre triangles et aliasing des lamelles proches, pas de collider individuel. Phase discrète ou plaquette dans hôte compatible. Humidité externe sans changer la couleur de la phase de façon globale.
4. **Vérifie le résultat spécifique dans Blender.** Refuser glitter omniprésent. Vérifier que l’éclat se déplace avec la lumière et s’éteint hors angle.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-08](../../../validation/scenarios.md#rg-08), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
