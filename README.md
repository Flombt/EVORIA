# EVORIA

> A world waiting to live again.

**Document de vision et README principal — v0.1.0 (préproduction)**  
**Statut :** concept défini, prototype à construire. Les fonctionnalités décrites comme cibles ne sont pas encore implémentées.

## 1. Présentation

Evoria est un projet de jeu vidéo solo en 3D à la première personne, centré sur l'immersion dans des écosystèmes naturels, leur beauté et, à terme, leur restauration. Le projet s'inspire de l'approche écologique et contemplative de Terra Nil (Free Lives), sans reproduire ses cartes, ses assets, son interface ni ses règles de jeu. Evoria doit acquérir une identité originale : le joueur n'observe plus la nature d'en haut, il se trouve au milieu d'elle.

La première version n'est pas un jeu complet. C'est une démonstration environnementale interactive permettant de parcourir un paysage naturel de haute qualité. Elle doit prouver la direction artistique et la faisabilité technique avant de consacrer du temps aux mécaniques de jeu.

**Promesse :** donner l'impression de pénétrer dans un paysage vivant, crédible et cinématographique, où la lumière, l'eau, la végétation, le relief et la faune forment un ensemble cohérent.

## 2. Piliers du projet

- **Immersion :** vue subjective au niveau des yeux, déplacements fluides, aucun avatar, aucune arme ni mains visibles.
- **Qualité avant quantité :** un petit espace riche en détails vaut mieux qu'un monde ouvert vide.
- **Nature vivante :** végétation, animaux, eau, vent, particules, ambiance sonore et variations naturelles cohérentes.
- **Réalisme artistique :** matériaux et lumière crédibles, composition soignée et couleurs naturelles légèrement stylisées ; éviter un rendu gris, uniforme ou artificiellement saturé.
- **Contemplation :** aucune pression, aucun combat ni objectif obligatoire dans le prototype.
- **Évolutivité :** séparer exploration, environnement et futurs systèmes de restauration sans construire à l'avance un moteur de simulation complexe.

## 3. Première expérience : The First Valley (nom de travail)

### Carte de référence

Une vallée tempérée entourée de reliefs boisés, traversée par un cours d'eau qui débouche dans un petit bassin. Taille proposée : **256 × 256 mètres environ** pour la zone réellement explorable, à ajuster après mesure des performances. L'arrière-plan peut suggérer un paysage plus vaste grâce à un relief distant simplifié. Une boucle de promenade de 2 à 4 minutes relie les points d'intérêt.

| Zone | Composition visuelle | Rôle |
|---|---|---|
| Point de départ | Clairière, herbes, arbres espacés | Découverte immédiate du paysage |
| Forêt | Troncs, fougères, mousses, sous-bois | Immersion et jeu d'ombres |
| Ruisseau | Berges rocheuses, eau, plantes riveraines | Mouvement et contraste visuel |
| Bassin | Reflets, végétation humide, rochers | Point focal et pause contemplative |
| Prairie | Fleurs sauvages, herbes hautes, insectes | Ouverture et diversité de silhouettes |
| Belvédère | Relief doux, panorama de la vallée | Image emblématique du prototype |

Le relief guide naturellement le déplacement. Éviter les limites visuellement abruptes : utiliser pentes, roches ou boisements, tout en empêchant la caméra de sortir de la zone. Prévoir des chemins lisibles et des espaces accessibles sans saut.

### Direction artistique

La cible est un réalisme cinématographique en temps réel, avec une sensibilité picturale proche des paysages naturels colorés de Terra Nil. Le prototype privilégie un seul biome et un moment de journée : lumière de fin d'après-midi, ciel légèrement nuageux, ombres douces et quelques rayons lumineux dans le sous-bois. Pas de cycle jour/nuit en V0.1.

