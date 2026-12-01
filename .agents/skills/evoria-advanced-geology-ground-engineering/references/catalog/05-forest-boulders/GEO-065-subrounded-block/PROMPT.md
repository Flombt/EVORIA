# GEO-065 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc subarrondi** dans EVORIA. Ouvre le [README de GEO-065](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 0,72 × 0,57 × 0,43 m. GEO-001 ou GEO-037, comparer GEO-064 GEO-066. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter l’enveloppe autour de trois axes inégaux et combiner lobes et aplats résiduels. Ajouter un éclat vieux/frais dissymétrique.
2. **Prépare ses variantes et sa matière.** Profil trapu et asymétrique plus allongé avec pan restant. Microrelief et patine anisotropes par exposition. Éliminer le changement de densité UV sur les pans adoucis.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Proxy convexe simplifié qui couvre la base et LOD réduit les lobes faibles sans arrondir toute la silhouette. Pente basse ou dépôt ancien. Légers basculements selon le pan le plus porteur, garder fondation enterrée hors visibilité.
4. **Vérifie le résultat spécifique.** Refuser ellipsoïde lissé au bruit. Vérifier silhouette lisible et effet de lumière en profil à ras de terre.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
