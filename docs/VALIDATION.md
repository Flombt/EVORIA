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


## Ciel HDRI et conversion de la vallée sous Unity

Le panorama a été décodé en RGBE, pixel par pixel. Ses dimensions, sa dynamique et sa continuité sur la jonction à 360° ont été vérifiées. L’aperçu est généré depuis le même panorama avec une courbe adaptée à l’écran.

Unity `6000.6.2f1` n’était pas installé sur le poste macOS utilisé. La création de `L_FirstValley.unity`, l’apparence du HDRI, les transitions de LOD, les collisions et les performances restent à vérifier dans l’éditeur verrouillé. En plus du menu Unity, la génération est accessible depuis l’éditeur en ligne de commande avec `-executeMethod Evoria.Environment.Editor.FirstValleySetup.CreateScene`. [Instructions de la vallée](ASSET_REGISTER.md#ciel-hdri-et-intégration-unity)

## Reflets, ombres et flare solaire de The First Valley

Les API de la sonde planaire, des paramètres de caméra, des ombres de contact, du matériau HDRP Lit et du flare solaire ont été recoupées avec les sources Unity 6.6. La syntaxe des scripts C# et le périmètre du changement ont été vérifiés.

La compilation dans Unity, l’alignement du flare avec le disque HDRI, la présence du reflet hors champ et le coût des ombres restent à vérifier. Exécuter les contrôles du [réglage Ultra](GRAPHICS_PIPELINE.md#premier-réglage-ultra-de-la-vallée) dans les Players Windows DirectX 12 et macOS Metal. Relever le temps GPU avec et sans sonde planaire au bassin.

## Cycle jour-nuit et météo de The First Valley

La syntaxe C#, les API HDRP 17.6 utilisées, la dépendance Particle System, les continuités du cycle et l’identité de la boucle de pluie ont été contrôlées hors moteur.

Unity `6000.6.2f1` était absent du Mac utilisé. En Player, vérifier le passage par l’aube, midi, le coucher et minuit, puis la transition sec–averse–séchage. Contrôler le ciel, le flare, le son, les reflets et le retour à la référence fixe lorsque le composant est désactivé. Refaire le parcours sur Windows DirectX 12 et macOS Metal, avec un relevé du coût GPU pendant l’averse. [Scénarios de vérification](GRAPHICS_PIPELINE.md#cycle-jour-nuit-et-météo)

## Eau procédurale et interactive de The First Valley

Les contrôles hors moteur couvrent la syntaxe C#, le fragment HLSL isolé, l’encodage des normales lu par HDRP Lit, les hauteurs d’eau interpolées sur les triangles du relief source et les points situés hors du bassin et du ruisseau. Les vérifications numériques ont contrôlé la variation des normales à 5, 10 et 16 m de décalage, l’expansion et l’amortissement du sillage, sa dérive et l’extinction des impacts de pluie avant la limite de leur cellule. L’éditeur Unity `6000.6.2f1` était absent du Mac utilisé.

1. Générer ou actualiser `L_FirstValley` suivant le [pipeline graphique](GRAPHICS_PIPELINE.md#eau-de-la-vallée). Contrôler la compilation du shader et l’apparition des normales animées en Play. Depuis la rive, comparer le reflet rasant du bassin et la lecture des galets dans le ruisseau. Refaire l’observation à deux endroits et au raccord entre les surfaces.
2. Marcher de la berge vers le ruisseau. Suivre le premier anneau, reculer sur la rive, puis entrer dans le bassin et s’immobiliser. Vérifier que les anneaux s’étendent et s’éteignent, que le courant déplace ceux du ruisseau vers l’aval et que les pas sur la berge restent secs.
3. Descendre vers le centre du bassin et observer le passage progressif de la caméra sous la ligne d’eau, puis ressortir. Déclencher l’averse à la phase météo 0,55 et comparer les petites rides par temps sec et sous la pluie.
4. Rejouer en Player Windows DirectX 12 et macOS Metal, avec TAA et le profil Ultra. Relever les temps GPU au bassin et au ruisseau, par temps sec et pendant l’averse. Contrôler la lecture des reflets et la stabilité des rides en mouvement.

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

## Bibliothèque naturelle de The First Valley

Vérifications réalisées sur macOS avec Blender 4.5.16 LTS. Les 25 FBX se réimportent avec leurs UV et leurs emplacements de matériaux. Le relief mesure 256 × 256 m et l’assemblage contient 2 797 objets de maillage. Les textures PNG, les boucles WAV et les GUID Unity ont été vérifiés. Le rendu de présentation est réalisé dans Cycles.

Pour reproduire, générer les fichiers suivant le [registre des assets](ASSET_REGISTER.md#reproduction), puis importer les 25 FBX dans Blender. Vérifier les dimensions du relief avec le panneau **Object > Transform** et compter les maillages de l’assemblage.

L’éditeur Unity `6000.6.2f1` était absent de ce Mac. L’import de la bibliothèque dans HDRP, l’intégration à une scène de jeu et les mesures sur Windows et macOS restent à effectuer. Voir la [fiche du chantier](journal-de-bord/2026-11-28-nature-first-valley-codex.md) pour le détail.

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

## Intégration du pack 3D dans la vallée

Sur macOS, les 63 FBX binaires ont été comparés aux originaux et leur géométrie et leurs 201 matériaux embarqués ont été vérifiés. Les 96 fichiers WAV du pack ont été récupérés et reconnus au format RIFF. Les GUID, la syntaxe C# et les emplacements LFS ont été contrôlés. Une vérification numérique des 63 placements a utilisé le relief triangulé et les obstacles principaux du plan source, dans les deux orientations possibles de l’axe longitudinal.

Unity `6000.6.2f1` était absent du poste Mac utilisé. Dans l’éditeur verrouillé, il reste à vérifier les matériaux HDRP, les collisions, les performances et les deux Players.

1. Récupérer les binaires, puis ouvrir ou compléter la vallée avec **EVORIA → First Valley → Create or open HDRP scene**. Vérifier les 63 instances sous **First Valley supplied assets** et les matériaux à l’ouverture. Relancer le menu et vérifier que les objets déjà placés gardent leur position.
2. En Play, passer près des arbres, des ruines et des rochers, puis traverser le ruisseau. Observer les collisions, le premier sillage et son éclaboussure sonore. Refaire le trajet sous la pluie et en fin de journée.
3. Construire depuis **EVORIA → First Valley → Build playable valley**, puis lancer le Player produit sur Windows DirectX 12 et sur macOS Metal. Vérifier que les deux démarrent dans la vallée et relever la fréquence d’images avec les modèles, le cycle et les reflets actifs.

## Caméra et sons de locomotion

Les 96 effets déjà versionnés ont été comparés au dossier fourni et les 44 WAV de respiration ont été contrôlés. Les 34 références utilisées par la locomotion sont lisibles. Les vérifications hors Unity ont contrôlé la syntaxe C#, la cadence calculée à partir de la distance entre 30 et 144 Hz, et les seuils de marche, nage et immersion sur le relief source. Le test PlayMode `ImmersiveCameraSettlesWhileSprintInputContinuesAgainstAWall` complète la suite de la Fondation.

Contrôles dans Unity `6000.6.2f1` sur macOS, Apple M5. La génération sous Metal a créé `L_FirstValley` avec les 63 modèles. Les huit essais PlayMode sous Metal ont réussi, dont les six tests de la Fondation, la nage avec plongée et remontée, et le départ d’un clip de pas à la même image que l’impact caméra. Les deux tests EditMode ont réussi. Burst a été désactivé pour ces sessions batch après une erreur de liaison du compilateur sur le poste. L’écoute de confort et les Players Windows et macOS restent à vérifier.

1. Générer ou compléter `L_FirstValley`. Alterner marche, sprint, arrêt et saut. Vérifier l’accord des impacts caméra et audio, puis pousser contre un obstacle en maintenant **Maj**. Observer les contacts qui cessent lorsque la capsule se bloque.
2. Marcher sur l’herbe et sur un élément solide marqué bois ou pierre. Traverser le ruisseau à pied. Vérifier que les sons changent en fonction du sol et que les rides démarrent au contact.
3. Entrer dans la partie profonde du bassin, nager, plonger avec **Ctrl** et remonter avec **Espace**. Vérifier le rythme des mouvements, la coupure du souffle, le fondu des ambiances et la reprise d’air à la surface. Rejouer au bord de la surface pour contrôler les déclenchements répétés.
4. Refaire le parcours avec **Camera Motion** à zéro, puis à sa valeur initiale. Relever les crêtes et le nombre de voix dans Audio Profiler. [Guide de démarrage](SETUP.md#ouvrir-et-jouer-dans-unity)