| Élément | Attendu artistique |
|---|---|
| Terrain | Relief naturel, transitions terre/herbe/roche, absence de répétitions évidentes |
| Végétation | Variété d'échelles, distribution par zones, mouvement léger au vent |
| Eau | Reflets, rides, variation de profondeur apparente, jonction crédible avec les berges |
| Lumière | Soleil, lumière indirecte, ciel, exposition maîtrisée, brume légère |
| Matériaux | PBR, relief de surface, variations naturelles, textures adaptées à la distance |
| Faune | Cerfs, oiseaux ou papillons adaptés au biome ; commencer par une espèce correctement intégrée |
| Son | Vent, eau, oiseaux, sons spatialisés discrets ; après le premier jalon visuel |
| Effets | Pollen ou insectes discrets, sans surcharge de particules ni effets décoratifs gratuits |

La faune n'est pas une mécanique de jeu : un oiseau en vol ou un animal animé sur un trajet simple suffit. Pas d'IA animale avancée, de reproduction ou de chaîne alimentaire pour la première démo. Les assets temporaires doivent être identifiés ; ne pas prétendre avoir créé des animaux réalistes si aucun modèle compatible et licencié n'est disponible.

### Caméra et déplacements

Caméra subjective invisible à hauteur humaine (~1,65 m), contrôle souris et clavier, vitesse de marche configurable, collisions simples et gravité ou suivi du sol. Pas d'avatar visible, de mains, d'arme, de HUD permanent, de réticule ou d'animations humaines. Prévoir ZQSD et WASD, Échap pour libérer la souris/quitter selon le mode. Pas de déplacement à travers le terrain ; mode caméra libre de développement facultatif, clairement séparé du mode normal. FOV horizontal initial proposé : 90°, ajustable. Éviter le head bob agressif et le motion blur excessif.

## 4. Périmètre et feuille de route

| Version | Objectif | Définition du résultat |
|---|---|---|
| v0.0.1 — Fondation | Dépôt, moteur, caméra, carte de test | Projet ouvert/compilé si environnement disponible, déplacement contrôlable, documentation de démarrage |
| v0.1 — Environment | Première vallée | Terrain, éclairage, eau et végétation cohérents ; déplacement et collisions valides |
| v0.2 — Living World | Vie et ambiance | Faune simple, sons naturels, vent et polish graphique |
| v0.3 — Visual Showcase | Démo présentable | Captures originales, optimisation, builds macOS & Windows si possible, mode photo optionnel |
| v0.4+ — Restoration | Prototype de restauration | Une interaction écologique testée dans une scène séparée ; périmètre à définir |
| v1.0 — Jeu | Vision à long terme | Gameplay, progression et biomes à définir après validation des prototypes |

### Hors périmètre initial

Aucun inventaire, personnage jouable visible, combat, crafting, multijoueur, quête, économie, construction, interface complexe, sauvegarde de progression, monde ouvert gigantesque, génération infinie ou simulation écologique complète. Le mouvement de caméra et les collisions ne constituent que le socle technique d'exploration.

### Vision de gameplay ultérieure (hypothèses, non engagements)

Evoria pourrait commencer dans des paysages dégradés, puis proposer de restaurer les sols, l'eau et les habitats. La végétation recoloniserait progressivement les zones restaurées ; la présence d'animaux pourrait refléter la qualité des habitats. Les effets seraient d'abord visibles directement dans le paysage, plutôt que dans un tableau de statistiques. La progression pourrait débloquer de nouveaux biomes ou de nouvelles méthodes de restauration. Ces systèmes devront être conçus et évalués plus tard, sans copier les règles de Terra Nil. Un mode photo et une expérience contemplative indépendante du gameplay pourraient également voir le jour.

## 5. Choix techniques validés et propositions

