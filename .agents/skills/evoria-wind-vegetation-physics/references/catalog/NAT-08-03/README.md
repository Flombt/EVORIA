# NAT-08-03 — Vent modéré

**Profil de réponse proposé.** Couronne exposée à un vent modéré, avec mesures de déformation par niveaux d’axes.

**Cible du cahier des charges.** Déformation graduelle des branches.

## Réemploi

[Familles et poids du chêne-liège](../../../../../../Tools/Blender/Trees/cork_oak_wind.py) · [Vent partagé et rafales](../../../../evoria-advanced-atmosphere-weather-engineering/references/wind-turbulence.md) · [Vent, visibilité et coût](../../../../evoria-vegetation-engineering/references/production-and-validation.md#vent-visibilité-et-coût)

## Réalisation

Pondérer les axes par levier et rigidité. Ajouter un retard aux branches secondaires et relire le retour à l’axe neutre.

## Placement et interfaces

Consommer le vent en m/s et exposer angles maximum du tronc et des branches.

## Contrôle ciblé

Comparer trois niveaux de branchement et vérifier l’absence de pli ou dérive aux attaches.

[Prompt de production](PROMPT.md) · [Méthodes](../../methods.md) · [Interfaces](../../interfaces.md)
