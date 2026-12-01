# GEO-057 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Biotite** dans EVORIA. Ouvre le [README de GEO-057](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Paillettes cibles 0,7–6 mm dans hôte, 0,05 m en macro. Mica sombre de GEO-001 GEO-037 GEO-041 selon spécimen. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Former plaquettes sombres sectionnées obliquement, certaines s’écaillent au bord. Distribuer en groupes cohérents avec l’hôte.
2. **Prépare ses variantes et sa matière.** Paillettes compactes, petite zone liée à la foliation et cassure à faces mates. Reflets brefs et mats contrôlés à échelle réelle. Pas de metallic ni de noir bouché. Bake nervures au lieu de coques superposées.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau hôte à masque et approximation stable au mip. Aucun composant runtime autonome. Insérer comme composant, orienter avec la foliation si hôte gneissique. Choisir variante altérée selon témoin.
4. **Vérifie le résultat spécifique.** Comparer muscovite et biotite au même angle. Refuser la répétition de ronds noirs sur tous les grains.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-01](../../../validation/scenarios.md#rg-01), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
