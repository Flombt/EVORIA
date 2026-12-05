# SOIL-022 — Surface mixte à plusieurs granulométries

**Profil · P1**

Sélectionner une matrice GEO et une famille de dépôt adaptée. Les liens sont des alternatives de composition, à résoudre par station. [GEO-098](../../../evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-098-gravel-mixed-with-soil/README.md) · [GEO-099](../../../evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-099-sand-matrix-gravel/README.md) · [GEO-100](../../../evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-100-clayey-matrix-gravel/README.md) · [GEO-134](../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md)

## Contexte et échelle

Surface mélangée, patch de 1 à 2 m de côté avec classes du sable aux cailloux mesurés. Associer une ou deux tailles dominantes aux différentes zones.

## Géométrie, matière et variante

- **Structure.** Distribuer fines et clastes par zones corrélées de tri, recouvrement et dépôt, avec enclaves de matrice plus homogènes.
- **PBR.** Varier de manière cohérente albédo, rugosité et petites aspérités selon les proportions locales et le mouillage.
- **Variante.** Permettre un gradient de tri sans modifier les références et calibres des prototypes.

## Implantation et contrôle

Publier couverture grossière, surfaces dures et secteurs terreux. Valider les contacts près de leur limite. Les regroupements granulométriques suivent le relief et les conditions du dépôt.

**Contrôle V2.** Comparer l’histogramme de tailles de plusieurs poches sans élargir le mélange de lithologies. Juger le passage entre grains de matrice et clastes enchâssés.

## Prompt individuel

> Compose une surface mixte à partir d’un seul système de dépôt. Relie classes de tailles, profondeur et contours des poches de matrice au relief, puis vérifie deux coupes d’appui à travers le gradient. Livre la source éditable en MODEL_ONLY selon le standard de la bibliothèque Ground.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [Contrat modulaire](../modular-surface-contract.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
