# GEO-117 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sentier de terre tassée** dans EVORIA. Ouvre le [README de GEO-117](README.md), puis les méthodes nécessaires. [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md)

**Échelle et matériau parent** Coupon de 2,8 × 1,6 m, surface de passage cible 0,7–1,1 m. GEO-110 et GEO-106, bord GEO-126. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Façonner couloir irrégulier épousant le relief, mettre des ondulations courtes et bords découpés. Faire la transition des agrégats au champ de densité flore.
2. **Prépare ses variantes et sa matière.** Centre tassé, bords moins fréquentés et raccord vers GEO-118. Surface de terre lissée où tassement observé. Mélanger normales de sol et litière avec masque de hauteur en mètres.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Terrain Layer et patch hybride si détail visible, collision du terrain. Relever tag terre sèche/humide. Entrée et accès, garder profil de largeur et changements de pente stables, déployer végétation décroissante vers centre.
4. **Vérifie le résultat spécifique.** Vérifier bord à 10–30 cm et parcours à hauteur d’œil. Écarter bande rectiligne contrastée et force d’ombrage à la couture.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-38](../../../validation/scenarios.md#rg-38) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
