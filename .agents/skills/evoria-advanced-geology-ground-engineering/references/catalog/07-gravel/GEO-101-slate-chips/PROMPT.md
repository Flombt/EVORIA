# GEO-101 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Éclats de schiste** dans EVORIA. Ouvre le [README de GEO-101](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md)

**Échelle et matériau parent** Éclats a 12–65 mm, b 7–32 mm, c 2–8 mm cibles. GEO-043, possible GEO-041 si intitulé source dérivé documenté. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer un jeu de plaquettes cassées à bords irréguliers. Répartir familles de grandes faces parallèles seulement localement et garder des recouvrements plausibles.
2. **Prépare ses variantes et sa matière.** Amas orienté en bas de talus et bord diffus à axe diversement posé. UV de chant en mètres, réflectance orientée du matériau parent. Bake les plus petites délaminations.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Mesh groupé et relief au loin, collider général. LOD1 protège chant rare et densité discrète. Talus ardoisier ou apport local justifié. Assurer cohérence avec pendage voisin et appui de gravité.
4. **Vérifie le résultat spécifique.** Rejeter écailles rondes, pile de tuiles et aplatissement identique de chaque grain. Contrôler marche et ombres.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-04](../../../validation/scenarios.md#rg-04), [RG-12](../../../validation/scenarios.md#rg-12), [RG-35](../../../validation/scenarios.md#rg-35), [RG-37](../../../validation/scenarios.md#rg-37) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
