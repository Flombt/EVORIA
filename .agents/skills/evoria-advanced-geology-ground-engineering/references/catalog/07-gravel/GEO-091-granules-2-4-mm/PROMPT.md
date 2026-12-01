# GEO-091 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Granules 2–4 mm** dans EVORIA. Ouvre le [README de GEO-091](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** Classe Wentworth 2–<4 mm, patch comparatif 0,40 × 0,40 m. Grains de GEO-001/GEO-051 ou parent local. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Utiliser une distribution bornée et un champ de densité. Générer peu de grains sur la bordure pour le rendu macro, baker la majorité à hauteur physique.
2. **Prépare ses variantes et sa matière.** Fin bien trié et granules mêlés de fines pour comparaison de densité. Normal et height à échelle mesurée. Garder petites valeurs de relief stables aux mips. Différencier vide et grain par clarté graduelle.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Terrain Layer/patch à hauteur faible, groupe instancié facultatif en macro. Aucun collider par grain. Mesurer stabilité et détail. Sentier ou berge avec dépôt approprié, accumuler dans quelques poches par masques de terrain.
4. **Vérifie le résultat spécifique.** Vue avec règle, vérifier axe b et partition avec GEO-092. Refuser microgalets de taille œuf, scintillement et bruit d’ombre.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
