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

## Ouvrir et jouer dans Unity

```bash
git clone https://github.com/Flombt/EVORIA.git
cd EVORIA
git lfs install --local
git lfs pull
```

1. Dans Unity Hub, sélectionne **Projects → Add → Add project from disk**, puis le dossier qui contient `Assets`, `Packages` et `ProjectSettings`.
2. Ouvre-le avec **6000.6.2f1**. Attends la fin de l’import et de la compilation C#.
3. Dans le panneau **Project**, ouvre `Assets/_Project/Scenes/L_FirstValley.unity`. Cette scène est en première position dans la liste des scènes de build.
4. Lance **Play** et clique dans la vue Game pour capturer la souris. Déplace-toi avec **ZQSD** sur AZERTY ou **WASD** sur QWERTY. Maintiens **Maj** pour courir et appuie sur **Espace** pour sauter. Dans le bassin, le personnage passe à la nage avec la profondeur. Maintiens **Ctrl** pour plonger ou **Espace** pour remonter. **Échap** libère le curseur et suspend les commandes. Un nouveau clic reprend le contrôle.

Pour reconstruire ou compléter la scène, utilise **EVORIA → First Valley → Create or open HDRP scene**. Le générateur utilise les prefabs du rig et du soleil.

Le réglage **Camera Motion** du composant **Immersive Locomotion** réduit le balancement et les mouvements d’impact. Les sons gardent leur cadence quand l’effet caméra est ramené à zéro.

## Observer le chevreuil

Depuis la vallée en cours de jeu, appuie sur **F6** pour entrer dans `WildlifeLaboratory`. **F6** ramène à la vallée. Dans Unity, tu peux aussi ouvrir le laboratoire via **Evoria → Wildlife → Open Laboratory**, puis lancer **Play**.

À l’arrivée, le chevreuil mange devant toi. Tes pas peuvent l’alerter même s’il ne te voit pas. **Espace** permet aussi de simuler un bruit à ta position. Approche-toi à découvert pour provoquer une fuite, puis arrête-toi pour voir quelle activité il choisit une fois au calme. En restant au point de départ, tu peux observer sa tournée vers l’eau et son couchage. [Conception et périmètre du prototype](WILDLIFE_DESIGN.md)

## Compiler la vallée sur PC et Mac

Choisis **Windows** avec l’architecture **Intel 64-bit** ou **macOS** avec **Apple Silicon** dans **File → Build Profiles**. Une fois la cible active, lance **EVORIA → First Valley → Build playable valley**, choisis la sortie et confirme l’enregistrement de la scène si Unity le demande. Le Player démarre dans `L_FirstValley`. Conserve l’exécutable Windows et son dossier `Evoria_Data` ensemble.

Pour compiler depuis PowerShell, ferme la session Unity du projet, puis exécute les commandes suivantes à la racine. Adapte `$unity` si Unity Hub utilise un autre emplacement d’installation. [Arguments de l’éditeur Unity](https://docs.unity.com/en-us/engine/6000.6/manual/unity-editor/command-line-arguments/editor)

```powershell
$unity = Join-Path $env:ProgramFiles 'Unity/Hub/Editor/6000.6.2f1/Editor/Unity.exe'
$project = (Get-Location).Path
New-Item -ItemType Directory -Force -Path 'Logs','Builds/Windows' | Out-Null
$build = Start-Process -FilePath $unity -ArgumentList @(
    '-batchmode', '-quit', '-projectPath', "`"$project`"",
    '-buildTarget', 'win64', '-executeMethod', 'Evoria.Environment.Editor.FirstValleyPlayerBuild.Build',
    '-logFile', 'Logs/windows-build.log'
) -WorkingDirectory $project -WindowStyle Hidden -PassThru -Wait
if ($build.ExitCode -ne 0) { throw "Unity a échoué. Consulte Logs/windows-build.log." }
& './Builds/Windows/Evoria.exe' -logFile 'Logs/windows-player.log'
```

Le Player s’ouvre dans une fenêtre de 1280 × 720 par défaut. **Alt+F4** ferme la fenêtre Windows après libération du curseur.

## Vérifier sur macOS

Sur un Mac Apple Silicon, utilise le menu de build pour produire `Builds/macOS/Evoria.app`. Vérifie la Console, le parcours et le rendu Metal dans le Player. [Protocole de validation](VALIDATION.md#intégration-du-pack-3d-dans-la-vallée)
