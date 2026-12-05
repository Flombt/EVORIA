# SOIL-025 — Terre à croûte fine

**État paramétrique · P1**

Réutiliser la matrice de la station. GEO-115 documente la possibilité d’une croûte pour un sol fin. [GEO-115](../../../evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-115-silty-forest-soil/README.md)

## Contexte et échelle

État après battance ou durcissement superficiel documenté, avec épaisseur locale mesurée ou cible déclarée. Coupon de 0,25 à 1 m.

## Géométrie, matière et variante

- **Structure.** Former une peau fine discontinue qui couvre certains agrégats. Marquer une lèvre à la transition et au moins un endroit où apparaît la terre meuble en dessous.
- **PBR.** Caler la teinte et rugosité de la peau sur son état, souvent plus lisse dans les zones battues.
- **Variante.** Régler couverture et épaisseur avec exposition et état de restructuration.

## Implantation et contrôle

Déclarer surface portante et où une croûte fine bloque les ancrages d’une espèce dépendante du profil. Contrôler le profil de peau en solide. Sa rupture se voit dans son épaisseur et son contact.

**Contrôle V2.** Éclairer les bords de la croûte en rasante et comparer la peau compactée à la matrice fine sous-jacente. Caler épaisseur et ouverture d’après le témoin.

## Prompt individuel

> Sur une matrice fine, construit une peau de battance par plaques connectées à la topographie. Expose ponctuellement la terre sous-jacente et vérifie à ras du sol la discontinuité de leurs bords. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [États de surface](../moisture-and-surface-states.md) · [PBR métrique](../pbr-microrelief-and-scale.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
