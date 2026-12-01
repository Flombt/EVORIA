# GEO-040 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Migmatite** dans EVORIA. Ouvre le [README de GEO-040](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,32 × 0,22 × 0,15 m, domaines clairs cibles 1–8 cm. Socle métamorphique de haut grade. Comparer GEO-037 et filon GEO-008. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire rubans et poches claires connectés, discontinuités et plis asymétriques sur un volume. Échantillonner une zone où domaines diffus et nets coexistent.
2. **Prépare ses variantes et sa matière.** Lenticulaire et plissé, avec test continu ou ramifié selon la coupe. Masques couplés au champ de déformation, grains clairs et sombres séparés. Orienter microrelief de la partie foliée dans son repère.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** LOD garde grandes limites et troncatures, slot partagé si une carte suffit. Collision d’assemblage hôte. Uniquement profil de haut grade documenté. Continuer les plis au raccord sans aligner les pièces au hasard.
4. **Vérifie le résultat spécifique.** Vérifier que le motif traduit des domaines de roche. Écarter le marbré peint ou une simple veine rectiligne répétée.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-33](../../../validation/scenarios.md#rg-33) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