- **Moteur : Unity (version LTS recommandée : Unity 6 LTS / 6000.0.x)** — choix confirmé pour concilier rendu 3D ultra-réaliste, prototypage rapide et export natif **macOS et Windows**. La version exacte sera figée lors de l'initialisation du projet Unity.
- **Plateformes cibles : macOS (Apple Silicon / Universal) et PC (Windows 10/11)** dès la fondation, avec tests réguliers sur les deux OS.
- **Langage :** **C#** pour les systèmes durables (contrôleur première personne, caméra, entrées, gestion de scène, futurs systèmes de restauration) et **ScriptableObjects** pour les paramètres de jeu et configurations modulaires.
- **Rendu : HDRP (High Definition Render Pipeline)** recommandé pour viser le réalisme cinématographique (ciel physique, brume volumétrique, eau avancée, éclairage indirect / SSGI, post-traitement filmique) avec profils scalables sur **Metal (macOS)** et **DirectX 12 / Vulkan (Windows)**. Pas de ray tracing matériel obligatoire (optionnel sur GPU Windows compatibles), et pas de path tracing temps réel. *(Alternative documentée dans [docs/ARCHITECTURE_TECHNIQUE.md](docs/ARCHITECTURE_TECHNIQUE.md) : URP si la compatibilité avec des machines plus modestes prime).*
- **Environnement :** Unity Terrain (256 × 256 m pour *The First Valley* + relief lointain simplifié), matériaux PBR haute résolution, végétation avec shaders à vent et LODs, système d'eau Unity HDRP Water (ou shader dédié ruisseau/bassin), Volume Framework (Sky, Fog, Exposure, Tonemapping ACES).
- **Entrées :** Unity Input System (support ZQSD et WASD, souris, Échap).
- **Assets :** Blender (modélisation/optimisation), Unity Asset Store ou bibliothèques PBR dûment licenciées (Poly Haven, AmbientCG, Quixel/Fab si licence compatible Unity) ; ne pas ajouter de contenus payants sans accord.
- **Versionnement :** Git + Git LFS pour les binaires ; **Visible Meta Files** et **Asset Serialization = Force Text** obligatoires ; ne pas versionner `Library/`, `Temp/`, `Build/`, `Logs/` ni les projets IDE générés.

Cible de performance indicative : 60 FPS à 1080p sur PC dédié (ex. RTX 5070 Ti 12 Go VRAM, 32 Go RAM) et profil fluide dédié sur Mac Apple Silicon, mesuré sur un build Standalone (et non dans l'éditeur), en consignant résolution, upscaling/qualité, FPS et frame time.

## 6. Architecture cible du dépôt

Les chemins suivants constituent l'architecture cible du projet Unity (à créer lors de l'initialisation avec Unity Hub / Unity Editor ; la documentation vit dès maintenant dans `docs/`).

```text
EVORIA/
├── README.md
├── AGENTS.md
├── .gitignore
├── .gitattributes
├── docs/
│   ├── PROJECT_FOUNDATION.md
│   ├── ARCHITECTURE_TECHNIQUE.md
│   ├── journal-de-bord/
│   ├── SETUP.md                  (à créer à l'initialisation Unity)
│   ├── ROADMAP.md                (cible)
│   ├── ART_DIRECTION.md          (cible)
│   ├── ASSET_REGISTER.md         (cible)
│   └── VALIDATION.md             (cible)
├── Assets/                       (créé à l'init Unity)
│   ├── _Project/
│   │   ├── Art/
│   │   │   ├── Environments/
│   │   │   ├── Materials/
│   │   │   ├── Vegetation/
│   │   │   ├── Water/
│   │   │   └── Wildlife/
│   │   ├── Audio/
│   │   ├── Prefabs/
│   │   ├── Scenes/
│   │   │   ├── Bootstrap/
│   │   │   └── FirstValley/
│   │   ├── Scripts/
│   │   │   ├── Core/
│   │   │   ├── Player/
│   │   │   ├── Environment/
│   │   │   ├── Wildlife/
│   │   │   ├── Audio/
│   │   │   └── DevTools/
│   │   ├── ScriptableObjects/
│   │   └── Settings/
│   └── ThirdParty/
├── Packages/                     (créé à l'init Unity)
└── ProjectSettings/              (créé à l'init Unity)
```

