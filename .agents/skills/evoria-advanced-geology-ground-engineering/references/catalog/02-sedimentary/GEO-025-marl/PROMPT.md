# GEO-025 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Marne** dans EVORIA. Ouvre le [README de GEO-025](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,26 × 0,17 × 0,10 m, fragments de talus cibles 5–30 mm. Mélange carbonaté et argileux dans un banc distinct. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Façonner un témoin cohérent avec zones à effritement local autour d’un joint. Préparer un patch d’écailles courtes réutilisable séparément si demandé.
2. **Prépare ses variantes et sa matière.** Banc compact, matériau friable en lisière et fines humides en masque. Matériau mat sec, moduler assombrissement et rugosité sur matrice humide. Petites fines au bake, écailles à silhouette en mesh.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau parent et échantillon. Collider global si profil accessible, LOD du patch préserve masse et contact. Talus sédimentaire compatible, fines au pied. Employer une pente cohérente et un test humide sans écoulement duplicatif.
4. **Vérifie le résultat spécifique.** Vérifier différence avec craie et argilite en coupe. Éviter terre humide uniforme et lamines plaquées.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10), [RG-26](../../../validation/scenarios.md#rg-26), [RG-30](../../../validation/scenarios.md#rg-30) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
