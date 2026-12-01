# GEO-045 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Quartzite** dans EVORIA. Ouvre le [README de GEO-045](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,24 × 0,17 × 0,12 m, grain recristallisé à mesurer. Grès quartzique protolithe plausible GEO-026, tri distinct des galets GEO-077. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer une masse soudée aux ruptures compactes et intersections minérales diffuses. Ajouter joints orientés comme le relief source.
2. **Prépare ses variantes et sa matière.** Massif frais et peau pâle ou rouillée uniquement si le spécimen le montre. Garder l’éclat vitreux granulaire local et des patines plus mates. Continuité 3D du motif, normal assez fine pour conserver la nature compacte.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Témoin parent et matériau, silhouette de joint conservée au LOD. Collision décidée par le bloc dérivé. Employer sur crête ou dans lit recevant un apport documenté du massif. Préciser le profil et l’origine des clastes.
4. **Vérifie le résultat spécifique.** Comparer grains soudés à GEO-026 et quartz massif à GEO-051. Refuser la poudre sableuse uniforme.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
