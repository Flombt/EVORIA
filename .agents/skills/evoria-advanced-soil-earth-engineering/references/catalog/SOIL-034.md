# SOIL-034 — Terre gelée ou en dégel

**État paramétrique · P2**

Relier le profil à l’état gel ou fonte de NAT-10, aux données du fournisseur météo et au matériau observé. [NAT-10-18](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-18/README.md) · [NAT-10-17](../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-17/README.md)

## Contexte et échelle

Sol partiellement gelé ou en dégel, à l’échelle d’un patch et de quelques mottes. Identifier la fenêtre observée ou la valeur d’aperçu.

## Géométrie, matière et variante

- **Structure.** Garder le relief du sol et ses fractures existantes. Ajouter une couche isolée de glace, givre ou neige uniquement si le fournisseur et le contexte la soutiennent.
- **PBR.** Régler les états de matière, film et dépôt par zones et convention d’état. Conserver un matériau de terre distinct.
- **Variante.** Dégel local ou gel stable selon la station, avec une seule source des données météo.

## Implantation et contrôle

Si la couche porte les appuis, déclarer sa surface et révision. Mettre à jour la compatibilité des organismes et restrictions. Vérifier géométrie et réponses au dégel avec le signal valide et une lumière commune.

**Contrôle V2.** Séparer glace, eau et matrice sous-jacente. Comparer au sec du même profil et revalider les contacts si la surface de pose a changé.

## Prompt individuel

> Applique un état gel/dégel au maître sans changer sa matrice de départ. Fais suivre les masques à la température et au film fournis, et vérifie la pose si leur couche modifie réellement le support. Garde ce réglage dans le maître du profil compatible et livre la source éditable en MODEL_ONLY.

[États de surface](../moisture-and-surface-states.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [PBR métrique](../pbr-microrelief-and-scale.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
