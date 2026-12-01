# GEO-067 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc tabulaire** dans EVORIA. Ouvre le [README de GEO-067](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 0,96 × 0,62 × 0,18 m. Plan de lit GEO-029 ou clivage GEO-043, granite uniquement si joints tabulaires observés. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Modéliser une plaque décentrée et gauchie. Découper crans latéraux liés aux joints et petits décollements seulement aux marges fragiles.
2. **Prépare ses variantes et sa matière.** Plat à bords cassés et dalle gauchie à deux appuis. Cartographier dans le plan structural, UV de chant à densité cohérente. Bake clivage ou sédimentation interne suivant le parent.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Collider de chemin à rampe simplifiée si accessible. LOD garde vrai chant et angles porteurs. Stabiliser par le dessous, comparer à dalle en place GEO-140. Respecter pendage pour un groupe issu d’un même banc.
4. **Vérifie le résultat spécifique.** Vérifier sur profil que le chant n’est ni parfaitement rectangulaire ni fondu au sol. Contrôler marche si utilisé en passage.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-04](../../../validation/scenarios.md#rg-04), [RG-14](../../../validation/scenarios.md#rg-14), [RG-36](../../../validation/scenarios.md#rg-36) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
