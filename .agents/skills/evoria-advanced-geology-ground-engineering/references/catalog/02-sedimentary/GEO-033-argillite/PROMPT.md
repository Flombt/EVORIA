# GEO-033 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Argilite** dans EVORIA. Ouvre le [README de GEO-033](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,20 × 0,14 × 0,09 m, lamines de l’ordre du mm à vérifier. Roche argileuse consolidée. Comparer GEO-032 et GEO-043. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Conserver une masse fine. Disposer fractures de tailles progressives et faiblesses locales au lit si observées. Bonne lisibilité de l’émoussé sec.
2. **Prépare ses variantes et sa matière.** Témoin massif et variant à débit attesté, sans imposer de fissilité générale. Matériau mat à grain peu résolu, masque humidité lié à l’exposition et à la matière. Bake empreintes seulement si leur origine est sourcée.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Module continu ou témoin. Les fines du débit restent par patch, collider unique si accessible. Unité sédimentaire fine, cohésion de surface intégrée au relief. Accumulations d’argile meuble restent à part.
4. **Vérifie le résultat spécifique.** Comparer au clivage traversant de GEO-043 et aux fissures de boue sèche GEO-133.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-30](../../../validation/scenarios.md#rg-30) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
