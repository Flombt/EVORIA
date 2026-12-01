# GEO-032 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Siltite** dans EVORIA. Ouvre le [README de GEO-032](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,19 × 0,14 × 0,09 m avec lamines cibles 1–6 mm si présentes. Roche à fraction limoneuse dominante selon référentiel, comparer GEO-033 GEO-131. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter peu de ressauts de lit dans un volume encore cohésif. Séparer fines différences d’érosion et plis éventuels de la structure interne.
2. **Prépare ses variantes et sa matière.** Massive et finement laminée selon deux témoins retrouvés. Grain visuel très fin. Normal douce, masques de lit et de dépôt humide indépendants. Garder des UV orientées le long du lit dominant.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** HDRP/Lit opaque et témoin. Sujet LOD1 garde lit dominant, collider global du module seulement. Banc fin en alternance documentée. Décliner des fragments uniquement comme portion de talus, avec dépôt fin séparé.
4. **Vérifie le résultat spécifique.** Vérifier qu’il n’y a pas de gros grains de grès ni de plaques régulières d’ardoise. Comparer siltite et limon meuble.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
