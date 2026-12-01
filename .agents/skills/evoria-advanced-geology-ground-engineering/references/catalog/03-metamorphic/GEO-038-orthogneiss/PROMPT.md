# GEO-038 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Orthogneiss** dans EVORIA. Ouvre le [README de GEO-038](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,26 × 0,18 × 0,12 m, reliques minérales mm–cm si observées. Protolithe magmatique attesté, éventuellement granitique GEO-001, comparer GEO-037. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Anisotropiser de façon variable une fabrique quartzofeldspathique. Sculpter les ruptures favorisées par la fabrique sans créer un lit sédimentaire.
2. **Prépare ses variantes et sa matière.** Fortement folié et moins déformé si deux témoins sont légendés. Faire varier la taille et la rugosité selon les domaines recristallisés décrits. Bake avec directions structurales stables entre faces.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Témoin et parent orienté, LOD garde grandes lentilles. Collision réglée par module. Réserver au massif déclaré. Utiliser la même rotation pour les modules joints, rotation libre seulement pour les clastes isolés.
4. **Vérifie le résultat spécifique.** Vérifier justification du protolithe. Refuser un granite transformé par un seul étirement global.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
