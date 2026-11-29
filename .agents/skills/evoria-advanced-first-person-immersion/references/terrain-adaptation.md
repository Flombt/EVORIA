# Sol, relief et surfaces traversées

## Résoudre l’appui du moteur

Lis `isGrounded` et `CollisionFlags.Below` du dernier `Move`. Une sonde supplémentaire n’est nécessaire que pour retrouver le plan de contact, la matière, la présence d’un vide ou une prévision de marche. Une verticale simple est économique sur terrain régulier. Un spherecast couvre mieux les bords et petits trous. Un capsule cast sert à anticiper le passage d’un corps entier. Filtre les triggers et les propres colliders du joueur. À une arête, traite la normale d’un spherecast comme une approximation de contact si les pentes des triangles voisins diffèrent. Une courte verticale au point estimé peut confirmer la normale utile. [Unity 6.6, caractérisation du Character Controller](https://docs.unity3d.com/6000.6/Documentation/Manual/class-CharacterController.html)

Calcule `slopeDeg = acos(clamp(dot(n, up), -1, 1))` converti en degrés pour une normale unitaire. Au contact fiable et praticable, projette la direction sur le plan tangent, puis applique la convention de vitesse choisie, en mètres parcourus sur le plan ou projetés à l’horizontale. La pente montante peut réduire la vitesse cible avec une petite courbe. Pour descendre, limite les vitesses à la réponse prévue et empêche l’étalement vertical de la caméra. Une pente trop raide déclenche blocage, descente guidée ou perte d’appui selon le choix du jeu.

## Régler pentes, marches et transitions

- La scène de Fondation pose une capsule de 1,80 m, un `Slope Limit` de 48°, un `Step Offset` de 0,28 m et un `Skin Width` de 0,03 m. Relevés du prototype et non objectifs pour tous les biomes. Teste les seuils de franchissement sur la géométrie utile et garde `Min Move Distance` compatible avec les petits pas de simulation.
- À une racine ou une marche, laisse le moteur obtenir un appui sans pénétration. Calibre le lissage en Y de la vue selon la vitesse et la hauteur du contact. Conserve le relief significatif et neutralise les microvariations qui feraient vibrer l’horizon. Lisse uniquement un résidu de hauteur borné, puis applique la correction de caméra. Une forte discontinuité appelle un événement identifié ou un réancrage.
- À un bord, observe un court intervalle de continuité du support pour les mesures et le son si utile. Le corps quitte physiquement le sol dès que son contrat le prévoit. Au lieu de suivre la tangente dans le vide, coupe la phase de marche et réutilise la vitesse précontact pour reconnaître l’impact suivant.
- Dans une zone à plusieurs colliders ou sur Terrain, identifie le support par un composant de surface, un profil de matériau ou un échantillonnage de couche dominant. Réutilise la même information pour mobilité, son et effets de contact. Évite plusieurs sondes redondantes par trame et mesure leur nombre avant d’affiner.

| Matière | Réponse proposée |
|---|---|
| Herbe, terre sèche ou roche | Appui stable, réglage de base et identité sonore distincte |
| Gravier, feuilles mortes et bois | Sons plus granulaires, froissement ou résonance, vitesse de référence conservée sauf besoin |
| Boue ou sable | Légère réduction configurable, son humide ou granulaire et déplacement visuel de petits dépôts si présent |
| Neige ou glace | Enfoncement apparent et appuis amortis pour la neige. Inertie facultative sur glace dans un futur trajet qualifié. |
| Eau peu profonde | Profondeur près des pieds, bruit d’éclaboussure et rides issues des contacts, écoute de rive maintenue |

Vérifie le passage plat–rampe–plat, deux hauteurs de marche, des racines, l’angle de pente limite et la rotation vers le sol. Conserve le regard commandé en tangage. Fais varier matériau et humidité sans changer la géométrie pour isoler le signal du support. [Collisions](collision-management.md) · [Pas](footstep-system.md) · [Terrain Evoria](../../evoria-terrain-worldbuilding/SKILL.md)
