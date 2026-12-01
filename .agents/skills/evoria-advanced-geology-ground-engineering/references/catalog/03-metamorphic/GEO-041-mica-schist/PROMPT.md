# GEO-041 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Micaschiste** dans EVORIA. Ouvre le [README de GEO-041](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,24 × 0,16 × 0,08 m, feuillets mm et marches cm ciblées. Schistosité riche en micas GEO-056 ou GEO-057 selon témoin. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Mettre en place empilement de plans faiblement déformés et déchirures étagées visibles en bord. Sculpter le relief secondaire en suivant la schistosité.
2. **Prépare ses variantes et sa matière.** Domaine riche en mica et plage à quartz, face fraîche et altérée. Reflets des micas localisés et filtrés au mip. Orienter leur rugosité le long des lames, conserver variation à lumière mobile.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** LOD maintient le nombre de grosses marches visibles au profil. Collider simplifié en une surface accessible si nécessaire. Utiliser talus schisteux ou roche mère correspondante. Rotations limitées en place, fragments libres selon appui et gravité.
4. **Vérifie le résultat spécifique.** Refuser paillettes uniformes et lissage de toutes les arêtes. Comparer le débit à GEO-043 et GEO-044.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
