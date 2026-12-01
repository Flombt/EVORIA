# GEO-013 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Dacite** dans EVORIA. Ouvre le [README de GEO-013](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,21 × 0,15 × 0,10 m, phénocristaux cibles 1–5 mm sur témoin porphyrique. Volcanite intermédiaire à felsique. Comparer GEO-012 et GEO-014. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer matrice continue et phénocristaux partiellement résorbés si observés. Découper accroc et fissure traversant sans aligner les cristaux par défaut.
2. **Prépare ses variantes et sa matière.** Frais porphyrique, variant plus compact et plage patinée à la périphérie. Différencier feldspath et quartz sur une base fine. Isoler la bande altérée sans éclaircir toute la matrice. UV et bakes vérifier un grain coupé sur deux pans.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Limiter le relief micronique au matériau. Maintenir le contraste de grandes phases au mip selon la photo quantitative. Profil volcanique avec unité dacitisée identifiée et associations limitées au site choisi.
4. **Vérifie le résultat spécifique.** Refuser le granite miniature uniforme ou la classification fondée sur le rose. Vérifier même lumière que l’andésite.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
