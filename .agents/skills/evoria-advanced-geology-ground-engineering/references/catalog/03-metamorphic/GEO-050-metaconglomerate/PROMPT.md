# GEO-050 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Métaconglomérat** dans EVORIA. Ouvre le [README de GEO-050](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,38 × 0,25 × 0,18 m, clastes cibles 10–70 mm. Ancien conglomérat GEO-030 métamorphisé selon historique local. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Appliquer la même déformation aux clastes et à la matrice porteuse, varier l’intensité par domaines. Recouper en roche consolidée.
2. **Prépare ses variantes et sa matière.** Deux coupes d’un bloc et un faciès moins déformé si source locale. Masques de clastes déformés, rugosité de matrice recristallisée et détail orienté. Continuité échardes-clefs au bake.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Collider continu et LOD préserve les grandes inclusions. Vérifier qualité des coutures du matériau orienté. Unité métamorphique comprenant le banc correspondant. Aligner fabrique des modules, laisser les blocs libres suivant appuis.
4. **Vérifie le résultat spécifique.** Refuser la compression uniforme d’une texture de galets. Comparer dimensions a,b,c aux deux coupes et à GEO-030.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-13](../../../validation/scenarios.md#rg-13) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
