# GEO-072 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc à patine altérée** dans EVORIA. Ouvre le [README de GEO-072](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 0,78 × 0,54 × 0,43 m, bord altéré cible mm–cm local. GEO-001 et GEO-066 ou autre parent à cortex attesté. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Définir profondeur variable de peau dans un champ distance et éroder localement. Casser tard pour exposer la tranche, retoucher les lambeaux de bord.
2. **Prépare ses variantes et sa matière.** Croûte peu épaisse, zones écailleuses et cœur ouvert sur une rupture récente. Matériau cœur/cortex lié à la tranche en 3D. Ne pas réutiliser l’état mouillé ou un masque de mousse pour figurer l’altération intrinsèque.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** LOD conserve les bords qui coupent l’éclat, bake microcroûte, collider proche du cœur stable. Les faces exposées portent l’altération observée. Le pied peut être sali et plus humide via masques séparés.
4. **Vérifie le résultat spécifique.** Contrôler la présence de peau sur côtés et coupe. Refuser salissure uniforme ou sel blanc arbitraire.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-27](../../../validation/scenarios.md#rg-27) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
