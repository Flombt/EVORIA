# GEO-012 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Andésite** dans EVORIA. Ouvre le [README de GEO-012](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,20 × 0,15 × 0,10 m, phénocristaux cibles 1–4 mm si présents. Volcanite intermédiaire. Comparer GEO-010 et GEO-013. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire une matrice serrée puis incruster peu de cristaux primaires avec contours partiels. Réserver les lamines ou vacuoles aux échantillons qui en portent.
2. **Prépare ses variantes et sa matière.** Variante porphyrique à phénocristaux visibles et surface plus uniformément fine d’un second témoin. Masquer phénocristaux discrets dans l’espace objet, normal fine, patine de bord plus mate. Bake sur une cible qui conserve un éclat tranchant près de l’œil.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau parent opaque, peu de slots, planches comparées avec l’échantillon de dacite. Couverture volcanique choisie ou clastes dérivés de celle-ci. Éviter de substituer la teinte grise à l’origine du bloc.
4. **Vérifie le résultat spécifique.** Refuser de reconnaître andésite à la teinte seule. Examiner espacement, taille et morphologie des phénocristaux.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
