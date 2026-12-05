# TRL-005 — Courbe gauche naturelle

**Module candidat · P1**

Courber le chemin à gauche dans le sens de la station en suivant la topographie. Caler explicitement l’épaule intérieure selon pente et dégagement.

## Réemploi

[Sentier courbe et en montée du registre](../../../../../../../ASSETS_3D_READY/Ground/sentier_courbe_montee.blend) · [NAT-07-20](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-20/README.md) · [TRL-062](../../06-connections/TRL-062/README.md)

## Réglage et vérification

- **Paramètres.** Rayon local, tangentes d’entrée et sortie, largeurs par côté, section intérieure, repère PBR partagé.
- **Incompatibilités.** Rayon qui retourne les sections, élargissement brutal et UV qui compriment les grains à l’intérieur.
- **Coût.** Resserrer l’échantillonnage où la courbure l’exige. Réutiliser la même représentation métrique de surface que les tronçons voisins.
- **Contrôle.** Comparer sections et orientations en entrée, à l’apex et en sortie. Le grain garde sa taille des deux côtés et les ports restent compatibles.

[Tracé et coupes](../../../design/route-and-profiles.md) · [Contrat modulaire](../../../modular/assembly-contract.md) · [Soil Microstructure First et PBR](../../../soil/surface-and-materials.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-005)
