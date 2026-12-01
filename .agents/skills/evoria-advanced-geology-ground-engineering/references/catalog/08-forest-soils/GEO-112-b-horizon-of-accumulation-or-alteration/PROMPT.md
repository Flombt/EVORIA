# GEO-112 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Horizon B d'accumulation ou transformation** dans EVORIA. Ouvre le [README de GEO-112](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe 0,80 × 0,55 m, épaisseur, limites et agrégats mesurés. GEO-110, GEO-111 en dessus si présents et matériau C GEO-113. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire structure du pédon choisi, blocs anguleux ou autre morphologie conforme. Rendre gradients et poches à vraie profondeur de coupe.
2. **Prépare ses variantes et sa matière.** Deux sections éclairées du même profil, variant rédox si autre profil identifié. Masques distincts des revêtements et de la matrice. Bake pores fins et joints de peds, relief réel pour les volumes visibles.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Coupe modulaire à collider continu où accessible, material layer seulement si exposition probable. Pas de collision par agrégat. Placer dans coupe artificielle légitime du laboratoire ou berge érodée cohérente. Garder profondeur et continuité adjacentes.
4. **Vérifie le résultat spécifique.** Vérifier caractère diagnostique et éviter B orange uniforme assigné à tout sol. Les contacts et racines restent cohérents.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-33](../../../validation/scenarios.md#rg-33) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
