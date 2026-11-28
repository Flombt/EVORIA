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
| v0.3 — Visual Showcase | Démo présentable | Captures originales, optimisation, build Windows si possible, mode photo optionnel |
| v0.4+ — Restoration | Prototype de restauration | Une interaction écologique testée dans une scène séparée ; périmètre à définir |
| v1.0 — Jeu | Vision à long terme | Gameplay, progression et biomes à définir après validation des prototypes |

### Hors périmètre initial

Aucun inventaire, personnage jouable visible, combat, crafting, multijoueur, quête, économie, construction, interface complexe, sauvegarde de progression, monde ouvert gigantesque, génération infinie ou simulation écologique complète. Le mouvement de caméra et les collisions ne constituent que le socle technique d'exploration.

### Vision de gameplay ultérieure (hypothèses, non engagements)

Evoria pourrait commencer dans des paysages dégradés, puis proposer de restaurer les sols, l'eau et les habitats. La végétation recoloniserait progressivement les zones restaurées ; la présence d'animaux pourrait refléter la qualité des habitats. Les effets seraient d'abord visibles directement dans le paysage, plutôt que dans un tableau de statistiques. La progression pourrait débloquer de nouveaux biomes ou de nouvelles méthodes de restauration. Ces systèmes devront être conçus et évalués plus tard, sans copier les règles de Terra Nil. Un mode photo et une expérience contemplative indépendante du gameplay pourraient également voir le jour.

## 5. Choix techniques proposés

- **Moteur : Unreal Engine 5**, version stable installée et compatible avec les dépendances, à consigner dans le dépôt. Ne pas imposer une version expérimentale sans raison.
- **Plateforme initiale : Windows 11**, puis portage éventuel. C++ pour les bases durables (caméra, contrôles, règles) ; Blueprints pour configurer et assembler la scène.
- **Rendu :** DirectX 12 / SM6 si compatible ; Lumen, Virtual Shadow Maps, Nanite sur les meshes compatibles, TSR ; tester chaque réglage sur la machine cible. Ray tracing matériel facultatif, à mesurer. Pas de path tracing comme mode de jeu temps réel.
- **Environnement :** Landscape ou terrain mesh selon besoins ; Foliage et PCG lorsque leur usage est justifié, Water ou solution simple adaptée au ruisseau ; Sky Atmosphere, Directional Light, Sky Light et Exponential Height Fog.
- **Assets :** Blender, Fab ou bibliothèques dûment licenciées ; ne pas ajouter de contenus payants sans accord. Pas de dépendance à un plugin expérimental pour la base.
- **Versionnement :** Git + Git LFS pour les fichiers binaires nécessaires ; ne pas versionner les caches, builds et contenu moteur. Respecter les restrictions de redistribution des assets, même avec Git LFS.

Machine de développement de référence : RTX 5070 Ti (12 Go VRAM), RAM 32 Go. Objectif initial indicatif : 60 FPS à 1080p en mode jeu, réglages High, TSR documenté ; 1440p en objectif secondaire. Mesurer sur un build ou en Standalone, noter résolution interne, upscaling, preset, ray tracing, FPS et frame time. Aucun objectif n'est considéré atteint sans mesure. Le rendu dans l'éditeur n'est pas un benchmark équivalent.

## 6. Architecture cible du dépôt

Les chemins suivants constituent une cible à faire évoluer avec le moteur, pas la preuve que les fichiers existent déjà. `Evoria.uproject` doit être créé par une procédure compatible avec la version installée, et les `.uasset` / `.umap` par Unreal ou ses outils officiels.

```text
Evoria/
├── Evoria.uproject
├── README.md
├── AGENTS.md
├── CHANGELOG.md
├── .gitignore
├── .gitattributes
├── Config/
├── Source/
│   ├── Evoria.Target.cs
│   ├── EvoriaEditor.Target.cs
│   └── Evoria/
│       ├── Evoria.Build.cs
│       ├── Evoria.h / Evoria.cpp
│       ├── Public/Exploration/
│       └── Private/Exploration/
├── Content/Evoria/
│   ├── Maps/
│   ├── Core/
│   ├── Environment/
│   │   ├── Landscape/
│   │   ├── Vegetation/
│   │   ├── Rocks/
│   │   ├── Water/
│   │   └── Lighting/
│   ├── Wildlife/
│   ├── Materials/
│   ├── Audio/
│   ├── VFX/
│   └── Cinematics/
├── Docs/
│   ├── SETUP.md
│   ├── ROADMAP.md
│   ├── ART_DIRECTION.md
│   ├── ARCHITECTURE.md
│   ├── ASSET_REGISTER.md
│   └── VALIDATION.md
└── Scripts/
```

