# GEO-092 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravillon fin 4–8 mm** dans EVORIA. Ouvre le [README de GEO-092](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** Subdivision catalogue dans pebbles Wentworth, b 4–<8 mm. Patch 0,60 × 0,60 m. GEO-001/GEO-051 ou parent de sentier, matrice GEO-117. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Générer trois familles de clastes asymétriques, distribuer avec espace minimum variable. Baker la hauteur des groupes et garder quelques grains d’arête au premier plan.
2. **Prépare ses variantes et sa matière.** Dense peu enterré, bord clairsemé et taches appuyées dans fines. Sommet, flanc et interstices donnent des normales stables. Garder la taille du motif quand le matériau passe en tiling.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Terrain Layer ou patch léger, collision du terrain. Vérifier mémoire et mips face aux meshes de groupe. Taches d’accumulation et bord d’éclaircie du chemin, variation de densité couplée à la terre.
4. **Vérifie le résultat spécifique.** Compter classes au réglet et regarder le bord. Écarter espacement de grille et normal dominante après transition.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
