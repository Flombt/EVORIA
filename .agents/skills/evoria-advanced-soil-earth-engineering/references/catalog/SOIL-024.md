# SOIL-024 — Terre naturellement tassée

**État paramétrique · P1**

GEO-117 définit le sentier de terre tassée. Utiliser son principe de relief réduit pour une compaction naturelle si la station le justifie. [GEO-117](../../../evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-117-compacted-earth-trail/README.md)

## Contexte et échelle

Zone d’appui ou de tassement naturel, coupon de 1 à 2 m. Consigner ce qui cause le tassement et sa profondeur observable.

## Géométrie, matière et variante

- **Structure.** Réduire graduellement la hauteur et le nombre de pores ouverts, préserver les petits fragments durs qui saillent et les microirrégularités des marges.
- **PBR.** Moduler roughness et orientation de la peau par compaction et humidité. Garder la texture de fond du même profil.
- **Variante.** Décliner compaction diffuse ou centre plus dense. Les empreintes localisées exigent un contexte d’appui.

## Implantation et contrôle

Mettre à jour support évalué et masque de recouvrement, en gardant la zone de passage utilisable si elle existe. Lire en travers le passage continu de la matrice compacte à la matrice structurée.

**Contrôle V2.** Contrôler en coupe la fermeture graduelle des pores. À lumière constante, comparer centres tassés, marges granuleuses et têtes minérales persistantes.

## Prompt individuel

> Utilise la méthode GEO-117 pour aplanir sélectivement le relief de la matrice. Laisse quelques clastes rigides en émergence et vérifie que la zone tassée conserve sa microstructure en vue rasante. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [États de surface](../moisture-and-surface-states.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
