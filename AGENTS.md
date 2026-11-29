# Travailler sur Evoria

- Lire le [README](README.md) et le [jalon actif](docs/ROADMAP.md) avant d’intervenir. Développer exclusivement avec Unity 6, C# et HDRP. Lire la version dans `ProjectSettings/ProjectVersion.txt`.
- Au jalon Fondation, limiter les changements à la scène technique, au rendu, à la caméra d’inspection et aux vérifications. Donner la priorité à l’échelle, à la lumière et à la crédibilité des environnements.
- Placer les assets du projet dans `Assets/_Project/`. Employer des noms techniques anglais, le namespace `Evoria` et une documentation française. Utiliser l’éditeur ou les API Unity pour créer les scènes et les assets sérialisés.
- Préserver les fichiers utilisateur, l’historique Git et les GUID. Versionner chaque `.meta` avec son asset. Garder `Force Text` et `Visible Meta Files` actifs. Exclure caches, builds, paramètres utilisateur et secrets.
- Vérifier la licence des assets avant leur import et renseigner le [registre](docs/ASSET_REGISTER.md). Vérifier les attributs Git LFS avant de préparer les binaires source.
- Compiler avec l’éditeur exact, exécuter les vérifications pertinentes et consigner le résultat, la configuration et les étapes reproductibles dans [VALIDATION.md](docs/VALIDATION.md). Une mesure de performance correspond à un build et à des réglages identifiés. Utiliser des captures réelles du moteur.
- Inspecter les modifications locales et la branche distante avant toute intégration. Publier sur le dépôt distant sur demande du propriétaire.

## Compétences Evoria

- Ouvrir [l’index](docs/SKILLS_INDEX.md), choisir la compétence qui porte le livrable et ajouter celles dont les conditions s’appliquent. Lire les `SKILL.md` concernés dans `.agents/skills/` et consulter leurs références selon le besoin. Une correction de caméra appelle les compétences caméra et tests si elle vise une régression.
- Pour une forêt complète, combiner direction artistique, terrain, végétation, génération procédurale, matériaux, éclairage et performance. Pour une cascade avec surface sur mesure et ambiance, prendre terrain, eau, HLSL, VFX Graph, audio et performance.
- Pour choisir un solveur, calibrer l’optique d’un fluide ou coupler plusieurs milieux, utiliser [evoria-advanced-fluid-engineering](.agents/skills/evoria-advanced-fluid-engineering/SKILL.md). Pour le placement et les réglages courants des plans et cours d’eau, partir de [evoria-water-simulation](.agents/skills/evoria-water-simulation/SKILL.md).
- Pour optimiser une scène HDRP, associer performance, rendu HDRP et audit visuel. Pour produire une mousse multicouche avec fonction personnalisée, prendre matériaux, HLSL, assets photoréalistes et direction artistique. [Noms et scénarios de sélection](docs/SKILLS_INDEX.md#scénarios-de-sélection)
- Fonder chaque intervention sur le jalon actif et l’existant. Vérifier les versions dans le manifest et le lock Unity, puis les API dans la documentation officielle de ces versions. Choisir les fonctionnalités natives selon la qualité, le coût et la compatibilité. Pour les travaux de rendu, utiliser le [pipeline graphique](docs/GRAPHICS_PIPELINE.md).
- Utiliser un mètre par unité Unity. Le code du Player est en C#, les shaders emploient les outils graphiques compatibles HDRP et Python sert au prétraitement ou au pipeline hors Player. Toute dépense ou souscription requiert l’autorisation explicite du propriétaire.
