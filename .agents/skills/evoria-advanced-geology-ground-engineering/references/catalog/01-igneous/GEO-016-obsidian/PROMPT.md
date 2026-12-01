# GEO-016 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Obsidienne** dans EVORIA. Ouvre le [README de GEO-016](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,16 × 0,10 × 0,06 m, éclats cibles 5–30 mm. Verre volcanique, contexte volcanique felsique selon spécimen. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter arques de rupture et contre-courbes avec nappes concaves. Donner de la vraie épaisseur aux éclats, bords fins dont l’usure demeure visible.
2. **Prépare ses variantes et sa matière.** Éclat frais à bord fin et masse plus opaque patinée de la même provenance. Rester diélectrique. Évaluer réflexion et transmission limitée seulement si la scène le révèle et tester une approximation opaque au loin. Bake les ondes fines par cage serrée.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Mesurer aliasing des bords au LOD. Collider enveloppe le volume, aucun collider par lamelle. Comparer coût atypique du matériau avec le repli opaque. Collection volcanique et clastes d’un gisement déclaré. Garder sédiment et humidité séparés sur les faces.
4. **Vérifie le résultat spécifique.** Rejeter un miroir uniforme, de l’émission et l’aspect plastique. Vérifier le profil des cassures en clay.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-08](../../../validation/scenarios.md#rg-08), [RG-09](../../../validation/scenarios.md#rg-09), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
