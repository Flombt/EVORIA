# GEO-011 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Basalte vacuolaire** dans EVORIA. Ouvre le [README de GEO-011](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,26 × 0,18 × 0,13 m, ouvertures 2–22 mm à confirmer sur photo. Basalte à vésicules, GEO-010. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Soustraire des volumes irréguliers regroupés par domaine de porosité. Ouvrir sur des faces distinctes, conserver lèvres inégales, fond et parois internes. Contrôler épaisseur de matière résiduelle.
2. **Prépare ses variantes et sa matière.** Gradient de vésicules, bande moins poreuse et version avec remplissage documenté. Les ouvertures qui prennent la lumière restent géométriques. Bake les plus petits pores et un masque de dépôt interne séparé. Éviter l’AO pleine noire.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** LOD garde les ouvertures de silhouette. Collider enveloppe les cavités trop petites pour la capsule. Contrôler coût de la découpe et des ombres. Réserver à la portion vacuolaire d’une coulée. Eau d’un creux seulement si une forme le retient et si l’environnement est actif.
4. **Vérifie le résultat spécifique.** Comparer porosité et volume à GEO-017/018. Regarder les lèvres et la lisibilité des fonds sous lumière rase.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
