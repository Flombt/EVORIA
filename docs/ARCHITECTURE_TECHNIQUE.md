# Architecture technique & réflexions — EVORIA

> Document vivant consignant les analyses techniques, arbitrages Mac/PC et choix d'architecture Unity pour EVORIA.

## 1. Arbitrage Render Pipeline : HDRP vs URP pour 3D ultra-réaliste (Mac & PC)

Le cahier des charges impose deux contraintes structurantes simultanées :
1. **3D ultra-réaliste** (lumière naturelle crédible de fin d'après-midi, rayons lumineux dans le sous-bois, brume volumétrique, eau avec reflets et profondeur, végétation dense et matériaux PBR détaillés).
2. **Compatibilité macOS et Windows** dès la fondation.

### Comparaison technique

| Critère | HDRP (High Definition Render Pipeline) | URP (Universal Render Pipeline) |
|---|---|---|
| **Rendu photoréaliste natif** | Excellent nativement : Physically Based Sky, Volumetric Fog & Clouds, HDRP Water System, Subsurface Scattering (feuillage/peau), SSGI, Decal Projector, ACES Filmic | Bon mais nécessite plus de shaders/plugins tiers (eau avancée, brume volumétrique, éclairage indirect) |
| **Support Windows (PC)** | DirectX 12 / Vulkan ; support complet, Ray Tracing matériel optionnel (RTX / RX) | DirectX 11/12 / Vulkan ; très large compatibilité |
| **Support macOS (Metal)** | Supporté via **Metal** sur **Mac Apple Silicon (M1/M2/M3/M4)** (Shader Model / Compute requis). Pas de Ray Tracing matériel ; performances dépendantes de la bande passante GPU unifiée | Supporté très largement (Apple Silicon et Intel), consommation GPU nettement inférieure |
| **Coût de maintenance** | Un seul pipeline unifié ; il suffit de calibrer des **Quality Tiers** (Mac Medium/High vs PC Ultra) | Risque de bricolage de shaders/assets pour atteindre le niveau « ultra-réaliste » |

### Recommandation consignée

- **Pipeline recommandé : Unity 6 LTS + HDRP**, avec **deux profils de qualité dédiés** :
  - **Profil PC High/Ultra (Windows DX12)** : Volumetric Fog haute résolution, ombres haute définition, SSGI ou APV (Adaptive Probe Volumes), Water System complet, 60+ FPS cible 1080p/1440p.
  - **Profil macOS Apple Silicon (Metal)** : Volumetric Fog à résolution réduite, Shadow Cascades maîtrisées, MetalFX Spatial/Temporal upscaling (ou FSR/TAA selon disponibilité Unity 6 sur Metal), LODs agressifs sur le feuillage pour garantir une fluidité stable.
- **Point de vigilance macOS :** le Ray Tracing matériel (`DXR`) ne doit **jamais** être une dépendance requise ; tout l'éclairage et les reflets de base doivent fonctionner en rastérisation + SSGI/Screen Space Reflections/Probe Volumes pour rester 100 % compatibles Metal et PC sans RT.
- **Alternative de repli :** si des Mac Intel ou des PC sans GPU dédié doivent faire tourner la démo, basculer sur **URP + Adaptive Probe Volumes (Unity 6)** avant la production massive des matériaux de la vallée.

---

## 2. Contrôleur Première Personne (v0.0.1 — Fondation)

Spécifications issues du `README.md` :
- Caméra invisible à hauteur humaine : **1,65 m** (`eyeHeight = 1.65f` depuis le sol).
- Aucun avatar visible, aucune main, aucune arme, aucun réticule ni HUD permanent.
- Support simultané **ZQSD (AZERTY)** et **WASD (QWERTY)** + flèches optionnelles.
- `Échap` pour libérer/verrouiller le curseur (sans quitter brutalement en éditeur).
- FOV horizontal initial de **90°** (note Unity : la caméra Unity utilise par défaut le **FOV vertical** ; pour un écran 16:9 et un FOV horizontal de 90°, le FOV vertical équivalent est $\approx 58{,}7^\circ$, calculé dynamiquement via `Camera.HorizontalToVerticalFieldOfView(horizontalFov, aspect)` pour rester exact sur écrans 16:9, 16:10 MacBook et ultrawide).
- Pas de head bob agressif, pas de motion blur excessif.
- Mode **Caméra libre de développement** séparé (activable uniquement en éditeur / build dev via une touche dédiée, ex. `F1` ou `P`, pour inspecter le relief et les éclairages).

### Architecture C# envisagée (découplée)

```text
PlayerSettingsSO (ScriptableObject)
  ├── walkSpeed, sprintSpeed (optionnel doux), acceleration, damping
  ├── mouseSensitivityMac, mouseSensitivityWindows (ou multiplicateur unifié)
  ├── horizontalFovDegrees (90° par défaut)
  ├── eyeHeightMeters (1.65 m)
  └── slopeLimitDegrees, stepOffset

FirstPersonController (MonoBehaviour, exige CharacterController)
  ├── Lit les actions via PlayerInputReader (Unity Input System)
  ├── Déplacement horizontal lissé + gravité + anti-glissement pente
  └── Applique pitch/yaw à un pivot caméra (clamp ±85°)

FirstPersonCameraRig (MonoBehaviour)
  ├── Synchronise le FOV vertical depuis horizontalFovDegrees & Screen.width/height
  └── Gère le verrouillage curseur et la bascule propre avec DevFreeCamera
```

**Note importante Mac/PC :** la sensibilité brute de la souris (`Pointer.delta`) diffère entre macOS (accélération souris système, écrans Retina) et Windows. Prévoir un lissage léger optionnel et un facteur d'échelle cohérent dans `PlayerSettingsSO`.

---

## 3. Plan technique pour *The First Valley* (v0.1 — 256 × 256 m)

1. **Terrain :** `Unity Terrain` de **256 × 256 m** entouré d'un anneau de collines/relief lointain basse résolution (mesh ou terrain secondaire) pour éviter toute coupure d'horizon visible.
2. **Guidage naturel sans murs invisibles grossiers :** utiliser des pentes raides, amas rocheux et sous-bois denses en périphérie, complétés par des colliders doux uniquement en dernier recours.
3. **Matériaux PBR & anti-répétition :** 4 à 6 couches de terrain (terre forestière, mousse, herbe de prairie, galets de ruisseau, roche calcaire/granit) avec variation stochastique ou macro-textures pour éviter l'effet « tapis répété ».
4. **Végétation :** herbes et fougères en instanciation GPU (`Terrain Details` / `Graphics.RenderMeshInstanced`) + arbres multi-LOD (3 niveaux + billboard/impostor lointain) avec shader à vent léger synchronisé sur un `WindZone`.
5. **Ruisseau et bassin :** un spline ou mesh de cours d'eau suivant le dénivelé jusqu'au bassin calme, avec transition mousse/rochers humides sur les berges.
6. **Éclairage fin d'après-midi :** un seul `Directional Light` rasant chaud, ciel physique HDRP, brume exponentielle/volumétrique légère pour les rayons lumineux dans la forêt, réflexion probes autour du bassin.

---

## 4. Compatibilité Mac & PC — Checklist de build continu

- **Shaders :** éviter tout shader écrit uniquement pour HLSL SM6/DX12 ; utiliser Shader Graph ou des shaders compatibles Metal + DX12.
- **Textures & compression :** prévoir des paramètres d'import adaptés (`BC7` sur Windows, `ASTC` ou `BC7` selon support macOS/Apple Silicon) et limiter la taille des textures 4K aux matériaux héroïques (1K–2K pour les détails).
- **Audio :** format `.wav` non compressé en source Git LFS, compressé en `Vorbis` à l'import Unity pour Windows et macOS.
- **Tests croisés :** aucun jalon n'est validé sans test sur **build Standalone** (et pas uniquement dans l'éditeur Unity), en consignant machine, OS, résolution, preset qualité, FPS moyen et 1 % low.

---

## 5. Questions ouvertes à trancher avec le créateur

1. **Matériel cible côté Mac et PC :** quel modèle de Mac (ex. puce Apple Silicon M1/M2/M3/M4, RAM) et quel PC Windows ciblons-nous pour calibrer HDRP vs URP ?
2. **Version exacte de Unity :** installons-nous **Unity 6 LTS (6000.0.x)** via Unity Hub sur ce Mac ?
3. **Mode de déplacement :** marche contemplative uniquement ou ajout d'un léger sprint/marche lente ?
