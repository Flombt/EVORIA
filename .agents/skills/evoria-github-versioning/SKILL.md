---
name: evoria-github-versioning
description: >-
  Préparer ou vérifier le versionnement d’Evoria sur Git ou GitHub, les déplacements et renommages d’assets Unity avec GUID et .meta, Git LFS et les conflits.
---

# Versionnement Unity sur GitHub

Pour une livraison d’asset naturel, prendre les fichiers définis par le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). Préserver les références Unity des ressources concernées.

1. Inspecte l’arbre de travail et l’index avant intégration. Identifie les changements déjà préparés par le propriétaire et l’état de la branche distante concernée. Utilise le point de comparaison du dépôt et vérifie le diff à la portée de la tâche. L’historique Git suit les jalons et versions.
2. Vérifie les paires asset–`.meta` sous `Assets` et les réglages nécessaires de `Packages` et `ProjectSettings`. Déplace via Unity ou conserve le `.meta` d’origine au déplacement pour préserver le GUID. En conflit, garde les références cohérentes, puis rouvre scènes et prefabs concernés dans l’éditeur exact pour les changements de contenu Unity.
3. Examine `.gitignore` pour les caches, builds et réglages personnels. Avec `git check-attr filter -- chemin`, vérifie l’attribut des textures, modèles, sons et autres sources volumineuses. Après préparation autorisée, inspecte le pointeur LFS dans l’index et la présence du contenu local. Vérifie les quotas et les droits avant un transfert volumineux.
4. Prépare le diff ciblé, vérifie les fichiers dans l’index, les licences, le contrôle `git diff --cached --check` et les validations applicables. Si une publication est demandée, respecte la branche et la portée autorisées. [Règles du dépôt](../../../AGENTS.md)

## Exemple et validation

Pour renommer un modèle de souche, examine le déplacement et le `.meta` en paire, vérifie le même GUID et les références dans le prefab existant. Contrôle l’attribut LFS du nouveau chemin. Un asset manquant sur un autre poste demande de distinguer la référence Unity cassée d’un pointeur LFS dont le contenu manque.

Associe `evoria-config-build-tooling` pour un workflow et `evoria-photorealistic-assets` pour les conditions des sources distribuées. [Git LFS](https://git-lfs.com/), [GitHub et Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage)
