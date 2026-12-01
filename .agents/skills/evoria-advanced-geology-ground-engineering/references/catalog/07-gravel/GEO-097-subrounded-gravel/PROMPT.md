# GEO-097 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravier subarrondi** dans EVORIA. Ouvre le [README de GEO-097](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** b cible 6–35 mm, échantillon 0,70 × 0,50 m. Parent clastique du bassin, GEO-092/GEO-093/GEO-094 selon taille. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Mélanger formes à rayons variables avec rares pans conservés. Ne faire aucune déformation périodique universelle.
2. **Prépare ses variantes et sa matière.** Variante riche en clastes trapus et variante à plusieurs rapports d’axes selon lot témoin. Micro-normal plus douce aux coins, variations de teinte par parent séparées. Contrôler reflet mouillé et transitions d’échelle.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Bake la plus petite fraction, meshes groupés proche, collision de surface continue. Former amas du banc et du chemin remanié avec fines en interstice, sans transformer tous les clastes en sphères.
4. **Vérifie le résultat spécifique.** Comparer avec GEO-096 à granulométrie égale, éviter aspect gravier manufacturé et scintillement aléatoire.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-08](../../../validation/scenarios.md#rg-08), [RG-12](../../../validation/scenarios.md#rg-12), [RG-24](../../../validation/scenarios.md#rg-24), [RG-37](../../../validation/scenarios.md#rg-37) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
