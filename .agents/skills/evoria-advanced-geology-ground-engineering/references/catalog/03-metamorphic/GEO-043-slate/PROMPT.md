# GEO-043 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Schiste ardoisier** dans EVORIA. Ouvre le [README de GEO-043](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,25 × 0,17 × 0,04 m, plaques et éclats de différents rapports d’axes. Roche fine métamorphique à clivage ardoisier, matière GEO-101. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer plaques issues de plans voisins, casser irrégulièrement leur pourtour et marquer quelques délaminations courtes. Ajouter la variation de tranche en géométrie.
2. **Prépare ses variantes et sa matière.** Plaque nette, plaque avec bord effrité et pile basse dissymétrique. Matière fine mate claire ou sombre selon témoin. Normal directionnelle discrète. Rotations UV liées au clivage, contrôle du contraste humide.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** LOD garde le chant mince et les décollements majeurs. Collider simplifié pour dalle praticable, aucun par éclat. En place, garder le champ de clivage. En talus, conserver familles d’orientation et épaisseurs sans empiler comme une pile de tuiles.
4. **Vérifie le résultat spécifique.** Inspecter chant et clivage oblique si litage présent. Refuser un galet aplati arrondi à la place du débit.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
