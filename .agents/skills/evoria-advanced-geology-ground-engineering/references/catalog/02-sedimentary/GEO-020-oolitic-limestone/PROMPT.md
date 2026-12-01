# GEO-020 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Calcaire oolithique** dans EVORIA. Ouvre le [README de GEO-020](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,16 × 0,12 × 0,08 m, ooïdes autour du mm sur témoin choisi. Calcaire à ooïdes et ciment, comparer GEO-019 et GEO-030. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un champ volumique de grains arrondis à tailles voisines, tranchés dans le même espace que le bloc. Réserver enveloppes aux coupes lisibles.
2. **Prépare ses variantes et sa matière.** Ciment très fermé et face partiellement déchaussée si le témoin l’atteste. Bake micro-grains et contrastes entre coupe et grain arrondi. Garder la texture mate et les raccords d’arête au UV.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau de roche et témoin. Mips contrôlés à distance pour éviter le moiré de points. Pas de collision par ooïde. Caler la patine sur affleurement oolithique documenté. Grains inclus, aucun scatter de billes libres.
4. **Vérifie le résultat spécifique.** Refuser les perles espacées et répétitives, les anneaux sur toutes les faces et le changement de diamètre entre vues.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-11](../../../validation/scenarios.md#rg-11) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
