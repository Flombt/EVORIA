# GEO-127 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bord de sentier gravier-litière** dans EVORIA. Ouvre le [README de GEO-127](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Bande 2,4 × 1,0 m, gravier b 4–20 mm et feuilles à échelle des taxons. GEO-092–GEO-094, GEO-103/GEO-105 et GEO-120. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer mélange de hauteurs, enfoncer certaines feuilles et conserver des feuilles entières en bordure puis débris autour des grains.
2. **Prépare ses variantes et sa matière.** Bord sous pluie récente, litière sèche et poche de cailloux débordante, selon sources. Blender bake relief en plusieurs strates. Contrôler atlas par type, éviter la même normal de sol sous chaque feuille.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Mesh groupe en premier plan, layer de fond. Pas de collision de chaque grain ni feuille. Mesurer alpha des bords et seuil LOD. Lisière forestière, orientation de débris selon pente, couverts et vent si pertinent. Garder les amas ponctuels.
4. **Vérifie le résultat spécifique.** Chercher halos et invisibles couches planes sous interstices. Tester transition de tag au pas et bords irréguliers.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-12](../../../validation/scenarios.md#rg-12), [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-38](../../../validation/scenarios.md#rg-38) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
