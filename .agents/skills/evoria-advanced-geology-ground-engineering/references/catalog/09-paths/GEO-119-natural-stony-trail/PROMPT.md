# GEO-119 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier caillouteux naturel** dans EVORIA. Ouvre le [README de GEO-119](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon 3,0 × 1,7 m, pierres b cibles 20–140 mm. GEO-094/GEO-096/GEO-085 selon provenance, matrice GEO-117. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter le relief de matrice d’abord, enfoncer des pierres irrégulières et réserver quelques saillies portantes. Produire un bord plus couvert.
2. **Prépare ses variantes et sa matière.** Suite mixte avec cailloux sectionnés et un passage sur sol plus meuble. Continuité de grain avec site. Masque terre–pierre par hauteur réelle et UV non étirées des fragments. Garder matériau audio de contact.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Colliders des seules grosses saillies gênant la capsule ou proxy stable du sol, LOD des amas intégré. Mesurer marche. Chemin de pente, cailloux concentrés aux affleurements et zones d’érosion. Appliquer exclusions des pieds et racines à la densité.
4. **Vérifie le résultat spécifique.** Refuser pavage régulier et chocs de caméra aux seuls grains. Tester passage latéral et sens montée/descente.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-22](../../../validation/scenarios.md#rg-22), [RG-36](../../../validation/scenarios.md#rg-36), [RG-37](../../../validation/scenarios.md#rg-37), [RG-38](../../../validation/scenarios.md#rg-38) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
