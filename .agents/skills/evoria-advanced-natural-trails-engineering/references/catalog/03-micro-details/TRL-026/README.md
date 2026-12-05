# TRL-026 — Grains minéraux fins

**Composant candidat · P1**

Décrire les fractions minérales fines par la provenance, la taille et la variation de couleur intrinsèque. Relier le dernier niveau optique aux premiers grains de relief.

## Réemploi

[SOIL-018](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-018.md) · [GEO-091](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-091-granules-2-4-mm/README.md) · [GEO-102](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-102-gravelly-granitic-grus/README.md)

## Réglage et vérification

- **Paramètres.** Échelle en mètres, tailles projetées, amplitude de microrelief, palette minérale et densité de texels.
- **Incompatibilités.** Grain qui grossit sur les maillages longs, bruit contrasté indépendant du parent, objet individuel pour chaque particule fine.
- **Coût.** Employer normales ou procédural léger pour les plus fines et vérifier le coût GPU du matériau avant multiplication.
- **Contrôle.** La taille apparente ne change pas entre un tronçon court et un tronçon long. La Base Color isolée ne porte pas de relief éclairé.

[Soil Microstructure First et PBR](../../../soil/surface-and-materials.md) · [Contrôles de coût](../../../performance/production-gates.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-026)
