<p align="center">
  <img src="docs/media/EVORIA_GitHub_Banner_4x1.jpg" alt="EVORIA — vallée boisée traversée par une rivière, au pied de montagnes enneigées" width="100%" />
</p>

<h1 align="center">EVORIA</h1>
<p align="center">Jeu d'exploration et de survie en pleine nature — PC (Windows) &amp; Mac (macOS)</p>

> A world waiting to live again.

**Document de vision et README principal — préproduction**

**The First Valley** est la scène d’exploration disponible sur `main`. Cette première version réunit la vallée, sa prairie interactive, son bassin et la locomotion en vue subjective. Les résultats par plateforme figurent dans le [rapport de validation](docs/VALIDATION.md).

Les modèles Blender réutilisables sont dans [ASSETS_3D_READY](ASSETS_3D_READY/). Le [registre des assets](docs/ASSET_REGISTER.md#bibliothèque-blender-prête) identifie les sources par famille.

`TreeLaboratory` présente le chêne pédonculé et le hêtre commun côte à côte. Le registre donne accès aux sources Blender, aux prefabs HDRP, aux captures et aux mesures. [Registre des arbres](docs/art/trees/README.md)

**F6** ouvre `WildlifeLaboratory` depuis la scène d’exploration. On peut y observer le premier chevreuil articulé d’Evoria et ses réactions à la présence du joueur. [Commandes du laboratoire](docs/SETUP.md#observer-le-chevreuil)

Le [dossier de production des animaux 3D](docs/art/wildlife/README.md) réunit le loup gris animé dans Blender, ses sources et le prompt adaptable à d’autres espèces.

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

La cible est un réalisme cinématographique en temps réel, avec une sensibilité picturale proche des paysages naturels colorés de Terra Nil. La référence graphique privilégie un biome tempéré et une lumière fixe de fin d’après-midi, avec un ciel légèrement nuageux, des ombres douces et quelques rayons lumineux dans le sous-bois. La scène d’exploration de la vallée permet aussi d’essayer un [cycle jour-nuit et météo](docs/GRAPHICS_PIPELINE.md#cycle-jour-nuit-et-météo).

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

La caméra est placée à **1,65 m** et son champ de vision horizontal est réglé à **90°**. Clique dans la vue du jeu pour capturer la souris, puis déplace-toi avec **ZQSD** sur AZERTY ou **WASD** sur QWERTY. **Échap** rend le curseur à l’éditeur ou au bureau. Le `CharacterController` assure le contact avec le sol et les obstacles. Les réglages se trouvent dans `ExplorationCameraSettings.asset`.

## 4. Périmètre et feuille de route

La [checklist de production](docs/PRODUCTION_CHECKLIST.md) détaille le travail à effectuer pour chaque jalon, les vérifications et la répartition des chantiers.

| Version | Objectif | Définition du résultat |
|---|---|---|
| v0.0.1 — Fondation | Dépôt, moteur, caméra, carte de test | Projet compilable, caméra et collisions vérifiées sur les plateformes disponibles |
| v0.1 — Environment | Première vallée | Terrain, éclairage, eau et végétation cohérents ; déplacement et collisions valides |
| v0.2 — Living World | Vie et ambiance | Faune simple, sons naturels, vent et polish graphique |
| v0.3 — Visual Showcase | Démo présentable | Captures originales, optimisation, builds macOS & Windows si possible, mode photo optionnel |
| v0.4+ — Restoration | Prototype de restauration | Une interaction écologique testée dans une scène séparée ; périmètre à définir |
| v1.0 — Jeu | Vision à long terme | Gameplay, progression et biomes à définir après validation des prototypes |

### Hors périmètre initial

Aucun inventaire, personnage jouable visible, combat, crafting, multijoueur, quête, économie, construction, interface complexe, sauvegarde de progression, monde ouvert gigantesque, génération infinie ou simulation écologique complète. Le mouvement de caméra et les collisions ne constituent que le socle technique d'exploration.

### Vision de gameplay ultérieure (hypothèses, non engagements)

Evoria pourrait commencer dans des paysages dégradés, puis proposer de restaurer les sols, l'eau et les habitats. La végétation recoloniserait progressivement les zones restaurées ; la présence d'animaux pourrait refléter la qualité des habitats. Les effets seraient d'abord visibles directement dans le paysage, plutôt que dans un tableau de statistiques. La progression pourrait débloquer de nouveaux biomes ou de nouvelles méthodes de restauration. Ces systèmes devront être conçus et évalués plus tard, sans copier les règles de Terra Nil. Un mode photo et une expérience contemplative indépendante du gameplay pourraient également voir le jour.

## 5. Choix techniques

- **Unity 6.6 `6000.6.2f1`**, **HDRP `17.6.0`** et **C#**. Unity Input System `1.19.0` lit les positions physiques du clavier et le delta de la souris. Les paramètres de caméra sont sérialisés dans un `ScriptableObject`.
- **Windows x64 avec DirectX 12** pour le premier build. macOS Apple Silicon avec Metal reste une cible de validation.
- **Rendu de référence** en espace linéaire, avec soleil directionnel, ciel physique, ambiance issue du ciel, brume volumétrique, exposition fixe, tonemapping ACES et TAA. La scène utilise des primitives et des matériaux `HDRP/Lit`.
- **Évolutions envisagées** pour la vallée de 256 × 256 m. Évaluer Unity Terrain pour le relief, les LOD et l’instanciation pour la végétation, HDRP Water pour le bassin et les ruisseaux, APV ou SSGI pour l’éclairage indirect et SSR pour les reflets. Mesurer chaque option dans un build avant de la retenir. Le [plan technique](docs/ARCHITECTURE_TECHNIQUE.md) détaille les essais.
- **Assets** créés avec Blender ou récupérés auprès de bibliothèques dûment licenciées. Consigner l’origine et les conditions de redistribution dans le [registre](docs/ASSET_REGISTER.md).
- **Git et Git LFS** pour le versionnement. Les scènes, matériaux et `.meta` restent lisibles dans Git avec `Force Text` et `Visible Meta Files`.

La cible indicative reste 60 FPS à 1080p sur un PC dédié, puis un profil mesuré sur Mac Apple Silicon. Les mesures du futur jalon seront prises en Standalone avec la résolution interne, le niveau de qualité, l’upscaling, le GPU et les temps de trame consignés.

## 6. Structure du dépôt

```text
EVORIA/
├── .agents/skills/
├── ASSETS_3D_READY/
├── Assets/
│   ├── HDRPDefaultResources/
│   └── _Project/
│       ├── Environment/Materials/
│       ├── Scenes/L_FirstValley.unity
│       ├── Scripts/Exploration/
│       ├── Settings/
│       └── Tests/{EditMode,PlayMode}/
├── Packages/{manifest.json,packages-lock.json}
├── ProjectSettings/
├── docs/
├── AGENTS.md
├── CHANGELOG.md
└── README.md
```

Le rôle des scripts, de la scène et des assets de réglage est décrit dans l’[architecture de la Fondation](docs/ARCHITECTURE.md). Pour contribuer, consulte les [règles du projet](AGENTS.md), l’[index des compétences Codex](docs/SKILLS_INDEX.md) et le [pipeline graphique](docs/GRAPHICS_PIPELINE.md).

## 7. Mise en route

Prépare Unity Hub, **Unity 6.6 `6000.6.2f1`**, Git et Git LFS. Dans un nouveau dossier de travail, clone le dépôt avec les commandes suivantes.

```bash
git clone https://github.com/Flombt/EVORIA.git
cd EVORIA
git lfs install --local
git lfs pull
```

Ajoute le dossier racine dans Unity Hub et ouvre le projet avec la version indiquée. Dans Unity, ouvre `Assets/_Project/Scenes/L_FirstValley.unity`, puis lance **Play**. La vallée regroupe le terrain, les 63 modèles du pack, le ciel HDRI, le rendu Ultra, les cycles, l’eau interactive et les ambiances. Le menu **Build playable valley** compile cette scène pour Windows ou macOS suivant la cible sélectionnée. [Guide de démarrage](docs/SETUP.md#ouvrir-et-jouer-dans-unity)

## 8. Critères d'acceptation

**Fondation :** ouverture et compilation sans erreur sur macOS et Windows ; scène de test accessible ; caméra invisible à 1,65 m contrôlable au clavier (ZQSD/WASD) et à la souris ; collisions avec sol et obstacles ; aucune dépendance opaque ; dépôt reproductible ; tests et blocages consignés.

**Environnement :** parcours complet sans sortie accidentelle ni chute sous la carte ; relief et végétation cohérents ; éclairage, eau et matériaux PBR fonctionnels ; trois points de vue visuellement convaincants ; pas de texture manquante ou de référence cassée ; performances mesurées et ajustées sur Mac et PC.

**Démo vivante :** au moins une espèce visible avec animation crédible et ambiance sonore si les assets sont disponibles ; captures d'écran prises dans le vrai projet ; limitations clairement documentées.

## 9. GitHub, licences et organisation

Une seule branche principale stable (`main`) et des branches courtes si nécessaire. Commits ciblés : `chore:`, `feat:`, `fix:`, `docs:`. Tags aux jalons réels, pas de copies du projet (`Evoria_v2_final_final`). Exclure `Library/`, `Temp/`, `Obj/`, `Build/`, `Builds/`, `Logs/`, `UserSettings/`, `.vs/`, `.idea/`. Traquer les assets binaires (`.fbx`, `.png`, `.exr`, `.wav`, etc.) via Git LFS (`.gitattributes` configuré) ; vérifier les quotas avant les imports volumineux.

Tenir un registre des assets (source, auteur, licence, version, restrictions, chemin, méthode d'installation). Les droits sur les assets tiers et le moteur ne sont pas ceux du code du projet. Aucune licence open source n'est choisie sans décision du propriétaire. Ne pas utiliser le nom commercial Terra Nil dans le titre ni copier son identité. La disponibilité du nom Evoria comme marque et titre Steam n'a pas été vérifiée.

À chaque jalon, mettre à jour le README, la feuille de route, le journal des changements et les preuves de validation. Les fonctionnalités non testées doivent rester indiquées comme telles. Toute évolution importante du périmètre ou de la direction artistique doit être validée avant d'être engagée.

Le [journal de bord](docs/journal-de-bord/README.md) recense les périmètres de travail, les vérifications et les intégrations entre les équipes.

## 10. Références

- [Terra Nil, référence conceptuelle](https://store.steampowered.com/app/1593030/Terra_Nil/)
- [Unity 6.6 et la version d’éditeur utilisée](https://unity.com/releases/editor/whats-new/6000.6.2f1)
- [High Definition Render Pipeline](https://docs.unity.com/en-us/engine/6000.6/manual/packages-list/packages-all/pack-core/com-unity-render-pipelines-high-definition)
- [Unity Input System 1.19](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/manual/index.html)
- [Git LFS](https://git-lfs.com/)

---

Evoria — un paysage à faire vivre avant d'en faire un jeu.
