# GEO-151 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Roche à dépôts minéraux de ruissellement** dans EVORIA. Ouvre le [README de GEO-151](README.md), puis les méthodes nécessaires. [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Face 0,90 × 0,62 m, traces cibles de 2–12 cm de largeur selon observation. GEO-070/GEO-141 avec chimie du dépôt vérifiée, GEO-035, GEO-036 seulement si attestés. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Tracer réseau de lignes suivant géométrie et pente, l’interrompre aux surfaces qui divergent. Modéliser relief uniquement pour croûte visible.
2. **Prépare ses variantes et sa matière.** Trace effilée en surface et petit dépôt en relief si preuve source distincte. Overlay découplé avec masque de relief, porosité et teinte. Ne pas coder ligne d’immersion dans l’albédo. Reflet de l’eau externe.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau optionnel ou decal mesh adapté, comparer pass et culling. Collider de roche. LOD conserve une croûte saillante si significative. Source ou paroi si écoulement et dépôt attestés. Maintenir masque éditable et jumeau sans dépôt. L’état humide ne fixe pas une composition de précipité.
4. **Vérifie le résultat spécifique.** Lire la continuité de chemin et le statut chimique. Vérifier absence de trace remontante et dépôt arbitraire sur granite.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-10](../../../validation/scenarios.md#rg-10), [RG-25](../../../validation/scenarios.md#rg-25), [RG-27](../../../validation/scenarios.md#rg-27), [RG-31](../../../validation/scenarios.md#rg-31), [RG-32](../../../validation/scenarios.md#rg-32) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
