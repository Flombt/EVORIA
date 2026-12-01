# GEO-087 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Pierre de gué** dans EVORIA. Ouvre le [README de GEO-087](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 0,62 × 0,43 × 0,22 m, hauteur émergée selon niveau. GEO-067 ou GEO-086, converti en traversée test. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire sommet en pente faible irrégulière, base de deux appuis et faces usées. Éviter tablier artificiel et pierre de même taille partout.
2. **Prépare ses variantes et sa matière.** Trajet à deux ou trois pierres asymétriques lors du test, assets distincts. Retopo les surfaces jouables et garder normal fine distincte. Paramétrer état mouillé selon immersion sans modifier la géométrie de marche.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Collider de marche simplifié avec test pentes, petit seuil de marche et absence de collision flottante. Comparer stats Player. Position et pas validés en contexte avec hydro et caméra. Prévoir retour de trajet avant et après variation de niveau, avec marge de sécurité du jeu.
4. **Vérifie le résultat spécifique.** Rejeter bord raide invisible ou capsule bloquée. Vérifier montée, mouvement latéral et sortie de l’eau.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-36](../../../validation/scenarios.md#rg-36), [RG-38](../../../validation/scenarios.md#rg-38) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
