# GEO-082 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet gneissique rubané** dans EVORIA. Ouvre le [README de GEO-082](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 87 × 58 × 35 mm. GEO-037 et potentiellement GEO-038 suivant provenance. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un champ de foliation dans le galet avant troncature arrondie. Garder de légers reliefs différentiels là où présents.
2. **Prépare ses variantes et sa matière.** Bandes larges traversantes et bande fine localisée, même parent. Orienter normal et masques dans le repère du galet. Diminuer le contraste de peau si la perte est observée, sans teinte arbitraire.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Instance ou patch, filtrer fines bandes au mip sans effacer les principales. Aucune collision par galet. Bassin métamorphique validé, ou provenance allogène documentée pour une autre vallée. Éviter un mélange gratuit avec des galets granitiques.
4. **Vérifie le résultat spécifique.** Faire tourner le claste et comparer à GEO-037. Écarter rayures copiées dans l’espace monde des instances.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-24](../../../validation/scenarios.md#rg-24) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
