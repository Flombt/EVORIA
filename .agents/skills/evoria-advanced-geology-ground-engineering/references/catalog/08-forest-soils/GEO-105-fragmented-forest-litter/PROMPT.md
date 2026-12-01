# GEO-105 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Litière fragmentée** dans EVORIA. Ouvre le [README de GEO-105](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Éprouvette 1 × 1 m, fragments cibles 2–35 mm selon sources d’organes. Dérive GEO-103/GEO-104 vers fraction organique GEO-106. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer miettes, nervures cassées et fragments fibreux selon témoin, conserver réseau de vides. Transition en coupe O supérieur vers partie plus fine.
2. **Prépare ses variantes et sa matière.** Poches dominées par feuille ou aiguille, débris d’écorce localisés si source GEO-150. Bake détail de fragments et matériau fin sans ombres peintes. Moduler détails selon degré de décomposition, état humide séparé.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Patch proche avec quelques vrais fragments, texture lointaine et collider terrain. Vérifier tri et stabilité des fins détails. Sous-bois avec apport réel des feuilles/aiguilles correspondantes. À la bordure, transition sinueuse et mélange avec terre.
4. **Vérifie le résultat spécifique.** Refuser terre brune 'bruit' et feuille verte entière. Comparer quantités de tissus encore lisibles au témoin.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-39](../../../validation/scenarios.md#rg-39) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
