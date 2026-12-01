# GEO-015 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Dolérite** dans EVORIA. Ouvre le [README de GEO-015](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,23 × 0,16 × 0,12 m, lecture de lattes millimétriques sous macro. Intrusion mafique subvolcanique, comparaisons GEO-006 GEO-010. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Orienter un réseau de lattes dans la matrice sans transformer chaque cristal en aiguille flottante. Prévoir une transition de grain au bord du dyke si la photo le justifie.
2. **Prépare ses variantes et sa matière.** Intérieur à texture intermédiaire, bord refroidi fin si sourcé, éclat ancien. Contraster polissage de quelques faces et peau d’oxydation. Bake fins reliefs de lattes, garder les cassures anguleuses en silhouette.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Livrer témoin et matériau. Un module de dyke utilise un masque et un collider continu de l’hôte. Fournir origine intrusive distincte et limiter colonnes ou joints aux motifs attestés sur le site.
4. **Vérifie le résultat spécifique.** Comparer l’échelle de la trame à GEO-006/010. Le ruban d’un spécimen lité n’est pas obligatoire.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-03](../../../validation/scenarios.md#rg-03), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
