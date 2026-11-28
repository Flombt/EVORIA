# Ciel HDRI et intégration Unity de The First Valley

- **Début** 28 novembre 2026.
- **Responsable** Codex, intégration Unity de la vallée.
- **État** Terminé à l’intégration de cette fiche.
- **Branche ou pull request** `codex/unity-first-valley`, [pull request #3](https://github.com/Flombt/EVORIA/pull/3).
- **Objectif** Livrer un ciel HDRI original de fin d’après-midi et adapter les modèles, les surfaces et les sons à une scène de la vallée sous Unity HDRP.
- **Périmètre** Le dossier `Assets/_Project/Environment/FirstValley/`, une nouvelle scène de vallée, le générateur HDRI, le registre des assets et la documentation de validation.

## Vérifications au départ

- Fondation Unity `6000.6.2f1` et HDRP `17.6.0` relues sur `origin/main` à `3ab2893`. La branche des éléments naturels à `6856a5b` sert de base.
- Les pull requests ouvertes portaient sur le journal et les assets naturels. Aucun autre chantier d’intégration de la vallée n’était visible.

## Avancement

- Création d’un ciel panoramique RGBE original de 2 048 × 1 024 px avec nuages et lumière de fin d’après-midi. Le ciel, son générateur et son aperçu sont versionnés.
- Création du menu Unity qui assemble la vallée dans `L_FirstValley.unity` avec la caméra de la Fondation et un Volume de vallée utilisant le HDRI. Les matériaux HDRP reprennent la palette et les textures existantes.
- Ajout de collisions, d’un départ près du bassin, de deux niveaux de détail allégés pour chaque arbre, d’un mouvement léger à la surface de l’eau et des trois ambiances sonores.

## Vérifications et suite

- Le panorama RGBE et l’aperçu ont été vérifiés localement. La syntaxe des trois scripts C#, leurs références aux assets et les 96 GUID ont été contrôlés. Les 25 textures du lot PBR et les 3 WAV existants ont été régénérés à l’identique à partir de la palette Unity.
- Le HDRI et l’aperçu sont publiés via Git LFS. La pull request d’intégration dépend de la pull request des assets naturels.
- L’éditeur Unity `6000.6.2f1` n’était pas installé sur ce Mac. Générer la scène dans Unity, puis vérifier les références, l’exposition, la marche, les sons et les performances sur Windows et macOS en suivant le [registre](../ASSET_REGISTER.md#ciel-hdri-et-intégration-unity).
