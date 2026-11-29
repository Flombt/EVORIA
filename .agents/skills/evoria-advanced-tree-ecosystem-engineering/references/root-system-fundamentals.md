# Systèmes racinaires, structure et représentation utile

## Partir de la station et des axes

Une architecture racinaire est une description du réseau à un lieu et à un stade. Une espèce peut associer un axe profond, des racines de surface, des branches obliques et de nombreuses racines fines. Profondeur de sol, compaction, eau disponible, aération, roche et érosion modifient les chemins possibles. Relève la coupe du sol et l’ancrage de référence avant d’imposer forme et densité à la génération. Le modèle de Dupuy et al., comparé à deux espèces de peupliers, illustre l’association d’une géométrie racinaire mesurée et des propriétés du sol. [Dupuy et al., ancrage 3D](https://bsapubs.onlinelibrary.wiley.com/doi/10.3732/ajb.94.9.1506)

| Groupe d’axes | Indice graphique et rôle |
|---|---|
| Pivotant | Axe principal plongeant, ramifié latéralement, continuité près du collet. Maintenir en logique sous terre sauf coupe ou motte observable. |
| Traçant et latéral | Axes proches du sol ou obliques depuis le collet et d’autres racines. Garder courbures, bifurcations et taper. |
| Fasciculé | Nombreuses racines de départ sans pivot dominant évident. Un palmier demande son profil adventif propre. |
| En cœur | Plusieurs axes structuraux obliques ou profonds, avec volume à représenter lorsque visible par déracinement ou coupe. |
| Ancrage et absorption | Géométrie des grands axes pour l’ancrage, repères fins et densité volumique pour les tissus actifs et les zones accessibles. |

## Représenter le réseau et les inconnues

1. Définis un graphe local en mètres. Pour chaque nœud ou spline, conserve parent, ordre, rayon variable, provenance et statut visible. Donne au sol une surface et des zones de profondeur relative. Si le sous-sol est inconnu, enregistre cette incertitude dans le profil. Modèle alors les contraintes qui peuvent être observées.
2. Pour les racines enterrées hors des vues, garde quelques axes logiques, une enveloppe ou un volume de station. Pour une coupe de terrain, construit les sections visibles et des ramifications fines proches de la coupe. Évite des poils absorbants géométriques dans des volumes inaccessibles.
3. Fais décroître le rayon suivant le chemin, avec changements à la fourche et aux points d’insertion. Prends des repères de collet compatibles avec les axes du tronc. L’apparition d’une racine visible alloue un LOD local et éventuellement un collider de contact.
4. Vérifie la continuité du réseau sur une coupe verticale puis au sol. Après génération, inspecte profondeur, jonction, absence de géométrie inutile, contact et distances qui font passer d’une représentation à l’autre.

[Formes spécialisées](advanced-root-morphology.md) · [Racines visibles](exposed-roots.md) · [Adaptation à la station](terrain-root-integration.md)
