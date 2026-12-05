# SOIL-027 — Argile sèche fissurée

**État paramétrique · P1**

GEO-116 définit la matrice cohésive et GEO-133 un état humide de départ lorsqu’il s’agit d’un dépôt. [GEO-116](../../../evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-116-clayey-forest-soil/README.md) · [GEO-133](../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-133-clay-rich-mud/README.md)

## Contexte et échelle

Dessiccation documentée sur argile. Coupon de l’ordre du mètre, mesurer ou estimer ouverture et profondeur d’après l’analogue.

## Géométrie, matière et variante

- **Structure.** Découper le support en fissures principales irrégulières et branches courtes. Faire varier lèvres, parois, îlots non rompus et terminaison des fissures.
- **PBR.** Relier albédo et roughness à chaque face et à la rétention. Le fond reste visible suivant l’incidence lumineuse.
- **Variante.** Prévoir retrait débutant et avancé selon cohésion, humidité et épaisseur.

## Implantation et contrôle

Évaluer la fente réelle puis exclure une touffe dont la base chevauche une ouverture trop grande. En déplaçant la vue et la lumière, ombres et occultation changent avec la profondeur des fissures.

**Contrôle V2.** Tourner l’éclairage autour des fentes. Contrôler branches interrompues, fond et spectre d’ouvertures sur le relief réel après retrait.

## Prompt individuel

> Construis le retrait d’une matrice de GEO-116 en coordonnant ouvertures, soulèvements locaux et branches qui s’éteignent. Inspecte en solide puis sous deux angles de lumière la profondeur crédible des fissures. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [États de surface](../moisture-and-surface-states.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
