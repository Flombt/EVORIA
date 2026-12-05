# SOIL-030 — Terre saturée

**État paramétrique · P2**

NAT-10 fournit saturation et transition en bord de flaque. Relier une eau visible à son fournisseur WAT. [NAT-10-04](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-04/README.md) · [NAT-10-11](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-11/README.md)

## Contexte et échelle

Dépression d’un sol saturé selon état valide ou témoin déclaré. Sur 1 à 2 m, relever cote et limites de rétention.

## Géométrie, matière et variante

- **Structure.** Continuer la matrice et ses microreliefs de part et d’autre de la limite. Réserver les zones remplies au liquide indépendant.
- **PBR.** Régler la matière saturée et le film d’interface séparément. Préserver la PBR minérale et les grains émergents.
- **Variante.** Passer de saturé à submergé selon cote et élévation évaluée, avec fenêtrage local.

## Implantation et contrôle

Publier empreinte de saturation et contrainte par taxon. Dissocier surface plantable et cote WAT. Vérifier que le niveau et les matières se raccordent aux dépressions physiques du site.

**Contrôle V2.** Garder la cote du liquide et l’appui du sol séparés. En macro, comparer grains encore émergents, fines mouillées et limites d’un vrai film.

## Prompt individuel

> Reprends une poche de sol saturée. Forme le fond porteur au même datum que la cote WAT et fais varier réponse du solide et présence d’eau dans des composants séparés. Inspecte la partie exposée et les appuis de rive. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[États de surface](../moisture-and-surface-states.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Contrat modulaire](../modular-surface-contract.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
