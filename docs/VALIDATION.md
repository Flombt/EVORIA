# Validation du jalon Fondation

Vérifications du 28 novembre 2026 sur Windows 11. Unity `6000.6.2f1` avec HDRP `17.6.0` et Input System `1.19.0`. La machine dispose d’une NVIDIA GeForce RTX 5070 Ti Laptop (11 944 Mo de mémoire vidéo détectés par Unity), de 32 Go de RAM et du pilote NVIDIA `32.0.16.2124`. Git `2.56.0.windows.3` et Git LFS `3.8.1` sont installés. Visual Studio Build Tools 2022 `17.14.37710.0` et Windows SDK `10.0.26100.0` ont été détectés. Le Player Windows utilise Mono.

## Compilation du projet et références

| Vérification | Statut | Preuve |
|---|---|---|
| Résolution des packages et compilation C# dans Unity | Réussi | Import batch et suite EditMode |
| Projet linéaire, pipeline HDRP effectif, DirectX 12, Force Text | Réussi | `UsesHdrpAndReproducibleProjectSettings` |
| Ouverture de `L_PrototypeValley`, scène de démarrage et références de caméra, de matériaux et de Volume | Réussi | `OpensTheStartupSceneWithIntactReferences` |
| Import des fichiers préparés pour GitHub dans un dossier sans `Library`, puis compilation et tests | Réussi | `EditMode-clean.xml` (2/2), `PlayMode-clean.xml` (5/5) |

Après l’assemblage, le test d’ouverture a repéré une référence vide au `ScriptableObject` de réglages de caméra. Le lien sérialisé a été corrigé et la suite EditMode a confirmé son chargement.

## Caméra, contrôles et collisions

Les tests PlayMode chargent la scène par son index de démarrage. Ils utilisent des périphériques virtuels Input System et le même code de déplacement que le Player. Le verrouillage du curseur dépend de la fenêtre du système et se vérifie dans un Player au premier plan.

| Vérification | Statut | Preuve |
|---|---|---|
| Une seule caméra, rig sans rendu visible, apparition et contact au sol à hauteur humaine, recalcul du FOV | Réussi | `StartsAtEyeHeightAndSettlesOnGround` |
| Quatre positions physiques de marche et vitesse diagonale | Réussi | `MovesWithTheFourPhysicalKeyPositions` |
| Arrêt contre le bloc central et contre la bordure | Réussi | `StopsAtTheCenterObstacleAndTheBoundary` |
| Montée et descente de la rampe avec retour au sol | Réussi | `WalksUpAndDownTheRampWithoutLosingTheGround` |
| Rotation, pitch borné à ±80° et suspension des entrées hors capture | Réussi | `ClampsMousePitchAndIgnoresInputWhenReleased` |

## Build et lancement Windows

**Réussi.** Le build Windows x64 Mono s’est terminé avec le code 0 et a produit `Builds/Windows/Evoria.exe`. Le Player a ouvert la scène au point de départ sur Direct3D 12. Après un clic dans la fenêtre, un mouvement de souris a orienté la vue. Les journaux locaux sont `Logs/windows-build.log` et `Logs/windows-player.log`.

**Réussi dans une fenêtre active.** Un contrôle temporaire par événements Input System a confirmé le verrouillage et le masquage du curseur au clic, la marche, la libération avec Échap, l’arrêt des entrées, puis une nouvelle capture au clic. Le journal `Logs/cursor-probe-player.log` confirme également le clavier natif français `0000040C` et les libellés Z et Q aux positions W et A. La frappe sur un clavier QWERTY physique reste à vérifier.

Le journal du Player contient deux messages de diagnostic du moteur concernant la file d’informations Direct3D et le système de réflexion. Le rendu affiché et les contrôles automatisés ont abouti.

## Rendu

**Réussi.** Capture 1280 × 720 de la caméra de départ, calculée dans Unity HDRP sur la RTX 5070 Ti Laptop avec Direct3D 12, niveau 12.2. L’image montre le ciel physique, les ombres du soleil, la rampe et les trois surfaces de test. La cible de rendu est à résolution native avec TAA, exposition fixe de 11,5 EV et tonemapping ACES.

![Rendu HDRP de la scène technique L_PrototypeValley](images/prototype-valley.png)

**Performances représentatives et macOS/Metal** — non exécutés. La mesure sur la vallée dépend de la future scène et la validation Metal nécessite un Mac disponible.

## Reproduire les tests par ligne de commande

