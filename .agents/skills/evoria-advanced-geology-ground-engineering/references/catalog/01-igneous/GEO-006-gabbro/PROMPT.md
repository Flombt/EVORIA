# GEO-006 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gabbro** dans EVORIA. Ouvre le [README de GEO-006](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,23 × 0,17 × 0,13 m, grains 2–9 mm. Intrusion mafique, plagioclase et pyroxène selon témoin GEO-055. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Imbriquer domaines de plagioclase irrégulièrement orientés et pyroxène sombre. Garder une tranche partiellement recoupée par la fracture du bloc.
2. **Prépare ses variantes et sa matière.** Cassure sombre translucide localement sur certains grains si source, peau gris terre et lisière de fracture. Faire lire les reflets de clivage sur quelques grains seulement. Dégrader le brillant local vers la peau mate en gardant les couleurs profondes.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau parent pour bloc et coupe, résumer micro-pics au mip. Le gabbro reste reconnaissable par sa texture même au clay puis en PBR. Limiter aux intrusions mafiques choisies. Relier les fragments à une exposition parent et paramétrer la patine des faces anciennes.
4. **Vérifie le résultat spécifique.** Refuser une matrice à texture basaltique uniforme ou une masse métallique. Opposer l’échelle de grains à GEO-010 et GEO-015.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
