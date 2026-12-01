# GEO-106 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Humus forestier sombre** dans EVORIA. Ouvre le [README de GEO-106](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Éprouvette 1 × 1 m, couche visible cible 1–8 cm selon profil du témoin. Fraction organique fine et/ou horizon mêlé GEO-110 selon profil. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire agrégats terreux irréguliers et quelques microfibres au-dessus d’un champ d’épaisseur. Conserver creux de tassement locaux.
2. **Prépare ses variantes et sa matière.** Sombre agrégé, humidité sous pied de rocher et litière fine réversible. Définir base sombre avec variations de valeur et roughness matrice/organique. Contraste minéral visible. Laisser les pores fins au bake.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Terrain Layer et patch de coupe si exposé. Collisions terrain, aliasing des alvéoles en marche. Sous-bois sous couvert, transition litière et sol nu. Contrôler drainage, pas de noir ajouté par hypothèse de pH.
4. **Vérifie le résultat spécifique.** Comparer à GEO-110 et GEO-138. Rejeter noir bouché, aplats sans agrégats et confusion tourbe.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-27](../../../validation/scenarios.md#rg-27) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
