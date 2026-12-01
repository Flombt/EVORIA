# GEO-051 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Quartz laiteux** dans EVORIA. Ouvre le [README de GEO-051](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Fragment 0,09 × 0,06 × 0,04 m, éclats cibles 2–15 mm. Quartz massif, composant GEO-059 et certains GEO-077. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire fragment massif à conques et éclats irréguliers. Réserver forme prismatique développée à un autre témoin sourcé.
2. **Prépare ses variantes et sa matière.** Opaque nuageux et localement plus translucide selon épaisseur. Masques de zones troubles, bords satinés vitreux, valeur claire mesurée en neutre. Relief fin au bake, transmission limitée si observée.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau parent et fragments proches. Pas de collision individuelle pour petits éclats. LOD conserve contours à conques. Associer au filon ou au fragment d’origine déclaré. L’angle de pose suit la forme et l’appui, pas l’orientation d’un cristal imaginé.
4. **Vérifie le résultat spécifique.** Refuser blanc écrêté et émissif. Comparer à GEO-052 à épaisseur et exposition égales.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-11](../../../validation/scenarios.md#rg-11) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
