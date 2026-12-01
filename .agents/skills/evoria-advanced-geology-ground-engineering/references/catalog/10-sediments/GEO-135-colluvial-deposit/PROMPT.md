# GEO-135 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Dépôt colluvial** dans EVORIA. Ouvre le [README de GEO-135](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Emprise cible 2,8 × 1,9 m, clastes b 0,02–0,30 m et matrice dépendant du versant. GEO-096/GEO-063, sol GEO-110 ou GEO-113 selon parent. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Former lobe dissymétrique ou remplissage de creux selon topographie. Intégrer clastes partiellement enfouis, tri non uniforme et apports de fines.
2. **Prépare ses variantes et sa matière.** Pied de pente à matrice dominante et lentille plus grossière sous rupture locale. Matériau mixte issu du parent. Raccord de hauteur dans matrice et UV locales sur saillies. Éviter boue peinte sur tous les grains.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Terrain et patch à collision simplifiée, gros éléments séparés pour culling. Mesurer masques et variantes. Sous versant d’origine, épaisseur relative adaptée au creux et zones d’évitement du trajet. Garder logique de transfert.
4. **Vérifie le résultat spécifique.** Comparer au banc fluvial et à l’éboulis ouvert. Vérifier raccord à la zone source et absence de tri arbitraire.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-39](../../../validation/scenarios.md#rg-39) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
