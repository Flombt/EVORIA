# SOIL-045 — Terre à microdépressions

**Profil · P0**

Employer le champ de drainage NAT-07. La dépression humide fournit un analogue quand une retenue existe à l’échelle de la parcelle. [NAT-07-09](../../../evoria-terrain-erosion/references/catalog/NAT-07-09/README.md) · [NAT-07-18](../../../evoria-terrain-erosion/references/catalog/NAT-07-18/README.md)

## Contexte et échelle

Replat ou pente très faible. Sur 1 à 2 m, relever des cuvettes de profondeur et taille variables, et noter exutoire ou caractère fermé.

## Géométrie, matière et variante

- **Structure.** Creuser des profils concaves asymétriques, avec rebord émoussé et fines dans le secteur de ralentissement. Leur position suit le relief.
- **PBR.** Relier rugosité et rétention aux fines et à la durée d’humidité. Les points hauts gardent un contraste plus sec selon le témoin.
- **Variante.** Prévoir microdépression drainée ou pouvant retenir de l’eau selon le fournisseur.

## Implantation et contrôle

Publier cote basse, pentes et les appuis par taxon. En cas de retenue, exposer séparément limite d’eau. À vue basse, lire le trajet des fines et les différences d’ombre qui résultent de la géométrie.

**Contrôle V2.** Vérifier le fond des microdépressions et leurs dépôts de fines. Comparer au même éclairage à travers l’indentation, de la bordure au bas.

## Prompt individuel

> Creuse quelques microdépressions dans un même support de terre. Affecte à chacune soit un exutoire soit une retenue identifiée, puis distribue les fines d’après le ralentissement local. Inspecte relief et transitions humides en rasant. Livre la source éditable en MODEL_ONLY selon le standard de la bibliothèque Ground.

[Géométrie granulaire](../granular-geometry-and-aggregates.md) · [États de surface](../moisture-and-surface-states.md) · [Contrat modulaire](../modular-surface-contract.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
