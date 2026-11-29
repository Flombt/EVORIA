# Contrôleur à la première personne

## Conserver le contrat du moteur

`CharacterController.Move` reçoit un déplacement absolu en mètres. Le moteur calcule gravité et vitesse verticale puis multiplie la vitesse par son pas une fois. Lis `CollisionFlags` et `isGrounded` après le déplacement pertinent. Le contact renvoyé par `isGrounded` correspond au dernier déplacement. Si plusieurs appels `Move` sont nécessaires dans le même tick, décide quels contacts et quel déplacement constituent le résultat agrégé. [Unity 6.6, CharacterController.Move](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/charactercontroller/move)

Pour dériver la vitesse réelle, compare les positions avant et après `Move` dans la même horloge. Isole déplacements forcés ou transportés et téléportations. Conserve une vitesse horizontale commandée pour l’intégration et une vitesse relative au support pour les pas. Le regard produit des directions à partir du lacet. Le tangage sert à la vue en marche et peut participer à la locomotion en nage ou en inspection. Borne l’entrée diagonale à une norme de 1 en préservant les amplitudes analogiques inférieures à 1.

## Définir états et transitions

| État | Entrée et sortie | Effets associés |
|---|---|---|
| Immobilité, marche lente, normale et rapide | Norme d’entrée et vitesse résolue, avec hystérésis près du zéro | Hauteur debout, cadence issue du déplacement, bob discret et retour amorti |
| Course et sprint | Mode demandé et espace de déplacement réel | Vitesse, accélération, posture et freinage calibrés. FOV et respiration suivent un poids distinct. |
| Accroupi et déplacement accroupi | Demande de posture, place disponible avant retour debout | Capsule et hauteur des yeux réduites, vitesse et effets plus faibles |
| Saut, phase aérienne, chute, atterrissage | Contact confirmé, vitesse verticale précontact et appui retrouvé | Impulsion de départ et compression bornées, phase de marche suspendue en l’air |
| Pente et contact en eau peu profonde | Normale praticable, profondeur aux appuis et état de surface | Modulation locale de marche et des pas, regard prioritaire |
| Nage et plongée | État aquatique avec seuils pour le corps et l’œil | Propulsion et freinage 3D, flottabilité et courant si le jalon les prévoit |
| Inspection libre | Mode activé explicitement | Déplacement libre réversible et état d’entrée dédié, corps au sol conservé tant que nécessaire |

Un vecteur de vitesse cible `v_cible` se rapproche de la vitesse commandée d’au plus `a × Δt` par tick, avec freinage paramétré séparément. À une inversion rapide, teste un freinage avant réaccélération ou un changement vectoriel borné. Lors d’un appui contre un mur, utilise la vitesse résolue pour le bob et les sons. En l’absence d’amplitude résolue, ramène les poids vers zéro et efface le petit reliquat accumulé selon la règle de cadence. [Locomotion et inertie](human-locomotion.md)

### Posture et choc vertical

- Pour changer la hauteur de capsule, conserve le bas dans le repère du rig. Si le centre horizontal reste fixe, la composante verticale du centre devient `bas + hauteur/2`. Sélectionne rayon et hauteur valides et maintiens le contact utile. Lisse ensuite la hauteur visuelle dans l’enveloppe disponible.
- Avant de s’étendre, interroge la capsule debout ou la région supérieure nouvellement occupée avec le masque solide. Écarte le corps du joueur et les triggers et distingue le contact au sol attendu d’un blocage par le plafond. Termine la transition uniquement si corps et vue restent valides. [Collisions](collision-management.md)
- Pour un futur saut avec accélération gravitaire constante et hauteur voulue `h`, le lancement vertical idéal vaut `√(2 g h)`. Observe la discrétisation, les obstacles en hauteur et la vitesse verticale avant l’appui. Un passage de marche interrompt brièvement le contact selon la géométrie et ne doit déclencher un impact que si la vitesse ou la durée de chute le justifie.
- Publie un événement d’atterrissage borné à partir de la vitesse précontact. Arrête la vitesse ascendante après contact au plafond. Garde les forces et la gravité dans le moteur. Adapte indépendamment l’impulsion visuelle et le son. [Secousses](camera-shake.md) · [Ressorts](inertia-spring-damping.md)

Rejoue immobilité, diagonale, rampe, mur, pivots, reprise de focus et retour d’inspection à hauteur d’yeux. Rejoins les tests existants tant que le contrat de Fondation est concerné. Pour les nouvelles postures, ajoute des cas de plafond, de bord et de commandes interrompues pendant la transition. [Caméra existante](../../evoria-cinematic-camera/SKILL.md) · [Protocole d’essai](validation-benchmarks.md)
