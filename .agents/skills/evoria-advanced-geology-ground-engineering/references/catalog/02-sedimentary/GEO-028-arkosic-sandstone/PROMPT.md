# GEO-028 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Grès arkosique** dans EVORIA. Ouvre le [README de GEO-028](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,10 m, grains cibles 0,3–1 mm. Grès feldspathique, composants GEO-054 GEO-055, contraste GEO-102. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Générer des grains subanguleux discrets dans un ciment continu. Sculpter une cassure qui déchausse quelques grains sans rendre le bloc meuble.
2. **Prépare ses variantes et sa matière.** Variantes à matrice plus ou moins visible issues du même site sourcé. Utiliser une teinte de feldspath contrastée seulement si attestée, macro-normal et mips calibrés pour les grains. Ne pas peindre des cristaux plutoniques.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau partagé, relief micro au bake. Aucune collision par grain. Mesurer perte de lisibilité due à la compression. Profil gréseux avec niveau feldspathique, et apports issus de ce niveau seulement si cartographiés.
4. **Vérifie le résultat spécifique.** Refuser granite rose et arène meuble comme substituts. Identifier grains, matrice puis échelle au zoom.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-11](../../../validation/scenarios.md#rg-11) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
