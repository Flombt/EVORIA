# GEO-034 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Silex** dans EVORIA. Ouvre le [README de GEO-034](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,15 × 0,10 × 0,07 m, cortex cible 1–8 mm si présent. Silice microcristalline. Couplé à nodule GEO-062 et hôte GEO-024 si approprié. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Tailler conques imbriquées à bords inégaux et garder un fragment dont la peau se poursuit au revers.
2. **Prépare ses variantes et sa matière.** Éclat sombre à cortex résiduel, cœur gris et variantes de cassure après comparaison photo. Séparer cire vitre du cœur et peau mate. Bake fines ondes de fracture, aucun metallic. L’optique fait l’objet d’un test de reflets non écrêtés.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Témoin de roche et matière, arête en mesh, LOD élimine seulement fines ondulations. Pas de collision dédiée aux éclats. Placer là où un niveau à silex ou un transport local est documenté. Nodule en place via GEO-062.
4. **Vérifie le résultat spécifique.** Comparer à l’obsidienne pour origine et réponse optique. Examiner le cortex en coupe et garder un éclairage doux.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
