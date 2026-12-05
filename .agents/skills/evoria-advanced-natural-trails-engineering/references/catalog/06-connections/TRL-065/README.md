# TRL-065 — Transition terre-gravier

**Interface candidat · P1**

Faire évoluer part exposée, taille et densité de gravillon entre les deux profils compatibles. Garder la continuité de la terre et du matériau parent.

## Réemploi

[SOIL-055](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-055.md) · [GEO-098](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-098-gravel-mixed-with-soil/README.md) · [GEO-120](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-120-diffuse-gravel-trail/README.md) · [TRL-021](../../02-substrates/TRL-021/README.md)

## Réglage et vérification

- **Paramètres.** Largeur de mélange, classe de taille et fraction sur une même base, quantité exposée et masque de pose partagé.
- **Incompatibilités.** Substrats mélangeant des provenances incompatibles, texture du gravier qui change de taille ou deux peuplements à pleine densité.
- **Coût.** Mixer attributs et instances avant émission. Éviter la superposition de matériaux ou de sols indépendants.
- **Contrôle.** Le profil révèle progressivement des clastes sur la même échelle sans ligne de matière et conserve la bonne densité côté terre.

[Contrat modulaire](../../../modular/assembly-contract.md) · [Soil Microstructure First et PBR](../../../soil/surface-and-materials.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-065)
