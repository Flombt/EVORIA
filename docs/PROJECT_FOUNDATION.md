# Fondations du projet EVORIA

> Document de référence évolutif. Les éléments marqués « à définir » ne sont pas encore des décisions de conception.

## Vision validée

- **Nom :** EVORIA
- **Genre :** exploration écologique contemplative et, à terme, restauration d'écosystèmes (v0.1 = démonstration environnementale *The First Valley*)
- **Dimension :** 3D ultra-réaliste (réalisme cinématographique avec sensibilité picturale naturelle)
- **Vue / Caméra :** première personne (caméra subjective invisible à hauteur d'yeux ~1,65 m, sans avatar, mains, arme ni HUD permanent)
- **Mode :** solo
- **Plateformes visées :** macOS (Mac) et Windows (PC)
- **Moteur :** Unity (version LTS recommandée : Unity 6 LTS)
- **Langage de gameplay :** C#

## Principes de développement

1. Construire d'abord une démonstration environnementale crédible et fluide (*The First Valley*, ~256 × 256 m) avant d'ajouter les systèmes de restauration (v0.4+).
2. Séparer proprement les systèmes (exploration, environnement, faune simple, audio, outils de dev, futurs systèmes écologiques).
3. Garder les paramètres de conception configurables via des `ScriptableObjects` (ex. réglages de caméra/déplacement).
4. Préserver la compatibilité **macOS (Metal) et Windows (DirectX 12 / Vulkan)** et tester régulièrement les builds sur les deux plateformes.
5. Consigner toute réflexion, décision validée et changement de direction dans le dépôt Git.
6. Ne pas considérer les hypothèses de gameplay futur (v0.4+ / v1.0) comme des fonctionnalités implémentées.

## Choix techniques validés et orientations

- **Unity :** Unity 6 LTS (`6000.0.x LTS`) — version exacte consignée dans `ProjectSettings/ProjectVersion.txt` lors de l'initialisation.
- **Rendu :** **HDRP (High Definition Render Pipeline)** recommandé comme pipeline principal pour atteindre le rendu 3D ultra-réaliste (ciel physique, brume volumétrique, eau, éclairage indirect, post-traitement ACES), avec profils scalables pour **Metal (macOS)** et **DirectX 12 (Windows)**. Voir l'analyse comparative HDRP vs URP dans [ARCHITECTURE_TECHNIQUE.md](ARCHITECTURE_TECHNIQUE.md).
- **Langage :** C# (code en anglais, documentation en français).
- **Contrôles :** Unity Input System avec support natif ZQSD et WASD, souris, Échap pour libérer le curseur.
- **Caméra :** première personne invisible (~1,65 m, FOV horizontal ~90° ajustable, pas de head bob agressif ni de motion blur excessif), plus un mode caméra libre de développement séparé.
- **Données de jeu :** `ScriptableObjects` pour les configurations ; pas de sauvegarde requise en v0.1.
- **Versionnement :** Git + Git LFS (`.gitattributes` et `.gitignore` configurés), **Visible Meta Files** et **Asset Serialization = Force Text**.

## Architecture cible des modules Unity

Pour la phase Fondation / v0.1 (*The First Valley*), les modules restent volontairement ciblés :

- **Core** : cycle de vie de scène de démarrage, configuration globale, gestion du curseur.
- **Player** : contrôleur première personne (`CharacterController` + Unity Input System), gravité, collisions, lissage souris/déplacement sans avatar visible.
- **Environment** : gestion de l'ambiance (vent global, paramètres de volume, interactions simples de l'eau/végétation).
- **Wildlife** : comportements simples et autonomes pour v0.2 (trajectoires d'oiseaux, déplacements simples, sans IA complexe).
- **Audio** : sons d'ambiance spatialisés (vent, ruisseau, oiseaux) à partir de v0.2.
- **DevTools** : caméra libre de debug, compteur FPS / frame time pour les mesures de performance Mac & PC (désactivable en build final).
- **Restoration *(v0.4+ uniquement)*** : futur module découplé pour les interactions de restauration écologique, non créé en v0.1.

Les modules communiqueront par interfaces et événements lorsque cela réduit le couplage. Éviter un « GameManager » monolithique.

## Structure Unity envisagée

```text
Assets/
  _Project/
    Art/
      Environments/
      Materials/
      Vegetation/
      Water/
      Wildlife/
    Audio/
    Prefabs/
    Scenes/
      Bootstrap/
      FirstValley/
    Scripts/
      Core/
      Player/
      Environment/
      Wildlife/
      Audio/
      DevTools/
    ScriptableObjects/
    Settings/
  ThirdParty/
Packages/
ProjectSettings/
docs/
```

## Jalon Fondation (v0.0.1) — Prochaines étapes techniques

1. Installer **Unity Hub** et **Unity 6 LTS** sur la machine de développement (avec les modules *Mac Build Support* et *Windows Build Support (Mono/IL2CPP)*).
2. Initialiser le projet Unity directement dans ce dépôt en activant `Visible Meta Files` et `Force Text`.
3. Configurer le pipeline de rendu retenu (**HDRP** recommandé) et vérifier l'ouverture sans erreur sur macOS et Windows.
4. Implémenter le contrôleur première personne (`Player` + `InputSystem`) dans une scène de test (`TestGround`) avec sol, pentes et obstacles de collision.
5. Mesurer et valider les contrôles (ZQSD/WASD, souris, Échap) avant d'attaquer la vallée v0.1.

## Règle de tenue du dépôt

À chaque nouvelle question ou réflexion de conception, suivre les [consignes de coordination](../AGENTS.md) pour relire le dépôt distant et vérifier la répartition du travail. Consigner les conclusions, analyses techniques et décisions vérifiables dans les fichiers Markdown du dépôt et tenir le [journal de bord](journal-de-bord/README.md) à jour.

## Journal des décisions

### 2026-11-28 — Moteur de jeu (Unity)
- **Décision :** Unity remplace Godot (et l'ébauche Unreal Engine 5 du premier README) afin d'unifier le développement sur **macOS et Windows**.
- **Conséquence :** le projet utilisera Unity (6 LTS recommandé) et C# ; le README principal a été aligné sur ce choix.
- **Statut :** validé par le créateur du projet.

### 2026-11-28 — Vue première personne & rendu 3D ultra-réaliste
- **Décision :** EVORIA est confirmé en **3D ultra-réaliste, vue à la première personne**, compatible **Mac et PC**.
- **Conséquence :** l'hypothèse temporaire de jeu RPG/3e personne avec combat/quêtes/inventaire est retirée au profit de la vision *The First Valley* (immersion naturelle sans avatar, mains ni HUD en v0.1).
- **Statut :** validé par le créateur du projet.
