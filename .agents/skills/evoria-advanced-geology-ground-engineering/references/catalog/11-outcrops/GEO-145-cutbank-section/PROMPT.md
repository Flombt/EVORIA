# GEO-145 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Berge érodée en coupe** dans EVORIA. Ouvre le [README de GEO-145](README.md), puis les méthodes nécessaires. [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Module 3,0 × 1,5 × 1,0 m, profondeurs/horizons repris du pédon. GEO-110 et B/C GEO-112–113 si présents, dépôts GEO-131, GEO-137 et racines du skill arbre. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Dessiner couches à leur épaisseur relevée, sculpter ruptures et sous-cavage local, racines indépendantes par attaches sur vraie géométrie.
2. **Prépare ses variantes et sa matière.** Coupe nette et berge plus effondrée, jonction latérale à pente progressive. Masques d’horizons et grains à échelle correcte. Fusion de normales au terrain. Humidité de pied séparée des couleurs pédologiques.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Module local en mesh, collider sur zones accessibles, pas de ‘toit’ collision qui bouche un passage, pas de collider par racine fine. Relier à la rive, altitudes d’eau et terrain aval. Ne pas étendre le modèle de coupe au sous-sol non visible.
4. **Vérifie le résultat spécifique.** Vérifier épaisseurs, origine des unités et racines non traversantes. Tester niveau d’eau et vue de travers au rasant.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-16](../../../validation/scenarios.md#rg-16), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-40](../../../validation/scenarios.md#rg-40) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
