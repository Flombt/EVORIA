# GEO-093 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravillon moyen 8–16 mm** dans EVORIA. Ouvre le [README de GEO-093](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** b 8–<16 mm dans pebbles, patch 0,75 × 0,55 m. GEO-096 ou GEO-097 pour origine/forme, matrice adaptée. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter deux distributions de formes sans interchanger les couches. Utiliser multi-échelle et variations d’enfouissement par cellule.
2. **Prépare ses variantes et sa matière.** Faciès anguleux, subarrondi et patch de bord avec matrice graduelle. Coupler patine et arêtes au parent, bake contraste de grains sans remplir tous les espaces d’AO. Vérifier la normal à ras du sol.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Quelques instances groupées à proximité, matériau au loin. Aucun collider par grain, mesurer effet de la transition sur pixels. Mélanger sur indices de provenance et respecter lisière imbriquée. La classe est réservée à la densité prévue dans le profil.
4. **Vérifie le résultat spécifique.** Vérifier stabilité des contours au passage LOD, axes b et différenciation des deux origines.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
