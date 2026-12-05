# GEO-007 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Tonalite** dans EVORIA. Ouvre le [README de GEO-007](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,10 m, faces 2–6 mm par grain cible. Plutonique à quartz et plagioclase, pauvre en feldspath alcalin selon niveau de classification. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Faire une mosaïque claire à plagioclases et ports sombres en groupes clairsemés. Choisir quelques plages de quartz sans clivage qui se poursuivent d’une face à l’autre.
2. **Prépare ses variantes et sa matière.** Face fraîche grise ou crème selon spécimen, liseré d’altération fin et irrégulier. Plagioclase légèrement mat et quartz vitreux distinct. Réserver les motifs d’orthose rose à l’échantillon qui les atteste.
3. **Si l’intégration Unity est demandée.** Témoin collision désactivée et matériau à échelle partagée. Contrôler compression de la petite fraction sombre. Afficher comme lithologie propre. Un mélange avec granite requiert une limite de corps ou une provenance de clastes.
4. **Vérifie le résultat spécifique dans Blender.** Refuser d’étiqueter une photo de plutonite grise à la seule couleur. Comparer les phases à GEO-004.

En `MODEL_ONLY`, livre le `.blend` éditable avec ses cartes intégrées, cotes, contacts et repères de pose. Configure l’aperçu de la famille et contrôle en vue 3D. Le [fond blanc et plateau blanc mat](../../../validation/white-stage.md) sert au besoin de comparer contact, macro, clay ou wireframe. Applique le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

En `FULL_PIPELINE`, pour les étapes demandées, contrôle les objets exportés et utilise les cas utiles parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07). Utilise le [benchmark](../../../unity/performance.md) ou le [rapport](../../../../assets/validation-report.template.md) si la demande les prévoit.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
