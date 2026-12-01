# Architecture de la Fondation

## Démarrage et données

`ProjectSettings/EditorBuildSettings.asset` inscrit `Assets/_Project/Scenes/L_FirstValley.unity` à l’index 0. Unity charge directement cette scène dans le Player. `Exploration Rig` porte le `CharacterController` et la caméra principale enfant. La scène assigne explicitement la caméra et `ExplorationCameraSettings.asset` au composant C#. Le générateur instancie le rig et le soleil, puis place le rig sur le relief. Le composant de navigation `WildlifeLaboratory` permet d’ouvrir la scène d’essai de la faune avec **F6** et de revenir par la même touche. [Commandes du laboratoire](SETUP.md#observer-le-chevreuil)

| Élément | Responsabilité |
|---|---|
| `Evoria.Exploration` | Assembly runtime pour l’inspection subjective avec une dépendance directe à `Unity.InputSystem` |
| `ExplorationCamera` | Capture du curseur, lecture des entrées, orientation, déplacement et contact avec le sol |
| `ExplorationCameraSettings` | Source des valeurs de hauteur, vitesse, sensibilité, limite de pitch et FOV |
| `EvoriaHDRP.asset` | Pipeline HDRP assigné par défaut dans Graphics Settings |
| `Resources/ExplorationRig.prefab` | Caméra et contrôleur réutilisés par les générateurs de la vallée et du laboratoire d’arbres |
| `Settings/ValleySun.prefab` | Soleil directionnel utilisé pour reconstruire la vallée |
| `PrototypeValleyVolume.asset` | Profil de départ pour le ciel, la brume et le post-traitement de la vallée et du laboratoire |
| `Assets/HDRPDefaultResources/` | Paramètres globaux HDRP et profil par défaut générés par Unity |

## Flux des entrées

Le clic gauche dans la vue focalisée verrouille et masque le curseur. Échap, la perte de focus et la désactivation du composant le libèrent. Les touches et le delta souris commandent l’exploration uniquement pendant la capture. Input System nomme les touches d’après leurs positions US, ce qui associe les mêmes positions à **WASD** sur QWERTY et **ZQSD** sur AZERTY français. [Positions de touches selon Unity Input System](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/api/UnityEngine.InputSystem.Key.html)

La direction horizontale est bornée à une longueur de 1 pour garder la même vitesse en diagonale. Le rig tourne sur Y et la caméra enfant applique le pitch, borné à ±80°. Le FOV horizontal de 90° est converti en angle vertical d’après le ratio courant. Le réglage par défaut est de 3,2 m/s, avec une sensibilité de 0,10° par unité de delta souris.

Le `CharacterController` offre une capsule de collision avec gestion des marches et pentes. Il est haut de 1,80 m, large de 0,60 m, avec `Step Offset` de 0,28 m et une pente maximale de 48°. Le mouvement vertical utilise la gravité en l’air et une vitesse vers le sol de 2 m/s au contact pour suivre les pentes. La caméra est à 1,65 m du pied du rig. Les tests de déplacement créent un sol, une rampe, une plateforme et des colliders dans une scène temporaire.

Le générateur de `L_FirstValley` équipe le rig de `ImmersiveLocomotion`. La distance parcourue par la capsule après collision donne la cadence des appuis. Chaque contact commande le mouvement de tête, le son du sol et le sillage éventuel. La nage lit la hauteur locale des surfaces d’eau. Le son sous-marin suit la profondeur de la caméra avec un fondu. `LocomotionAudio` reprend les sons CC0 existants et le pack de respiration. [Contrôles de la vallée](SETUP.md#ouvrir-et-jouer-dans-unity)

## Rendu

Le projet utilise l’espace couleur linéaire. Le Volume de la vallée configure le ciel HDRI, l’éclairage ambiant dynamique, la brume volumétrique et le tonemapping ACES. Le cycle environnemental règle le soleil et l’exposition. La caméra utilise le TAA. [Plan d’essais pour la vallée](ARCHITECTURE_TECHNIQUE.md)

## Organisation future

Les scènes de production seront dans `Assets/_Project/Scenes/`. Le relief, les rochers, les textures, la végétation et l’eau iront sous `Environment/`, par type de contenu. Le prototype de faune et ses matériaux sont dans `Assets/_Project/Wildlife/`. Les dossiers `Audio/`, `VFX/` et `Cinematics/` seront créés à l’arrivée des premiers assets correspondants. Les systèmes de restauration auront leur propre scène d’essai à partir de v0.4.
