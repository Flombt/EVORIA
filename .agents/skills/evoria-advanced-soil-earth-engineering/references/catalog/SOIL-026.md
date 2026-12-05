# SOIL-026 — Croûte fragmentée

**État paramétrique · P1**

Choisir le parent selon le mécanisme de croûte observé. GEO-115 et GEO-116 servent de comparateurs de matrice. [GEO-115](../../../evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-115-silty-forest-soil/README.md) · [GEO-116](../../../evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-116-clayey-forest-soil/README.md)

## Contexte et échelle

Croûte rompue sur un coupon ou une bande érodée. Des fragments millimétriques à centimétriques s’enchaînent selon épaisseur et cohésion.

## Géométrie, matière et variante

- **Structure.** Tailler des plaques aplaties aux épaisseurs variables, certaines soulevées et d’autres enfoncées. Répartir les vides depuis les ruptures et conserver la matrice dans les zones ouvertes.
- **PBR.** Garder une face externe dense et des chants terreux visibles. Varier humidité et rugosité aux bords selon leur exposition.
- **Variante.** Représenter rupture récente ou fragments réincorporés. Employer SOIL-025 pour la peau intacte voisine.

## Implantation et contrôle

Tester assises portantes ou exclusions des plaques soulevées à l’échelle de l’empreinte. En macro, lire la face, le chant et le contact avec la matrice.

**Contrôle V2.** Observer l’épaisseur, les chants cassés et les fragments qui se réincorporent. Garder du grain et de vrais vides sous les bords qui se soulèvent.

## Prompt individuel

> Fragmente la peau du sol en plaques d’épaisseur crédible. Répartis l’orientation aux bords des cassures, dépose des fines dans quelques interstices et confirme leur profondeur en solide. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [États de surface](../moisture-and-surface-states.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
