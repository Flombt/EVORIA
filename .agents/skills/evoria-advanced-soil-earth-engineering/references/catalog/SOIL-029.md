# SOIL-029 — Terre humide après pluie

**État paramétrique · P1**

Consommer abri, mouillage et séchage de NAT-10 en appliquant les paramètres propres à la matrice. [NAT-10-10](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-10/README.md) · [NAT-10-19](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-19/README.md)

## Contexte et échelle

Patch après pluie, à l’échelle de la parcelle et du contact. Prendre en compte ruissellement, rebord et éventuelle ombre de pluie.

## Géométrie, matière et variante

- **Structure.** Conserver la structure exposée, traiter les dépôts de fines visibles et les points de rétention liés aux creux.
- **PBR.** Régler assombrissement et réflectance locale aux contacts d’après le témoin. Exposer le film auprès des systèmes propriétaires.
- **Variante.** Décliner exposition libre, sous couvert ou après début de ressuyage.

## Implantation et contrôle

Conserver pose déterministe et déclarer les zones réceptrices ou les exclusions réellement nécessaires. Comparer nuances et rugosités entre grains émergents et terre protégée à exposition constante.

**Contrôle V2.** Distribuer rétention et film selon le drainage. Comparer le niveau de rugosité et la lecture des grains émergents dans la zone de contact après pluie.

## Prompt individuel

> Prépare un état après pluie du maître existant. Distribue rétention et film dans les creux connectés et les contacts entre pierres et terre, puis compare un secteur abrité et un secteur exposé. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[États de surface](../moisture-and-surface-states.md) · [PBR métrique](../pbr-microrelief-and-scale.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
