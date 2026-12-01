# GEO-130 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sable fin** dans EVORIA. Ouvre le [README de GEO-130](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Wentworth 0,125–<0,25 mm, coupon 0,90 × 0,70 m, rides cible 2–12 cm si témoin. Fraction détritique du bassin, GEO-129/GEO-131 aux limites. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter rides interrompues localisées avec bifurcations rares et crêtes arrondies. Garder plages lisses entre elles. Baker grains fins.
2. **Prépare ses variantes et sa matière.** Surface calme lisse et variante avec rides observées au site choisi. Mips doux, height des rides séparée du micrograin. Moduler film humide au creux selon fournisseur, orientation UV cohérente avec rides.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Étendue Terrain Layer et patch de rides inspectables, collider de sol, benchmark LOD à ras. Bassins peu profonds ou plages compatibles. Ne pas imposer rides dans toute zone calme ni déduire le courant d’une texture générée.
4. **Vérifie le résultat spécifique.** Comparer échelle et relief à GEO-129 et regarder sans eau puis immergé. Rejeter vagues répétées de même amplitude.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-11](../../../validation/scenarios.md#rg-11), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
