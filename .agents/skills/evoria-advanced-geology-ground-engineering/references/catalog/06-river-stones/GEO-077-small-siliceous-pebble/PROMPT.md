# GEO-077 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Petit galet siliceux** dans EVORIA. Ouvre le [README de GEO-077](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 38 × 25 × 17 mm, b mesuré. GEO-051 ou GEO-001 selon dépôt. Contraste GEO-083. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter bombement et pan d’appui plats mais irréguliers. Réserver une arête résiduelle courte et quelques creux d’usure.
2. **Prépare ses variantes et sa matière.** Trapu usé, subarrondi avec pan et quartzifère choisi. Matière liée au parent, patine douce. Grain compressé au bake sans revêtement brillant. Garder deux projections pour le profil.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Petites instances ou patch. Pas de collider par galet. LOD passe au relief de surface selon pixels réels. Assortir à la provenance du bassin, interstices du banc et humidité du bord. Utiliser densité liée à la carte d’écoulement et dépôt.
4. **Vérifie le résultat spécifique.** Vérifier l’axe intermédiaire, les contacts de groupe, lecture humide et sèche au même cadre.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-08](../../../validation/scenarios.md#rg-08), [RG-11](../../../validation/scenarios.md#rg-11), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
