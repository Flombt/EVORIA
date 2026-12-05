# TRL-062 — Raccord droit-courbe

**Interface candidat · P1**

Prolonger le tronçon droit dans une courbe de tangente commune. Conserver profil transversal, appuis et coordonnées matériau au raccord.

## Réemploi

[Sentier plat du registre](../../../../../../../ASSETS_3D_READY/Ground/sentier_plat.blend) · [Sentier courbe et en montée du registre](../../../../../../../ASSETS_3D_READY/Ground/sentier_courbe_montee.blend) · [NAT-07-20](../../../../../evoria-terrain-erosion/references/catalog/NAT-07-20/README.md) · [SOIL-060](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-060.md)

## Réglage et vérification

- **Paramètres.** Orientation et altitude, tangente au port, début de variation de courbure, largeurs utiles et phase métrique.
- **Incompatibilités.** Angle sec, section qui se retourne près du port, PBR étiré ou rupture de couvert.
- **Coût.** Partager la source SOIL et la projection. Resserrer les coupes là où la courbure débute, sans dupliquer les calculs des parties droites.
- **Contrôle.** Vérifier tangence et normale sous éclairage mobile à l’entrée de courbe, puis comparer les grains des deux côtés et la continuité d’implantation.

[Contrat modulaire](../../../modular/assembly-contract.md) · [Tracé et coupes](../../../design/route-and-profiles.md) · [Soil Microstructure First et PBR](../../../soil/surface-and-materials.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-062)
