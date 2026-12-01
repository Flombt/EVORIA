# GEO-022 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Calcaire dolomitique** dans EVORIA. Ouvre le [README de GEO-022](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,11 m avec macro de la frontière, si présente. Calcaire avec composante dolomitique, GEO-019/GEO-023 comme comparateurs. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Scinder un domaine carbonaté fin et un domaine recristallisé selon témoin. Donner des ruptures naturelles, sans bord de couleur en relief forcé.
2. **Prépare ses variantes et sa matière.** Frais homogène ou mosaïque de remplacement, variantes conditionnées au spécimen. Configurer matière continue et micro-texture différentielle zonée. Échantillonner une zone altérée séparément de la coupe.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau et éprouvette de comparaison, UV calibrés en mètres. Collisions suivant l’asset consommateur. Limiter à l’unité carbonatée choisie, possibilité de variation graduelle si documentée.
4. **Vérifie le résultat spécifique.** Comparer à GEO-023 et traiter la teneur minérale comme à vérifier si seul un visuel est disponible.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