Ne créer que les dossiers utiles maintenant ; éviter les dossiers vides inutiles dans `Assets/`. Toujours versionner chaque `.meta` avec son asset correspondant. Code C# en anglais, documentation principale en français. Centraliser les réglages de caméra/déplacement dans un `ScriptableObject` unique modifiable sans recompiler.

## 7. Mise en route (à compléter au jalon Fondation)

Prérequis : **Unity Hub** + **Unity 6 LTS** (version exacte à figer dans `ProjectSettings/ProjectVersion.txt`), **Git** et **Git LFS**, éditeur C# (VS Code, Rider ou Visual Studio).

```bash
git clone https://github.com/Flombt/EVORIA.git
cd EVORIA
git lfs pull
```

Ouvrir le dossier du dépôt dans **Unity Hub** une fois le projet Unity initialisé, laisser Unity importer les packages et compiler les shaders (Metal sur macOS, DX12/Vulkan sur Windows), puis ouvrir la scène de départ (`Assets/_Project/Scenes/FirstValley/...`) et lancer Play. La procédure exacte figurera dans `docs/SETUP.md` une fois la première compilation réalisée sur Mac et PC.

## 8. Critères d'acceptation

**Fondation :** ouverture et compilation sans erreur sur macOS et Windows ; scène de test accessible ; caméra invisible à 1,65 m contrôlable au clavier (ZQSD/WASD) et à la souris ; collisions avec sol et obstacles ; aucune dépendance opaque ; dépôt reproductible ; tests et blocages consignés.

**Environnement :** parcours complet sans sortie accidentelle ni chute sous la carte ; relief et végétation cohérents ; éclairage, eau et matériaux PBR fonctionnels ; trois points de vue visuellement convaincants ; pas de texture manquante ou de référence cassée ; performances mesurées et ajustées sur Mac et PC.

**Démo vivante :** au moins une espèce visible avec animation crédible et ambiance sonore si les assets sont disponibles ; captures d'écran prises dans le vrai projet ; limitations clairement documentées.

## 9. GitHub, licences et organisation

Une seule branche principale stable (`main`) et des branches courtes si nécessaire. Commits ciblés : `chore:`, `feat:`, `fix:`, `docs:`. Tags aux jalons réels, pas de copies du projet (`Evoria_v2_final_final`). Exclure `Library/`, `Temp/`, `Obj/`, `Build/`, `Builds/`, `Logs/`, `UserSettings/`, `.vs/`, `.idea/`. Traquer les assets binaires (`.fbx`, `.png`, `.exr`, `.wav`, etc.) via Git LFS (`.gitattributes` configuré) ; vérifier les quotas avant les imports volumineux.

Suivre les [consignes de coordination](AGENTS.md) pour relire l'état du dépôt à chaque nouvelle demande et réserver les périmètres de travail. Tenir le [journal de bord](docs/journal-de-bord/README.md) à jour avec les tâches, résultats, erreurs et passages de relais.

Tenir un registre des assets (source, auteur, licence, version, restrictions, chemin, méthode d'installation). Les droits sur les assets tiers et le moteur ne sont pas ceux du code du projet. Aucune licence open source n'est choisie sans décision du propriétaire. Ne pas utiliser le nom commercial Terra Nil dans le titre ni copier son identité. La disponibilité du nom Evoria comme marque et titre Steam n'a pas été vérifiée.

À chaque jalon, mettre à jour le README, la feuille de route, le journal des changements et les preuves de validation. Les fonctionnalités non testées doivent rester indiquées comme telles. Toute évolution importante du périmètre ou de la direction artistique doit être validée avant d'être engagée.

## 10. Références

- Terra Nil (référence conceptuelle) : https://store.steampowered.com/app/1593030/Terra_Nil/
- Unity Documentation (Unity 6 LTS) : https://docs.unity3d.com/Manual/
- Unity HDRP (High Definition Render Pipeline) : https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@latest
- Unity Input System : https://docs.unity3d.com/Packages/com.unity.inputsystem@latest
- Git LFS : https://git-lfs.com/

---

Evoria — un paysage à faire vivre avant d'en faire un jeu.
