---
name: evoria-config-build-tooling
description: >-
  Modifier ou diagnostiquer les manifests Unity, Build Profiles, scripts PowerShell ou Bash et workflows de validation GitHub Actions d’Evoria.
---

# Configuration et compilation

Pour un build de validation d’assets naturels, utiliser les critères d’import et de rendu du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Identifie la cible, la version d’éditeur et la configuration réellement sélectionnée. Compare `Packages/manifest.json` et `Packages/packages-lock.json` pour voir les dépendances directes et les résolutions transitives. Pour un changement de package, examine les notes de version et laisse Unity résoudre le lock avant de revoir le diff.
2. Sélectionne les réglages de projet et profils de build via l’éditeur ou ses API. Respecte le profil et les plateformes du [guide de démarrage](../../../docs/SETUP.md). Un changement de scène de démarrage se vérifie dans le Player, avec ses références, son rendu et son API graphique effective.
3. Donne aux scripts un point d’entrée reproductible, des chemins et arguments entre guillemets adaptés au shell, des sorties hors des sources et un code retour exploitable. Vérifie aussi le rapport Unity et l’existence de l’artefact attendu. Pour une CLI Unity, réutilise la procédure du dépôt et traite le verrou d’un projet déjà ouvert avant de relancer. [Procédure de validation](../../../docs/VALIDATION.md)
4. Dans un workflow GitHub Actions demandé, identifie l’OS, l’éditeur, les modules, les conditions de licence et les artefacts. Garde les secrets dans le mécanisme GitHub prévu, masque les valeurs dans les journaux et lie toute réutilisation du cache aux versions de plateforme, éditeur et packages. Une compilation IPA relève de la demande explicite en cours.

## Exemple et validation

Pour fiabiliser une compilation Windows, teste un chemin de projet avec espaces, un échec de compilation et le cas nominal. Vérifie le code retour, le journal, le fichier du Player et son lancement. Vérifie séparément les commandes Bash et les modules du poste macOS pour un changement qui les vise. Inscris chaque cible effectivement vérifiée dans le rapport de validation.

Associe `evoria-testing-debugging` pour les suites Unity, `evoria-github-versioning` pour les fichiers à versionner et `evoria-hdrp-rendering` si les profils modifient le pipeline. [Arguments de l’éditeur](https://docs.unity.com/en-us/engine/6000.6/manual/unity-editor/command-line-arguments/editor), [Syntaxe des workflows GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
