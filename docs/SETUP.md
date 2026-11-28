# Installer et lancer Evoria

## Prérequis

| Élément | Configuration |
|---|---|
| Éditeur | Unity **6000.6.2f1**, révision `770e33f6875c` |
| Packages | HDRP `17.6.0`, Input System `1.19.0`, Unity Test Framework `1.8.0` |
| Windows | Module Standalone Windows x64 Mono et GPU compatible DirectX 12 |
| macOS | Éditeur Apple Silicon, GPU Metal et module macOS Build Support pour produire un Player |
| Dépôt | Git et Git LFS |

Les versions stables `6000.6.2f1` et `6000.2.13f1` étaient installées sur la machine de développement. La Fondation utilise `6000.6.2f1` pour sa version stable plus récente et le module Windows déjà présent. La révision verrouillée se trouve dans `ProjectSettings/ProjectVersion.txt`. [Notes de version Unity](https://unity.com/releases/editor/whats-new/6000.6.2f1)

Le Package Manager résout les dépendances depuis `Packages/manifest.json` et `Packages/packages-lock.json` au premier import. Les fichiers de scène et les matériaux du jalon sont dans le dépôt. [Registre des assets](ASSET_REGISTER.md)

## Ouvrir et compiler dans Unity

```bash
git clone https://github.com/Flombt/EVORIA.git
cd EVORIA
git lfs install --local
git lfs pull
```

1. Dans Unity Hub, sélectionne **Projects → Add → Add project from disk**, puis le dossier qui contient `Assets`, `Packages` et `ProjectSettings`.
2. Ouvre-le avec **6000.6.2f1**. Attends la fin de l’import et de la compilation C#.
3. Dans la fenêtre Project, ouvre `Assets/_Project/Scenes/L_PrototypeValley.unity`, puis lance **Play**. L’éditeur rouvre ensuite la dernière scène utilisée dans la session locale.
4. Clique dans la vue Game pour capturer la souris. Déplace-toi avec **ZQSD** sur AZERTY ou **WASD** sur QWERTY. **Échap** libère le curseur et suspend la marche et la rotation. Un nouveau clic reprend le contrôle.

## Compiler et lancer le Player Windows

Dans Unity, ouvre **File → Build Profiles**, sélectionne **Windows**, architecture **Intel 64-bit**, et vérifie que `L_PrototypeValley` est la première scène de la liste. Lance **Build And Run** vers `Builds/Windows/Evoria.exe`. Conserve l’exécutable et son dossier `Evoria_Data` ensemble.

Pour compiler depuis PowerShell, ferme la session Unity du projet, puis exécute les commandes suivantes à la racine. Adapte `$unity` si Unity Hub utilise un autre emplacement d’installation. [Arguments de l’éditeur Unity](https://docs.unity.com/en-us/engine/6000.6/manual/unity-editor/command-line-arguments/editor)

```powershell
$unity = Join-Path $env:ProgramFiles 'Unity/Hub/Editor/6000.6.2f1/Editor/Unity.exe'
$project = (Get-Location).Path
New-Item -ItemType Directory -Force -Path 'Logs','Builds/Windows' | Out-Null
$build = Start-Process -FilePath $unity -ArgumentList @(
    '-batchmode', '-nographics', '-quit', '-projectPath', "`"$project`"",
    '-buildTarget', 'win64', '-buildWindows64Player', 'Builds/Windows/Evoria.exe',
    '-logFile', 'Logs/windows-build.log'
) -WorkingDirectory $project -WindowStyle Hidden -PassThru -Wait
if ($build.ExitCode -ne 0) { throw "Unity a échoué. Consulte Logs/windows-build.log." }
& './Builds/Windows/Evoria.exe' -logFile 'Logs/windows-player.log'
```

Le Player s’ouvre dans une fenêtre de 1280 × 720 par défaut. **Alt+F4** ferme la fenêtre Windows après libération du curseur.

## Vérifier sur macOS

Sur un Mac Apple Silicon, ajoute le même dépôt dans Unity Hub et ouvre-le avec la même version d’éditeur et Metal. Dans **Build Profiles**, sélectionne **macOS**, puis **Apple Silicon** ou **Intel 64-bit + Apple Silicon** selon la cible. Lance un build vers `Builds/macOS/Evoria.app`. Vérifie la Console, le rendu et les contrôles dans le Player selon le [protocole de validation](VALIDATION.md). [Compatibilité des pipelines Unity](https://docs.unity.com/en-us/engine/6000.6/manual/render-pipelines/choose-a-render-pipeline/feature-comparison)
