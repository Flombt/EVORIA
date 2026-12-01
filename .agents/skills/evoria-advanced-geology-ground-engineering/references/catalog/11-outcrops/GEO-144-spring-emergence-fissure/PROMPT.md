# GEO-144 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Fissure de résurgence** dans EVORIA. Ouvre le [README de GEO-144](README.md), puis les méthodes nécessaires. [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Module 2,5 × 1,9 × 1,3 m, ouverture cible 8–28 cm à recaler avec le fournisseur d’eau. Socle jointé GEO-139, matière GEO-001 proposée, GEO-035 seulement sous autre profil compatible. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire vraie fissure avec lèvres distinctes, sections plausibles, point d’émergence et chenal aval. Maintenir les retouches de repère d’eau indépendantes.
2. **Prépare ses variantes et sa matière.** Fente à sortie simple et en deux branches si cohérentes avec la fracture du site. Rendu de pierre humide guidé par masque d’exposition et niveau réel. Sédiment ou masque de dépôt uniquement si la source compatible est documentée.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Module roche et collider du solide. Le fournisseur eau pilote surface et débit. LOD garde ouverture utile en vue rapprochée. Source sous le sommet, ouvrir sur thalweg aval sans second relief. Transmettre repère, coordonnées de source et altitude de la section aux fluides.
4. **Vérifie le résultat spécifique.** Vérifier série d’altitudes et inspection de l’ouverture au ras, pas de sortie imprimée ou de dépôt systématique.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-03](../../../validation/scenarios.md#rg-03), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-32](../../../validation/scenarios.md#rg-32), [RG-40](../../../validation/scenarios.md#rg-40) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