Ne créer que les dossiers utiles maintenant ; documenter les autres comme cibles futures. Les dossiers vides ne sont pas suivis naturellement par Git ; éviter de polluer Content de fichiers factices. Les assets Unreal restent organisés via le Content Browser. Conventions proposées : `L_` pour cartes, `BP_` pour Blueprints, `SM_` pour meshes, `M_` / `MI_` pour matériaux, `T_` pour textures. Code en anglais, documentation principale en français. Définir les réglages de caméra dans un endroit unique, accessibles sans modifier le C++ si possible.

## 7. Mise en route (à compléter au jalon Fondation)

Prérequis : Unreal Engine 5 et une version de Visual Studio avec les outils C++ et SDK Windows supportés par cette version ; Git et Git LFS. Si le projet est fourni complet et les assets redistribuables accessibles :

```bash
git clone <URL_DU_DEPOT>
cd Evoria
git lfs pull
```

Ouvrir `Evoria.uproject` après avoir installé la version documentée du moteur. Générer les fichiers de projet si nécessaire, compiler la cible Editor puis ouvrir la carte de départ et lancer Play. La procédure exacte, les dépendances et la récupération des assets non inclus devront figurer dans `Docs/SETUP.md`. Ne pas considérer ces instructions comme testées tant que la première compilation n'a pas été réalisée.

## 8. Critères d'acceptation

**Fondation :** ouverture et compilation sans erreur sur l'environnement disponible ; carte de test accessible ; caméra invisible contrôlable au clavier/souris ; collisions avec sol et obstacle ; aucune dépendance opaque ; dépôt reproductible ; tests et blocages consignés.

**Environnement :** parcours complet sans sortie accidentelle ni chute sous la carte ; relief et végétation cohérents ; éclairage, eau et matériaux fonctionnels ; trois points de vue visuellement convaincants ; pas de texture manquante ou de référence cassée ; performances mesurées et ajustées.

**Démo vivante :** au moins une espèce visible avec animation crédible et ambiance sonore si les assets sont disponibles ; captures d'écran prises dans le vrai projet ; limitations clairement documentées.

## 9. GitHub, licences et organisation

Préférer un dépôt privé au départ, nommé `Evoria` ou `evoria`. Une seule version principale de travail, branche `main` stable et branches courtes si nécessaire. Commits ciblés : `chore:`, `feat:`, `fix:`, `docs:`. Tags aux jalons réels, pas de copies de projet `Evoria_v2_final_final` dans le dépôt. Exclure notamment `Binaries/`, `Intermediate/`, `Saved/`, `DerivedDataCache/`, `.vs/` et les projets IDE générés. Traquer les `.uasset` et `.umap` redistribuables via Git LFS avant de les committer ; vérifier les quotas avant les imports volumineux.

Tenir un registre des assets (source, auteur, licence, version, restrictions, chemin, méthode d'installation). Les droits sur les assets tiers et le moteur ne sont pas ceux du code du projet. Aucune licence open source n'est choisie sans décision du propriétaire. Ne pas utiliser le nom commercial Terra Nil dans le titre ni copier son identité. La disponibilité du nom Evoria comme marque et titre Steam n'a pas été vérifiée.

À chaque jalon, mettre à jour le README, la feuille de route, le journal des changements et les preuves de validation. Les fonctionnalités non testées doivent rester indiquées comme telles. Toute évolution importante du périmètre ou de la direction artistique doit être validée avant d'être engagée.

## 10. Références

- Terra Nil (référence conceptuelle) : https://store.steampowered.com/app/1593030/Terra_Nil/
- Unreal Engine : https://dev.epicgames.com/documentation/en-us/unreal-engine/
- Lumen : https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-technical-details-in-unreal-engine
- Nanite : https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-technical-details
- Git LFS : https://git-lfs.com/

---

Evoria — un paysage à faire vivre avant d'en faire un jeu.
