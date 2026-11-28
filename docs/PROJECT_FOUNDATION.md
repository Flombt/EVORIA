# Fondations du projet EVORIA

> Document de référence évolutif. Les éléments marqués « à définir » ne sont pas encore des décisions de conception.

## Vision validée

- **Nom :** EVORIA
- **Genre :** RPG / aventure
- **Dimension :** 3D
- **Mode :** solo
- **Direction artistique :** réaliste
- **Plateformes visées :** Windows et macOS
- **Moteur :** Unity (choix confirmé)
- **Langage de gameplay :** C#

## Principes de développement

1. Construire d'abord un prototype jouable de petite taille avant d'étendre le monde.
2. Séparer les systèmes (joueur, interaction, combat, quêtes, inventaire, interface, sauvegarde).
3. Garder les données de conception configurables, notamment avec des ScriptableObjects lorsque cela est pertinent.
4. Préserver la compatibilité Windows/macOS et tester régulièrement les deux plateformes.
5. Documenter les décisions validées et les changements de direction dans le dépôt.
6. Ne pas considérer les propositions non validées comme des caractéristiques définitives du jeu.

## Choix techniques initiaux

- **Unity :** utiliser une version LTS prise en charge au moment de la création du projet. La version exacte sera consignée avec le projet Unity.
- **Rendu :** commencer par évaluer URP pour sa polyvalence et ses performances multiplateformes. HDRP reste une option seulement si les exigences visuelles et les plateformes cibles le justifient.
- **Langage :** C#.
- **Contrôles :** Unity Input System.
- **Caméra :** à définir. Une caméra à la troisième personne est une hypothèse de départ, pas encore validée.
- **Cinématique/caméra :** Cinemachine pourra être ajouté si nécessaire.
- **Données de jeu :** ScriptableObjects pour les définitions de contenu adaptées ; données de sauvegarde séparées des assets.
- **Versionnement :** GitHub. Configurer Unity avec Visible Meta Files et Asset Serialization en mode Force Text ; utiliser un .gitignore Unity adapté.

## Architecture cible (provisoire)

Le projet sera organisé en modules à responsabilités limitées :

- **Core** : démarrage, état de jeu, événements et services transversaux strictement nécessaires.
- **Player** : déplacement, caméra, animation et état du joueur.
- **Interaction** : détection et exécution des interactions.
- **Combat** : attaques, défense, dégâts et comportements de combat.
- **Characters** : personnages non joueurs et comportements associés.
- **Quests** : objectifs, progression et récompenses.
- **Inventory** : objets, équipement et consommables.
- **Dialogue** : conversations et choix narratifs.
- **World** : scènes, zones, points d'intérêt et environnement.
- **UI** : menus, HUD et interfaces de systèmes.
- **SaveSystem** : sérialisation, sauvegarde et chargement.
- **Audio** : musique et effets sonores.

Les modules communiqueront par interfaces et événements lorsque cela réduit le couplage. Éviter un « GameManager » monolithique et les singletons globaux pour chaque système. Les dépendances exactes seront précisées à mesure que le prototype se construit.

## Structure Unity envisagée

\`\`\`
Assets/
  _Project/
    Art/
      Characters/
      Environments/
      Materials/
      UI/
    Audio/
    Prefabs/
      Characters/
      Environment/
      UI/
    Scenes/
      Bootstrap/
      Prototype/
    Scripts/
      Core/
      Player/
      Interaction/
      Combat/
      Characters/
      Quests/
      Inventory/
      Dialogue/
      World/
      UI/
      SaveSystem/
      Audio/
    ScriptableObjects/
    Settings/
    Tests/
  ThirdParty/
Packages/
ProjectSettings/
Docs/
\`\`\`

Cette arborescence est indicative. Elle pourra être ajustée à partir des besoins réels et des conventions Unity retenues.

## Prototype jouable (MVP) proposé

Le premier jalon jouable devra permettre de :
- lancer une partie et charger une petite scène 3D ;
- contrôler un personnage ;
- explorer une zone limitée ;
- interagir avec un objet ou un personnage ;
- déclencher un dialogue simple ;
- accomplir un objectif élémentaire ;
- sauvegarder puis recharger une progression minimale.

Le combat, l'inventaire avancé, le monde ouvert, la météo, le cycle jour/nuit et les systèmes de progression complexes ne seront ajoutés qu'après validation du socle, sauf décision de conception contraire.

## Éléments de conception à définir

- Univers, époque et tonalité narrative.
- Histoire principale et rôle du joueur.
- Caméra (première ou troisième personne).
- Style de déplacement et rythme de jeu.
- Présence et nature de la magie ou des technologies.
- Système de combat.
- Structure du monde (zones connectées, monde ouvert, niveaux).
- Durée et ampleur visées.
- Configuration matérielle minimale et niveau de réalisme visuel.

## Règle de tenue du dépôt

Les réponses de conception qui apportent une décision durable, une spécification, une architecture ou une tâche concrète seront consignées dans les fichiers adaptés du dépôt. Les hypothèses seront explicitement identifiées. Les raisonnements internes privés ne sont pas publiés ; le dépôt contiendra les conclusions, leurs justifications utiles et les décisions vérifiables.

## Journal des décisions

### 2026-11-28 — Moteur de jeu
- **Décision :** Unity remplace la recommandation initiale de Godot.
- **Conséquence :** le projet utilisera Unity et C# ; les choix de packages et la version LTS seront confirmés lors de l'initialisation du projet.
- **Statut :** validé par le créateur du projet.
