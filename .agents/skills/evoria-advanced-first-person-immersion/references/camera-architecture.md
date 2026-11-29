# Architecture de la caméra subjective

## Partir du rig de Fondation

`ExplorationCamera` pilote un `CharacterController` et une caméra enfant. Le corps tourne en lacet dans le monde et la caméra en tangage local borné à ±80°. Le profil `ExplorationCameraSettings` fixe la hauteur des yeux à 1,65 m, la marche à 3,2 m/s, la sensibilité à 0,10° par unité de delta de souris et le FOV horizontal à 90°. L’exploration se fait avec un corps invisible, sans modèle ni équipement visible. Le jalon Fondation garde le parcours accessible à pied. [Architecture existante](../../../../docs/ARCHITECTURE.md) · [Feuille de route](../../../../docs/ROADMAP.md)

## Définir les propriétaires avant les composants

| Rôle | Composants possibles | Contrat |
|---|---|---|
| Assemblage et commandes | `FirstPersonController`, `PlayerInputController` | Route le mode actif et lit les commandes. Publie un déplacement horizontal, un regard et des transitions horodatées. |
| Physique et orientation | `PlayerMotor`, `CameraLookController` | Écrit la racine et la capsule, puis publie déplacement résolu, vitesse et contacts. Le regard définit le lacet et le tangage de base. |
| Présentation | `CameraRig`, `CameraMotionComposer`, `CameraHeadBob`, `CameraSway`, `CameraShake`, `CameraBreathing` et `CameraSpringSystem` | Les couches proposent des déplacements, rotations et poids. Le compositeur applique limites et correction d’obstacles, puis écrit une pose unique. |
| Perception | `CameraEnvironmentReceiver`, `CameraWeatherEffects`, `CameraWaterInteraction`, `CameraLensEffects`, `CameraExposureController` et `CameraAudioController` | Échantillonne les producteurs du paysage et mappe leurs signaux vers des effets de perception. |
| Réglages et inspection | `CameraComfortSettings`, `CameraPhotoMode`, `CameraDebugTools` | Profils et préférences du joueur, modes exclusifs, diagnostic des contributions et capture de référence. |

Ajoute une responsabilité au point où plusieurs cas en ont besoin. Avec un seul rig, une configuration sérialisée et des fonctions sans état peuvent couvrir plusieurs contrats. Garde les états transitoires propres à une instance et les valeurs d’asset réutilisables. Les producteurs d’environnement ne référencent pas la caméra pour calculer leurs états.

```mermaid
flowchart TD
    Input["Commandes"] --> Motor["Déplacement physique et contacts"]
    Input --> Look["Lacet et tangage contrôlés"]
    Motor --> Composer["Composition et limites de confort"]
    Look --> Composer
    Environment["Météo, fluides et impacts"] --> Composer
    Environment --> Perception["Volumes, effets et mixage"]
    Composer --> Clearance["Marge aux obstacles"]
    Clearance --> Camera["Pose de la caméra HDRP"]
    Camera --> Perception
```

### Hiérarchie et ordre de calcul

- Garde la capsule, sa hauteur et le centre d’appui sur la racine physique. Sous le corps ou le rig visuel, représente le lacet au pivot horizontal et le tangage au pivot vertical. L’échelle du rig reste unitaire. Les pivots secondaires peuvent être des variables de pose plutôt que des `Transform` séparés.
- Échantillonne les commandes dans l’horloge Input System choisie. Pour le `CharacterController` actuel, résous le mouvement dans `Update` et compose après résolution, par exemple en `LateUpdate`. Pour un futur `Rigidbody`, passe les commandes au tick physique et lis la pose interpolée au rendu. Une seule interpolation de la pose suffit. [Fixed updates Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/scripting/managing-time-and-frame-rate/fixed-updates)
- Reconstruis à chaque trame `q_base = q_yaw × q_pitch`. Ajoute à la hauteur des yeux les translations locales converties par la base choisie pour chaque couche. Le bob latéral suit habituellement le lacet, tandis qu’un offset explicitement lié à l’écran suit la base de regard. Compose `q_final = q_base × q_locaux` dans un ordre documenté. Borne les contributions secondaires et applique la protection de caméra sur la pose candidate. L’ordre quaternionique est significatif.
- L’entrée, le moteur et chaque couche exposent leur valeur à un seul point d’évaluation. En cas de téléportation, pause, réactivation ou changement de mode, réinitialise vitesses filtrées, historique de marche et impulsions transitoires. Pose et volumes doivent se recaler au lieu d’interpoler depuis l’ancien lieu. [Ressorts](inertia-spring-damping.md) · [Collisions](collision-management.md)

## Évoluer par jalon

Valide d’abord contact, regard, captures et confort. Une évolution pour l’exploration peut ensuite ajouter marche/course, accélération, head bob, sway et shake bornés, exposition adaptative, pluie et brouillard, réglages de confort et caméra d’inspection. Les futurs biomes déterminent le besoin de nage, de blizzard, de grêle, de sable, de chaleur, d’interactions végétales détaillées, de lentille, de mode photo et de séquences dirigées. Ouvre les scénarios reproductibles avant de modifier l’implémentation. [Camera Laboratory](validation-benchmarks.md) · [C# Evoria](../../evoria-csharp-engineering/SKILL.md)
