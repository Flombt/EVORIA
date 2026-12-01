# GEO-059 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Veine de quartz** dans EVORIA. Ouvre le [README de GEO-059](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Hôte 0,50 × 0,36 × 0,29 m, épaisseur de corps 1–6 cm cible. Remplissage quartz GEO-051 dans GEO-001 GEO-002 ou GEO-037. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Partitionner par une courbe ou nappe de coupe volumique. Fracturer l’ensemble avec le même outil. Capturer masque d’hôte, largeur et extrémités.
2. **Prépare ses variantes et sa matière.** Pincement, branchement et veine recoupée avec décalage géométriquement cohérent. Deux phases contrastées, bake de peau altérée et de l’interface en continuité. Normales cohérentes entre bords, aucun double maillage coplanaire.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** LOD conserve trace de bord et matériau jusque dans les mips. Collider unique de la forme hôte. Maintenir raccord sur blocs d’un même faciès. Réutiliser dans GEO-071 et GEO-081 avec abrasion distincte.
4. **Vérifie le résultat spécifique.** Tourner le bloc et faire une coupe. Écarter le ruban qui s’arrête sur la tranche voisine sans cause.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
