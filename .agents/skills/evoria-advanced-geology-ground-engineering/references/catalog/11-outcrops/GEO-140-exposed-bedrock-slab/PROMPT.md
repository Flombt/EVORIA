# GEO-140 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Dalle de roche mère** dans EVORIA. Ouvre le [README de GEO-140](README.md), puis les méthodes nécessaires. [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md)

**Échelle et matériau parent** Dalle cible 2,6 × 1,9 × 0,38 m, épaisseur affleurante selon couverture. GEO-139 et parent GEO-001/GEO-037/GEO-026, dérivé GEO-122. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire nappe épaisse et ondulations faibles, recouper par joints cohérents avec modules. Sculpter relief proche et raccord de côté sous sol.
2. **Prépare ses variantes et sa matière.** Dalle incisée et variante à bord engazonné via partenaire flore. PBR du parent structuré et masque de contact variant selon épaisseur du terrain. Ajuster UV sur les pans inclinés sans étirement du litage.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Collider à surface réelle simplifié au passage, LOD masque seulement relief secondaire. Tester absence de marche involontaire au raccord. Sentier, clairière ou sommet avec sol mince. Protéger les poches et éviter un pavage de dalles indépendantes.
4. **Vérifie le résultat spécifique.** Vérifier la continuité avec GEO-139 et le contrôleur. Refuser une boîte plate posée ou alignée avec tous les sols par normale.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-04](../../../validation/scenarios.md#rg-04), [RG-14](../../../validation/scenarios.md#rg-14), [RG-21](../../../validation/scenarios.md#rg-21), [RG-36](../../../validation/scenarios.md#rg-36) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
