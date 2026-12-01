# GEO-046 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Marbre** dans EVORIA. Ouvre le [README de GEO-046](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,25 × 0,18 × 0,12 m, grains cibles mm dans une variante saccharoïde. Carbonate métamorphisé, comparer GEO-019 et GEO-058. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire mosaïque cristalline et éventuelle veine traversante structurale. Sculpter quelques grains détachés et des plans compacts.
2. **Prépare ses variantes et sa matière.** Frais saccharoïde, altéré mat, avec veine seulement si référence. Diélectrique, éclairage blanc contrôlé. Tester translucence superficielle si justifiée par épaisseur, garder une version opaque de référence.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Témoin et matériau. Bake la mosaïque, conserver fracture dominante et arêtes. Collision du bloc d’usage. Réserver au banc métamorphique carbonaté justifié, sans distribuer du marbre en éclats décoratifs dans tous les sols.
4. **Vérifie le résultat spécifique.** Comparer quartzite et calcaire à neutralité de lumière et confirmer l’identité de la roche en plus du nom commercial.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
