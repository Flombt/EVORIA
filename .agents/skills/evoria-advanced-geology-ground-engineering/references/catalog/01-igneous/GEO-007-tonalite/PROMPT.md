# GEO-007 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Tonalite** dans EVORIA. Ouvre le [README de GEO-007](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,16 × 0,10 m, faces 2–6 mm par grain cible. Plutonique à quartz et plagioclase, pauvre en feldspath alcalin selon niveau de classification. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Faire une mosaïque claire à plagioclases et ports sombres en groupes clairsemés. Choisir quelques plages de quartz sans clivage qui se poursuivent d’une face à l’autre.
2. **Prépare ses variantes et sa matière.** Face fraîche grise ou crème selon spécimen, liseré d’altération fin et irrégulier. Plagioclase légèrement mat et quartz vitreux distinct. Réserver les motifs d’orthose rose à l’échantillon qui les atteste.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Témoin collision désactivée et matériau à échelle partagée. Contrôler compression de la petite fraction sombre. Afficher comme lithologie propre. Un mélange avec granite requiert une limite de corps ou une provenance de clastes.
4. **Vérifie le résultat spécifique.** Refuser d’étiqueter une photo de plutonite grise à la seule couleur. Comparer les phases à GEO-004.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
