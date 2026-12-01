# GEO-084 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet sombre compact** dans EVORIA. Ouvre le [README de GEO-084](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 80 × 55 × 36 mm. GEO-010 en bassin volcanique, GEO-032 dans profil sédimentaire qualifié ou autre parent distinct. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Fabriquer forme arrondie à pans bas, contraste de bords, petite zone fraîche où le grain dépend du parent.
2. **Prépare ses variantes et sa matière.** Basalte compact sombre et alternative fine sédimentaire seulement si chaque témoin est sourcé. Matière faible valeur mais lisible en diffuse. Caler rugosité sèche et humide, pas de matériau unique noir pour toutes les variantes.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Instance et matériau parent par lot, limiter shader si pas de contribution humide mesurée. Sans collider individuel. Lier provenance avant de choisir la densité. Adapter la forme à la pente et au socle correspondant.
4. **Vérifie le résultat spécifique.** Comparer sombre sec/rasant sous réglages identiques et vérifier choix lithologique expliqué.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08), [RG-24](../../../validation/scenarios.md#rg-24), [RG-26](../../../validation/scenarios.md#rg-26) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
