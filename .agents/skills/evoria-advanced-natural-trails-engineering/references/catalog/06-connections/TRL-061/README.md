# TRL-061 — Raccord de deux tronçons droits

**Interface candidat · P1**

Relier deux tronçons droits au port compatible. Partager le support et les champs au bord pour conserver matière et couvert ainsi qu’un propriétaire de pose.

## Réemploi

[Sentier plat du registre](../../../../../../../ASSETS_3D_READY/Ground/sentier_plat.blend) · [NAT-07-20](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-20/README.md) · [SOIL-060](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-060.md) · [NAT-12-21](../../../../../evoria-ecological-placement-intelligence/references/catalog/NAT-12-21/README.md)

## Réglage et vérification

- **Paramètres.** Cotes et pas commun en travers, largeur, tangente, normale, valeurs de bord et identifiants de pose.
- **Incompatibilités.** Désaffleurement de cote, bruit local réinitialisé aux ports, densité doublée ou deux bandes coplanaires.
- **Coût.** Évaluer une seule rangée de bord dans le même espace. Référencer matériaux et instances partagés, y compris au changement de subdivision.
- **Contrôle.** Comparer cotes, normales, phase du PBR et IDs d’instances de part et d’autre. Inspecter le raccord en lumière rasante et à hauteur humaine.

[Contrat modulaire](../../../modular/assembly-contract.md) · [Soil Microstructure First et PBR](../../../soil/surface-and-materials.md) · [Admission](../../../validation/acceptance.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-061)
