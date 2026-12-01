# GEO-118 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier de terre meuble** dans EVORIA. Ouvre le [README de GEO-118](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 2,4 × 1,5 m, mottes cibles 5–30 mm d’après texture locale. GEO-110, GEO-114 ou GEO-115 choisi, contraste GEO-117. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer empilement de petites mottes et volume du sol de relief discret, avec zones d’appui pas toutes polies.
2. **Prépare ses variantes et sa matière.** Terre friable émiettée et variante localement raffermie au même profil. Bake hautes fréquences, moduler détails de bord des mottes sans retourner le relief en Normal. Humide devient localement plus cohésif selon matrice.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Terrain Layer + îlots de mottes en patch. Collider global. Vérifier bords du patch et profil de marche. Chemin secondaire compatible, zones libres de litière irrégulières et raccord de végétation. Cibles de pente fournies par terrain.
4. **Vérifie le résultat spécifique.** Comparer GEO-117 à lumière égale. Rejeter effet sable dune et monticules de collision sous pas.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