Ferme l’éditeur du projet avant d’utiliser la CLI. Lance PowerShell à la racine. [Arguments de l’éditeur Unity](https://docs.unity.com/en-us/engine/6000.6/manual/unity-editor/command-line-arguments/editor)

```powershell
$unity = Join-Path $env:ProgramFiles 'Unity/Hub/Editor/6000.6.2f1/Editor/Unity.exe'
$project = (Get-Location).Path
New-Item -ItemType Directory -Force -Path 'Logs' | Out-Null
foreach ($suite in 'EditMode','PlayMode') {
    $run = Start-Process -FilePath $unity -ArgumentList @(
        '-batchmode', '-nographics', '-projectPath', "`"$project`"", '-runTests',
        '-testPlatform', $suite, '-testResults', "Logs/$suite-acceptance.xml",
        '-logFile', "Logs/$suite-acceptance.log"
    ) -WorkingDirectory $project -WindowStyle Hidden -PassThru -Wait
    if ($run.ExitCode -ne 0) { throw "La suite $suite a échoué. Consulte le XML et le journal." }
}
```

## Vérifier le Player sur un autre poste

1. Suis [SETUP.md](SETUP.md) pour construire le Player. Il doit ouvrir `L_PrototypeValley`, au milieu du bord sud et face à l’obstacle central.
2. Clique dans la fenêtre. Oriente la vue et teste les quatre positions de déplacement avec les touches imprimées sur le clavier. Monte jusqu’au bloc central et vérifie que la caméra s’arrête.
3. Contourne le bloc par la droite, rejoins la rampe et monte sur la plateforme. Redescends et rejoins une bordure. La capsule doit rester sur le sol et dans la zone.
4. Presse Échap. Vérifie que les entrées de déplacement et de rotation cessent et que le curseur redevient accessible. Clique de nouveau pour reprendre le contrôle. Passe dans une autre fenêtre et reviens pour vérifier la libération après perte de focus.
5. Vérifie le rendu et le journal du Player sur chaque plateforme. Consigne les erreurs de shaders, les références manquantes et les écarts lumineux observés.

## Contrôle Git et Git LFS

`git lfs track` confirme les types binaires de production. `git check-attr --all` distingue les scènes et `.meta` textuels, les sources binaires marquées LFS et la capture de documentation. `git check-ignore` confirme l’exclusion des sorties Unity et de l’IDE.

L’index a passé `git diff --cached --check`. Les assets et leurs `.meta` sont présents, leurs GUID sont uniques et les liens Markdown locaux se résolvent. La recherche de chemins personnels et de motifs usuels de secrets dans les fichiers préparés n’a remonté aucun résultat.

## Bibliothèque de compétences Codex

Contrôles du 28 novembre 2026 sur le lot de 28 compétences et ses six références. Les versions des packages graphiques, d’entrée et de test ont été recoupées avec le lock et le cache Unity. Le poste de développement a reporté le Core Ultra 7 255HX, la RTX 5070 Ti Laptop et environ 31,4 Gio de RAM utilisable. Les cibles de trame restent définies dans le [pipeline graphique](GRAPHICS_PIPELINE.md).

### Métadonnées, fichiers et liens

Le validateur de `skill-creator` a accepté les 28 métadonnées. Les noms correspondent aux dossiers et aux entrées de [l’index](SKILLS_INDEX.md). Les 107 liens locaux et ancres se résolvent, et les 34 nouvelles URL ont répondu avec le statut HTTP 200. Rejouer le contrôle en appliquant `scripts/quick_validate.py` à chaque dossier avec Python en UTF-8 et PyYAML disponible. Vérifier les cibles de liens dans la même révision.

### Découverte dans Codex

Le serveur local Codex `0.171.0-alpha.13.2` a reconnu et activé les 28 compétences à la racine et depuis `Assets/_Project/` dans une copie de validation. Pour reproduire ce contrôle, initialiser `codex app-server` sur stdio, puis appeler `skills/list` avec `forceReload` et les deux chemins de travail. Comparer les noms renvoyés et leur état à l’index. [API de découverte](https://learn.chatgpt.com/docs/app-server#skills)

### Scénarios de sélection

La revue indépendante a confronté les descriptions, l’index et les procédures à sept demandes. Elle a aussi vérifié les preuves proposées pour une parcelle forestière et une cascade et conduit à préciser les déclencheurs relatifs à la perte de focus et au renommage d’assets.

| Cas vérifié | Choix principal |
|---|---|
| Forêt avec relief, strates, distribution, lumière et densité à mesurer | `evoria-vegetation-engineering` et les compétences de réalisation correspondant à ces tâches |
| Cascade avec surface en HLSL, impacts GPU et son localisé | `evoria-water-simulation` et les compétences terrain, HLSL, VFX, audio et performance |
| Réflexion HDRP coûteuse sur Ultra | `evoria-performance-engineering` avec rendu HDRP et audit avant/après |
| Roche moussue avec mélange existant et cartes PBR | `evoria-shaderlab-materials` |
| Curseur verrouillé après perte de focus | `evoria-cinematic-camera` avec C# et tests |
| Renommage d’un FBX avec conservation du GUID | `evoria-github-versioning` |
| Rapport Python sur les dimensions et doublons des textures | `evoria-python-automation` |

Cette livraison valide la bibliothèque et ses procédures de sélection. Les mesures dans le Player et les captures de The First Valley relèvent de la production des prochains jalons. Le comportement de sélection implicite peut être observé lors de ces premières tâches.

## Compétence avancée des fluides

Contrôles du 28 novembre 2026 sur Windows avec Unity `6000.6.2f1`. HDRP, Shader Graph et Visual Effect Graph sont résolus en `17.6.0` dans le lock du projet. Le [guide d’intégration](../.agents/skills/evoria-advanced-fluid-engineering/references/hdrp-integration.md) indique les fonctions et limites du package.

| Vérification | Résultat | Reproduction ou preuve |
|---|---|---|
| Format et ressources | Réussi | `quick_validate.py` de `skill-creator` a accepté le dossier. Les 29 références demandées sont présentes et accessibles depuis le `SKILL.md`. Les 223 liens locaux contrôlés se résolvent et l’index contient les 29 compétences du dépôt. |
| Découverte dans Codex | Réussi | `skills/list` avec `forceReload` dans `codex app-server` 0.166.0 a renvoyé les compétences avancée et eau actives à la racine et depuis `Assets/_Project/`. |
| Sélection sur deux demandes | Réussi | La revue indépendante a dirigé le bilan de pluie et le débit autour d’obstacles vers la compétence avancée et le réglage d’un bassin calme vers le guide eau. Le chemin par réservoir ou par tronçon est explicité avant le recours à une grille locale. |
| Scripts Python | 24 essais réussis | Python 3.14.7, profils des quatre modèles rhéologiques pris en charge, bornes et valeurs non finies, CSV de référence, tolérances et rejet d’une fuite transitoire même si le bilan final se ferme. |
| Projet Unity en EditMode | 2 tests réussis | Mode batch sans rendu, avec `OpensTheStartupSceneWithIntactReferences` et `UsesHdrpAndReproducibleProjectSettings`. Relancer la [suite EditMode](#reproduire-les-tests-par-ligne-de-commande). Résultats locaux dans `Logs/fluid-skill-validation/EditMode.xml`. |

Depuis la racine, les deux commandes de référence utilisent uniquement la bibliothèque standard Python.

```powershell
$skill = '.agents/skills/evoria-advanced-fluid-engineering'
python "$skill/scripts/validate_fluid_profile.py" "$skill/assets/templates/fluid-profile.json"
python "$skill/scripts/check_mass_balance.py" "$skill/assets/templates/fluid-mass-balance.csv" --absolute-kg 0.001 --relative 0.001
```

Pour vérifier les refus, utiliser des copies des exemples. Une rugosité à 1,1 doit être rejetée. Dans le CSV, changer la masse du relevé à `t = 1 s` de 12 à 11,9 kg doit déclencher un échec malgré un bilan final correct.

Les 20 scénarios du futur [Fluid Laboratory](../.agents/skills/evoria-advanced-fluid-engineering/references/validation-benchmarks.md) définissent les essais à réaliser une fois les scènes construites. Leur rendu, leurs performances et leur comportement sous Metal restent à mesurer.

## Bannière du README GitHub

Le 29 novembre 2026, le JPEG du kit média EVORIA a été vérifié sur macOS. Il mesure 2 064 × 512 pixels et correspond octet pour octet au fichier fourni. Le chemin relatif de la bannière se résout depuis le README.

Depuis la racine du dépôt, lancer `sips -g pixelWidth -g pixelHeight docs/media/EVORIA_GitHub_Banner_4x1.jpg` pour vérifier les dimensions, puis `git check-attr filter -- docs/media/EVORIA_GitHub_Banner_4x1.jpg` pour confirmer que le JPEG est disponible sans Git LFS. Sur GitHub, ouvrir la page du dépôt et vérifier le chargement de l’image au-dessus du titre EVORIA.
