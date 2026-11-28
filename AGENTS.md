# Travailler sur Evoria

- Lire le [README](README.md) et le [jalon actif](docs/ROADMAP.md) avant d’intervenir. Développer exclusivement avec Unity 6, C# et HDRP. Lire la version dans `ProjectSettings/ProjectVersion.txt`.
- Au jalon Fondation, limiter les changements à la scène technique, au rendu, à la caméra d’inspection et aux vérifications. Donner la priorité à l’échelle, à la lumière et à la crédibilité des environnements.
- Placer les assets du projet dans `Assets/_Project/`. Employer des noms techniques anglais, le namespace `Evoria` et une documentation française. Utiliser l’éditeur ou les API Unity pour créer les scènes et les assets sérialisés.
- Préserver les fichiers utilisateur, l’historique Git et les GUID. Versionner chaque `.meta` avec son asset. Garder `Force Text` et `Visible Meta Files` actifs. Exclure caches, builds, paramètres utilisateur et secrets.
- Vérifier la licence des assets avant leur import et renseigner le [registre](docs/ASSET_REGISTER.md). Vérifier les attributs Git LFS avant de préparer les binaires source.
- Compiler avec l’éditeur exact, exécuter les vérifications pertinentes et consigner le résultat, la configuration et les étapes reproductibles dans [VALIDATION.md](docs/VALIDATION.md). Une mesure de performance correspond à un build et à des réglages identifiés. Utiliser des captures réelles du moteur.
- Inspecter les modifications locales et la branche distante avant toute intégration. Publier sur le dépôt distant sur demande du propriétaire.
