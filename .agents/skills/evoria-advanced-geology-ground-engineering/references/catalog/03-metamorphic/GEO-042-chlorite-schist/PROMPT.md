# GEO-042 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Schiste chloriteux** dans EVORIA. Ouvre le [README de GEO-042](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,15 × 0,09 m avec feuillets fins à relever. Schiste/roche foliée à chlorite confirmée, comparer GEO-041 et GEO-048. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter feuillets peu ondulés et petites interruptions. Ajouter des domaines verdâtres liés à la fabrique, clairs/sombres selon témoin.
2. **Prépare ses variantes et sa matière.** Amenée verte localisée et aspect sombre feuilleté selon deux morceaux légendés. Masque minéral non uniforme avec éclat satiné local. Épargner azur vif et veines blanches ajoutées arbitrairement.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Bake feuilletage fin, LOD conserve cisaillements de contour, collision de bloc hôte. Réserver à unité métamorphique vérifiée. Positionner les éclats de même fabrique dans sa zone de transport.
4. **Vérifie le résultat spécifique.** Comparer à la serpentinite, vérifier la foliation réelle en tranche et l’identification du minéral source.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
