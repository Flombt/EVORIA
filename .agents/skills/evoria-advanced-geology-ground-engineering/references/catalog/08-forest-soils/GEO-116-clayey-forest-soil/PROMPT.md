# GEO-116 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sol argileux forestier** dans EVORIA. Ouvre le [README de GEO-116](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Patch 1 × 1 m, classe texturale mesurée et fissures cibles 0,5–8 mm si documentées. Substrat argileux de GEO-110/GEO-112, lien GEO-100 et GEO-133. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter blocs/peds aux contacts cohérents et fissures irrégulières non systématiques. Cibles de fissures à confirmer par témoin.
2. **Prépare ses variantes et sa matière.** Terrain agrégé humide et état local séché avec réseau distinct seulement si preuves. PBR séparer peau humide, matrice, fines et profondeur du relief. Garder le vrai volume des plus grandes fissures visibles au rasant.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Layer et patch statique de dessiccation si demandé. Pas de collision de chaque motte, contrôleur sur enveloppe. Réserver au profil de drainage et substrat adaptés, gérer eau et boue circulante dans interface fluides.
4. **Vérifie le résultat spécifique.** Vérifier que variante humide conserve relief logique sans craquelure héritée partout. Comparer à GEO-133 qui est un dépôt boueux.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26), [RG-30](../../../validation/scenarios.md#rg-30), [RG-37](../../../validation/scenarios.md#rg-37) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
