# GEO-008 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Pegmatite granitique** dans EVORIA. Ouvre le [README de GEO-008](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Hôte 0,55 × 0,38 × 0,28 m, filon cible 5–16 cm, cristaux choisis centimétriques. Hôte GEO-001 ou GEO-002, quartz GEO-051 et feldspath GEO-054. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Modéliser un corps tabulaire irrégulier qui traverse l’hôte via partition volumique. Distribuer cristaux emboîtés dans le corps, avec alignement local seulement s’il est attesté.
2. **Prépare ses variantes et sa matière.** Contact franc, filon pincé, éclat traversant montrant hôte et quartz interstitiel. Deux matériaux parents à échelles indépendantes. Bake le contact et veiller aux tangentes des zones d’intersection. Escaliers de clivage à garder s’ils cassent le contour.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Module lié à l’hôte ou matériau avec masque structurel. LOD garde limite du filon. Collision continue sur le bloc hôte. Ancrer dans le socle, puis décliner un bloc détaché cohérent avec le même filon et autoriser la roche encaissante requise.
4. **Vérifie le résultat spécifique.** Rejeter les cristaux transparents collés sur une seule tranche. Vérifier la jonction par une coupe et un tour du témoin.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-43](../../../validation/scenarios.md#rg-43) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
