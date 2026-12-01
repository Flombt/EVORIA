# GEO-002 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Granite à gros grains** dans EVORIA. Ouvre le [README de GEO-002](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,30 × 0,23 × 0,17 m, sélection de grains de 8–20 mm. Même famille que GEO-001, feldspath GEO-054 et quartz GEO-051. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Tracer les faces de clivage de quelques feldspaths et les bords irréguliers du quartz dans un volume commun. Sculptes d’arrachement à l’échelle de grains choisis sur la cassure.
2. **Prépare ses variantes et sa matière.** Domaine régulier, domaine à feldspaths saillants et cassure mixte exposée. Exporter un masque par phase avec aspérités de grain et plage de rugosité corrélée. Bake une macro où deux grains franchissent une arête sans se répéter.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Conserver les gros reliefs de rupture au LOD1 et limiter l’alpha aux cas justifiés. Le témoin reste hors gameplay. Réserver un faciès cohérent du massif. Garder la même taille de grain sur le bloc et la dalle. Réserver la peau différentielle aux zones exposées.
4. **Vérifie le résultat spécifique.** Vérifier lignes de jonction sur trois faces et image de GEO-001 à la même échelle sans agrandir toute la texture.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
