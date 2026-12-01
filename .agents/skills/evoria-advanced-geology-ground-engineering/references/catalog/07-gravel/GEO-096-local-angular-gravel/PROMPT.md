# GEO-096 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gravier anguleux local** dans EVORIA. Ouvre le [README de GEO-096](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** b cible 5–40 mm selon coupe et histogramme. Parent de l’affleurement GEO-001/GEO-139 ou équivalent. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Scinder petits volumes par les plans du parent. Réutiliser une famille de géométries d’éclat et une variation de pointe qui ne s’aligne pas universellement.
2. **Prépare ses variantes et sa matière.** Éclats fines, prismes de rupture et pièces plus trapues conformes au parent. Même grain minéral que l’hôte. Distinguer quelques arêtes fraîches et mats du pan. Masques UV de côté sans étirement.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Patch ou quelques instances, pas de collision individuelle. Mesurer rendu proche des arêtes et aliasing. Pied d’affleurement et baisse de densité en s’éloignant du point source, suivant topographie. Choisir enfoncement en matrice locale.
4. **Vérifie le résultat spécifique.** Opposer aux coins arrondis GEO-097 et vérifier correspondance lithologique visuelle et coupe.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-10](../../../validation/scenarios.md#rg-10), [RG-12](../../../validation/scenarios.md#rg-12), [RG-15](../../../validation/scenarios.md#rg-15), [RG-39](../../../validation/scenarios.md#rg-39) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
