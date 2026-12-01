# GEO-075 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Amas de blocs imbriqués** dans EVORIA. Ouvre le [README de GEO-075](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Emprise 2,8 × 2,2 m, blocs cibles 0,35–1,15 m. GEO-063/GEO-068, matrice GEO-135 et éboulis GEO-136. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Composer pièces indépendantes en partant de trois appuis. Réserver cavités et réduire les intersections irréalistes via vérification Blender de recouvrement.
2. **Prépare ses variantes et sa matière.** Amas ouvert en pied, groupes serrés au ravin et petit lot de raccord. Se servir de matériaux parents partagés et masques de patine propres à l’exposition. Garder lumière réelle dans les vides.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Cellule de culling par amas. Colliders pour volumes principaux ou enveloppe composite suivant accès, mesure set de scènes. En ravin ou au pied de la pente, densité suivant rupture source et pente. Sédiments et litière s’accumulent en poches, surface d’appui respectée.
4. **Vérifie le résultat spécifique.** Inspecter dessous et vues obliques. Refuser fusion monolithique, rangement pyramidal, volumes pendus ou invisible collider de vide.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-13](../../../validation/scenarios.md#rg-13), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-39](../../../validation/scenarios.md#rg-39) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
