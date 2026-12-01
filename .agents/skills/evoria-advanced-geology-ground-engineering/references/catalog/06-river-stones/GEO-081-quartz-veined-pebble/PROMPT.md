# GEO-081 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet à bande de quartz** dans EVORIA. Ouvre le [README de GEO-081](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 81 × 50 × 36 mm, filon cible 2–6 mm. GEO-059 dans parent GEO-001 ou GEO-037, forme inspirée de GEO-079. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Appliquer un filon courbe dans le volume avant le lissage par abrasion. Scinder une discrète lèvre s’il y a différentiel attesté.
2. **Prépare ses variantes et sa matière.** Veine oblique traversante, bifurcation courte et largeur variable. Quartz et roche parent distincts. Échelle des phases inchangée autour du galet. Baker la continuité de la veine aux UV.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** LOD garde corps du filon antialiasé, pas de collider individuel. Tester reflet humide sans surbrillance. Réserver au bassin à filons. Les zones les plus claires doivent apparaître sporadiquement aux côtés des galets simples.
4. **Vérifie le résultat spécifique.** Tour complet et comparaison à GEO-059. Refuser trait net collé sur le dessus sans raccord.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
