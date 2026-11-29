# Contacts, collisions et végétation souple

## Séparer corps solides et surfaces qui fléchissent

Le tronc et les grosses racines visibles doivent résister de façon cohérente avec la géométrie. Une capsule ou quelques primitives peuvent protéger tronc et racines. Garde un Mesh Collider simplifié lorsqu’une primitive bloquerait une arche, un passage ou un appui important. À la berge, teste collision et antichute selon la caméra actuelle. Pour une branche basse porteuse, mesure la clearance et vérifie que l’obstacle semble anticipable à hauteur humaine. [Collisions et marge caméra](../../evoria-advanced-first-person-immersion/references/collision-management.md)

| Interaction | Signal et réponse |
|---|---|
| Tronc, contrefort, racine dure | Collision stable, géométrie de contact et sous-face conforme à la silhouette visible |
| Racine franchissable | Profil de hauteur et pente coordonnés avec les capacités du contrôleur existant |
| Rameau et feuillage souple | Volume balayé du joueur et vitesse transforment un petit ensemble d’axes, retour amorti et vent conservé |
| Éléments suspendus | Attaches transformées avec la branche, espace suffisant pour le regard et les mouvements |
| Rupture, bois mort ou chute future | Un événement peut changer variante, géométrie exposée et contacts. Publier l’état à la faune et aux autres consommateurs. |

## Vérifier proche et lointain

Calibre l’interaction souple sur un segment à la fois. À la proximité de l’œil, combine déformation locale et fondu discret d’un petit nombre de feuilles si nécessaire. Contrôle qu’aucun masque ne touche une partie solide ou n’efface le décor utile. Une orientation de caméra peut révéler un collider ou un plan de clipping mal ajusté. Mesure les volumes visibles et en collision à 2 m puis au pas. Utilise un mode d’inspection pour les vues à 10 cm et 50 cm sans modifier arbitrairement la portée du joueur.

Teste les contacts même après changement de LOD et de qualité. Le LOD règle l’image et le niveau d’animation détaillé selon le besoin d’interaction. Valide les arbres à 10 m, 50 m et plusieurs centaines de mètres pour l’identité et les transitions. [Immersion à la première personne](../../evoria-advanced-first-person-immersion/SKILL.md) · [Tree Laboratory](tree-laboratory.md)
