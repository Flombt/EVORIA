# GEO-003 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Granite rose** dans EVORIA. Ouvre le [README de GEO-003](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,11 m avec domaines 3–10 mm. Granite à feldspath potassique, GEO-054 et GEO-001. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Définir des feldspaths potassiques en domaines tabulaires imbriqués, quartz interstitiel et ponctuation de biotite. Ouvrir un angle de cassure d’apparence claire.
2. **Prépare ses variantes et sa matière.** Domaine pâle à feldspaths espacés et domaine plus chaud à feldspaths groupés. Isoler le rose dans les phases qui le portent. Échantillonner une zone fraîche à lumière neutre. Diminuer le contraste des roses dans la patine si la photo le montre.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau partagé, repère RGB sous même exposition que GEO-001. Aucune collision dédiée au matériau. Employer uniquement dans une unité/faciès cartographié ou un échantillon de collection. La teinte locale se décline par phase, jamais par teinture d’instance uniforme.
4. **Vérifie le résultat spécifique.** Refuser la dérive vers un grès rouge ou un rocher rose monochrome. Contrôler aussi les hautes lumières des grains clairs.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
