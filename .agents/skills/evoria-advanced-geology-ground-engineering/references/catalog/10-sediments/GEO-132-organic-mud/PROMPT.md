# GEO-132 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Vase organique** dans EVORIA. Ouvre le [README de GEO-132](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Patch 1,1 × 0,8 m, texture et fraction organique vérifiées, profondeur visible cible 1–8 cm. Dépôt fin mêlé de matière organique, comparer GEO-131 et GEO-138. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Faire une masse fine peu rugueuse entre microdébris. Créer bords irréguliers plus fermes et petites dépressions, ne pas simuler une dynamique non demandée.
2. **Prépare ses variantes et sa matière.** Vase saturée et bord en séchage partiel, état sombre et zone plus minérale. Moduler mat vs film humide, masque des restes organiques, éviter noir pur et highlights artificiels. Eau optique externe.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Terrain Layer et patch souple visuel. Collider d’interface terrain, aucune géométrie mobile sans cas fluides. Bassin, marais analogue en hors courant fort. N’implanter qu’en secteur avec rétention et indices de dépôt documentés.
4. **Vérifie le résultat spécifique.** Vérifier profondeur apparente et non ajoutée à la physique. Différencier vase, limon et tourbe en coupe.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-20](../../../validation/scenarios.md#rg-20), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-30](../../../validation/scenarios.md#rg-30) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
