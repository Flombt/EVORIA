# Validation du jalon Fondation

Les essais ci-dessous concernent le projet Unity, les systèmes techniques et leurs validations en environnement. La création ou la reprise ordinaire d’un modèle 3D suit les [vérifications essentielles dans Blender](art/ASSET_PRODUCTION_STANDARD.md#vérifications-essentielles). Les comptes rendus historiques restent associés à la version testée.

Vérifications du 28 novembre 2026 sur Windows 11. Unity `6000.6.2f1` avec HDRP `17.6.0` et Input System `1.19.0`. La machine dispose d’une NVIDIA GeForce RTX 5070 Ti Laptop (11 944 Mo de mémoire vidéo détectés par Unity), de 32 Go de RAM et du pilote NVIDIA `32.0.16.2124`. Git `2.56.0.windows.3` et Git LFS `3.8.1` sont installés. Visual Studio Build Tools 2022 `17.14.37710.0` et Windows SDK `10.0.26100.0` ont été détectés. Le Player Windows utilise Mono.

## Démarrage de la vallée dans l’éditeur sur macOS

Vérification manuelle du 29 novembre 2026 sur Apple M5, avec Unity `6000.6.2f1`, HDRP `17.6.0` et Metal, dans l’éditeur Intel sous Rosetta. La copie ouverte depuis le Bureau présentait une scène `Untitled` qui contenait uniquement la caméra et la lumière directionnelle. Le mode Play de `L_PrototypeValley` a affiché le sol, les obstacles et la rampe dans cette copie.

1. Ouvrir la racine du projet de travail dans Unity et attendre la fin de l’import. La compilation C# s’est achevée sans erreur `CS` dans le journal de cette vérification.
2. Choisir **EVORIA → First Valley → Create or open HDRP scene**. Unity a créé et ouvert `Assets/_Project/Scenes/L_FirstValley.unity`.
3. Lancer **Play**. La vue Game a affiché le bassin, le terrain et le ciel depuis la caméra du joueur. Un arbre masque une partie de la vue au point de départ.

Le journal signale un refus d’exécution du linker de Burst pendant l’import. La génération et le rendu dans la vue Game ont abouti. Le Player autonome et les performances restent à vérifier. [Procédure d’ouverture](SETUP.md#ouvrir-et-jouer-dans-unity)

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

1. Suis [SETUP.md](SETUP.md) pour construire le Player. Il doit ouvrir `L_FirstValley` au point de départ près du bassin.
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

Les contrôles de création et d’intégration des Skills Nature sont consignés dans leur [suivi central](art/nature/INTEGRATION.md#vérification-densemble).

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

## Compétence hydrologie et cours d’eau

La [mise à niveau V2](validation/WATERWAYS_PHYSICS_FIRST.md) audite WAT-047 et WAT-057 et transfère les preuves de production dans la vue 3D Blender. Les rendus et tests du rapport initial relèvent de la V1.

Le [rapport WAT](validation/WATERWAYS_SKILL.md) consigne les vérifications du catalogue, les exemples de ports et de profils, la découverte dans Codex et les tests isolés Blender 5.2.1 / Unity 6000.2.13f1 / HDRP 17.2.0. Les scénarios graphiques et de performance restent à qualifier sur les futures productions.

### WAT-058 · Torrent à forte pente

Le 2 décembre 2026, Blender 5.2.1 LTS a validé T04, T20, T36 et T61 sur le banc de 14 m aux deux débits, 0,42 et 0,82 m³/s. Le bloc Texte `EVORIA_WAT_INSPECTION` donne les coupes, les relevés des ports, les tests de réouverture et les conditions du contrôle à 30 i/s dans la vue 3D. Appariement aux voisins du catalogue `Blocked` en l’absence de source approuvée. Unity `NotTested`. [Source Blender](../ArtSource/Waterways/WAT-058/WAT-058-Torrent-a-forte-pente.blend)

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

## Compétence d’immersion à la première personne

Vérifications du 29 novembre 2026 sur Windows. Unity `6000.6.2f1`, Input System `1.19.0`, HDRP, Shader Graph et Visual Effect Graph `17.6.0` ont été relevés dans le projet et comparés aux documentations officielles. Le lock ne résout actuellement ni Cinemachine, ni Timeline, ni Recorder. [Guide HDRP de la caméra](../.agents/skills/evoria-advanced-first-person-immersion/references/hdrp-integration.md)

| Vérification | Résultat | Reproduction ou preuve |
|---|---|---|
| Format et ressources | Réussi | Valider le dossier avec `quick_validate.py` de `skill-creator`. Les 34 références demandées sont présentes et accessibles depuis `SKILL.md`. Les 30 compétences sont recensées dans l’index et les 262 liens locaux contrôlés se résolvent. |
| Découverte dans Codex | Réussi | `codex app-server` 0.166.0 et `skills/list` avec `forceReload` retrouvent les deux compétences caméra actives à la racine et depuis `Assets/_Project/`. |
| Quatre cas de sélection | Réussi | Marche–course avec pas et abri, ligne d’eau, perte de focus de Fondation et séquence photo. La revue précise la propriété de l’état d’immersion à l’œil final et l’ordre entre capture et restitution. |
| Comparateur de traces | 19 essais réussis | Python 3.14.7. Données de référence, quaternions de signes opposés, dépassements de tolérances, pas divergents et CSV invalide ou désaligné. |
| Exemples de code | Réussi | C# compilé hors Unity avec .NET SDK 10.0.401, 13 contrôles de conversion FOV, lissage exponentiel, ressort et bornes. HLSL compilé avec DXC du Windows SDK `10.0.26100.0` via un point d’entrée pixel de test `ps_6_0`. |
| Rig Unity de Fondation | 2 tests EditMode et 5 tests PlayMode réussis | Suites lancées en batch sans rendu avec les périphériques d’entrée virtuels des tests existants, selon la [commande Unity](#reproduire-les-tests-par-ligne-de-commande). XML et journaux locaux dans `Logs/camera-skill-validation/`. |

Pour reproduire le contrôle nominal des traces, utiliser la commande du [rapport d’essai](../.agents/skills/evoria-advanced-first-person-immersion/assets/templates/camera-validation-report.md#comparer-deux-traces) depuis la racine. Sur les exemples fournis, abaisser `--position-m` à `0.001` doit provoquer un échec au repère `walk`, dont les positions diffèrent de `0.002 m`.

Les [32 scénarios du Camera Laboratory](../.agents/skills/evoria-advanced-first-person-immersion/references/validation-benchmarks.md) décrivent les essais des futures scènes. Les contrôles visuels des effets avancés, leur confort en jeu et leurs coûts dans un Player restent à établir lors de leur intégration.

## Compétence des arbres et écosystèmes forestiers

Vérifications du 29 novembre 2026 sur Windows. Projet Unity `6000.6.2f1` avec HDRP, Shader Graph et Visual Effect Graph `17.6.0`. Blender `5.2.1 LTS` a été relevé sur le poste. Les chemins de rendu et d’import correspondent aux références des versions consultées. [Guide HDRP](../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/tree-hdrp-rendering.md) · [Pipeline Blender](../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/blender-tree-pipeline.md)

| Vérification | Résultat | Reproduction ou preuve |
|---|---|---|
| Format et références | Réussi | `quick_validate.py` de `skill-creator` accepte le dossier. Les 49 références demandées sont accessibles depuis `SKILL.md`, les 24 scénarios sont présents et 31 compétences figurent dans l’index. |
| Découverte dans Codex | Réussi | `codex app-server` 0.166.0, `skills/list` avec `forceReload`, a renvoyé la compétence arbres et le guide végétation actifs à la racine et depuis `Assets/_Project/`. |
| Sélection et sources | Réussi | Trois cas de revue indépendante ont couvert un chêne de berge, le chêne-liège avec vent et LOD, et le peuplement d’herbes et fougères. Les sources d’enracinement des deux chênes et du bouleau ont été précisées avec des études de station. |
| Atlas et script | 20 essais réussis | Python 3.14.7. Contrôles des noms, statuts, références internes, hauteurs et valeurs invalides. L’atlas contient 68 taxons, dont 6 fiches documentées et 62 entrées candidates dans huit groupes. |
| Éprouvettes Blender | Réussi | En mode arrière-plan, un nœud Curve to Mesh a produit un profil volumique sur un axe de 1 m. Une éprouvette de 1 m a conservé ses dimensions après export et réimport FBX dans Blender. |
| Exemple HLSL | Réussi | Compilation par DXC du Windows SDK `10.0.26100.0`, avec une entrée vertex de test `vs_6_0` appelant `BendTreeSegment`. |
| Socle Unity | 2 tests EditMode réussis | Copie temporaire des dossiers `Assets`, `Packages` et `ProjectSettings` issue de `3e5b440`. L’éditeur exact a importé la copie et lancé les tests en batch sans rendu. Journaux et XML dans `Logs/tree-skill-validation/`. |

Pour reproduire le contrôle de l’atlas, utilise la commande et le fichier décrits dans [la fiche de l’atlas](../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/dendrology-species-atlas.md#ajouter-ou-qualifier-une-fiche). Dans une copie des données, remplacer une citation du profil par un identifiant inconnu doit provoquer un échec. Pour la vérification Unity, extrais les trois dossiers du commit indiqué dans un dossier temporaire et lance la [suite EditMode](#reproduire-les-tests-par-ligne-de-commande) avec le chemin de cette copie.

Le [protocole de Tree Laboratory](../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/tree-laboratory.md) décrit les scènes et conditions d’essai. Les preuves du premier arbre dans la scène sont consignées dans le [rapport du chêne vétéran](validation/trees/TREE_OAK_HERO_01.md). La qualification sous Metal et les cas des autres essences restent ouverts.

## Compétence atmosphère, astronomie et météo

Vérifications du 29 novembre 2026 sur Windows. Unity `6000.6.2f1` (`770e33f6875c`), HDRP, Shader Graph et Visual Effect Graph `17.6.0`. Les options natives ont été vérifiées dans le cache des packages et la documentation de cette version. Le guide fixe le repère d’astronomie, la responsabilité des données météo et la persistance des états de surface. [Intégration HDRP](../.agents/skills/evoria-advanced-atmosphere-weather-engineering/references/hdrp-integration.md)

| Vérification | Résultat | Reproduction ou preuve |
|---|---|---|
| Structure et références | Réussi | `quick_validate.py` de `skill-creator` accepte les métadonnées. Les 69 références du cahier des charges sont accessibles depuis le guide, les 65 cas sont présents et l’index comprend les 32 compétences locales. Les 271 liens locaux contrôlés se résolvent. |
| Découverte Codex | Réussi | `skills/list` avec `forceReload` détecte la compétence atmosphère et le guide météo opérationnel depuis la racine du dépôt et `Assets/_Project/`. |
| Sélection et compatibilité des guides | Réussi | Une revue indépendante a traité un lever masqué avec ombres et Lune de jour, une averse du sous-bois au lac et un réglage de transition existante. Elle a conduit à préciser la visée du parcours sous l’eau et le rôle de l’hystérésis dans les changements globaux. |
| Chronologie de pluie | 12 cas vérifiés | Deux profils acceptés, dont l’averse fournie avec 0,95 mm au sol et une virga avec flux nul au sol. Dix cas invalides rejetés, dont ordre des clés, débit, date, valeur non finie et clé dupliquée. |
| Profil climatique de vallée | Réussi | Vérification des quatre ancres, des poids de régime normalisés, du raccord annuel et du gradient de −3 °C de 900 à 1500 m. |
| Projection céleste C# | Réussi | Compilé avec .NET SDK `10.0.401`. Les [six relevés JPL Horizons](../.agents/skills/evoria-advanced-atmosphere-weather-engineering/assets/examples/horizons-horizontal-samples.csv) du Soleil et de la Lune donnent un écart angulaire maximal d’environ 0,0000063° pour une tolérance de 0,001°. Les témoins de transit, points cardinaux, zénith, nadir, latitude polaire et entrées invalides ont passé. |
| Intégration d’un segment HLSL | Réussi | Compilation statique par DXC du Windows SDK `10.0.26100.0` dans un point d’entrée `cs_6_0` appelant l’intégration et la composition. |
| Socle Unity EditMode | 2 tests réussis | Copie temporaire de `Assets`, `Packages` et `ProjectSettings` au commit `3e5b440`. Import, compilation et tests `OpensTheStartupSceneWithIntactReferences` et `UsesHdrpAndReproducibleProjectSettings` en batch sans rendu. XML et journal locaux dans `Logs/atmosphere-skill-validation/`. |

Depuis la racine, exécute le témoin liquide avec la bibliothèque standard Python.

```powershell
$skill = '.agents/skills/evoria-advanced-atmosphere-weather-engineering'
python "$skill/scripts/validate_weather_scenario.py" "$skill/assets/templates/weather-scenario.json"
```

Sur une copie du profil, change `expectedGroundRainMm` à 1,5 ou inverse deux clés temporelles pour vérifier les rejets. Pour la projection, utilise la [requête de référence et la méthode](../.agents/skills/evoria-advanced-atmosphere-weather-engineering/references/scientific-validation.md), puis compare les directions de la fonction C# à partir de l’angle horaire calculé pour chaque ligne. Pour le socle, extrais les dossiers du commit indiqué dans un répertoire temporaire puis lance la [suite EditMode](#reproduire-les-tests-par-ligne-de-commande) sur cette copie.

Le futur [Atmosphere Laboratory](../.agents/skills/evoria-advanced-atmosphere-weather-engineering/references/weather-laboratory.md) décrit la scène, les poses, les cas combinés et leurs métriques. Les 65 scénarios graphiques, les captures et les coûts en Player restent à qualifier lors de l’intégration des fonctionnalités.

## Tree Laboratory et chêne vétéran

Vérifications du 29 novembre 2026 sur Windows. Blender `5.2.1 LTS`, Unity `6000.6.2f1` et HDRP `17.6.0`. [Rapport, captures et mesures](validation/trees/TREE_OAK_HERO_01.md) · [Reproduire l’export et le Player](art/trees/PIPELINE.md)

| Contrôle | Résultat |
|---|---|
| Source et export | `.blend` éditable rouvert, 17 images empaquetées. Réexport direct exécuté avec le même audit sur les 27 meshes. Zéro triangle dégénéré au seuil de l’audit. |
| Échelle et géométrie | Chêne à 22,615 m au-dessus du pivot. Étendue de 27,482 × 26,096 m. Comparée aux surfaces latérales, la paroi interne de la cavité est en retrait de 0,528 m au point sondé. |
| Import et jeu | Quatre LOD, matériaux HDRP/Lit et couleurs de sommets vérifiés. Collisions du tronc, d’une racine apparente et du sol vérifiées par rayons dans le Player. |
| Régression Fondation | 2 tests EditMode et 5 PlayMode réussis sur le projet final. Résultats locaux dans `.evoria-work/trees/delivery-tests/`. |
| Capture et coût | Player Windows x64, Ultra et DX12, cible fixe QHD. Onze vues stationnaires, un aller-retour à LOD automatique et 180 mesures par cas de 0 à 100 arbres. |
| État | `Visual Review`. Les raccords en macro, la régularité du bois creux et la densité du feuillage lointain demandent une revue artistique avant la série. |

## Vérification de la publication du laboratoire d’arbres

Le 29 novembre 2026 sous Windows, l’import et la compilation ont réussi dans une copie des dossiers `Assets`, `Packages` et `ProjectSettings` avec Unity `6000.6.2f1` et HDRP `17.6.0`. Les 3 tests EditMode et les 5 tests PlayMode ont réussi en batch sans rendu. Le test de placement vérifie le hêtre dans une scène de prévisualisation vide, y compris ses matériaux, ses quatre LOD et sa collision. [Commande de test](#reproduire-les-tests-par-ligne-de-commande)

Le menu d’import du hêtre a régénéré son prefab avec une enveloppe LOD de 32,872 m. Les journaux et les XML des deux suites sont dans le dossier `Logs` de la copie de validation. [Reproduire l’import](art/trees/BEECH_PIPELINE.md#placer-dans-unity) · [Audit du prefab](validation/trees/beech/import.txt)

## Bannière du README GitHub

Le 29 novembre 2026, le JPEG du kit média EVORIA a été vérifié sur macOS. Il mesure 2 064 × 512 pixels et correspond octet pour octet au fichier fourni. Le chemin relatif de la bannière se résout depuis le README.

Depuis la racine du dépôt, lancer `sips -g pixelWidth -g pixelHeight docs/media/EVORIA_GitHub_Banner_4x1.jpg` pour vérifier les dimensions, puis `git check-attr filter -- docs/media/EVORIA_GitHub_Banner_4x1.jpg` pour confirmer que le JPEG est disponible sans Git LFS. Sur GitHub, ouvrir la page du dépôt et vérifier le chargement de l’image au-dessus du titre EVORIA.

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

## Herbe interactive de The First Valley

Contrôles du 29 novembre 2026 sur Apple M5, Unity `6000.6.2f1` sous Rosetta et HDRP `17.6.0`. Burst a été désactivé pour les sessions batch. La génération de `L_FirstValley` depuis une copie sans scène dérivée a abouti. Relancer le menu sur la vallée déjà configurée a conservé le même contenu de scène sur disque.

Les deux tests EditMode et les sept tests PlayMode ont réussi. Les captures PlayMode sont rendues sous Metal en 1 280 × 720 avec le profil de la vallée. L’essai de marche vérifie la flexion près de la capsule, le déplacement de la trace, le redressement, l’interruption du contact en l’air et l’activation de la passe de vecteurs de mouvement. La couverture du départ comprend 14 tuiles et 215 936 sommets avant culling. Les mesures de performance en Player et la vérification DirectX 12 restent à effectuer.

1. Ouvrir la vallée avec **EVORIA → First Valley → Create or open HDRP scene**, puis lancer **Play**. Depuis le départ, incliner le regard vers le sol et avancer à travers les touffes.
2. S’arrêter, regarder derrière soi et attendre une seconde. La trace s’atténue progressivement et les brins se redressent. Refaire l’essai en quittant le sol, puis à l’atterrissage.
3. Refaire le parcours en lumière rasante. Contrôler les silhouettes, les ombres des touffes animées et la stabilité au mouvement. [Réglages et emplacement](GRAPHICS_PIPELINE.md#herbe-interactive-de-la-vallée)

Les captures et les rapports XML locaux se trouvent dans `Logs/grass-validation/`.

## Couverture d’herbe sur toute la vallée

Contrôles du 29 novembre 2026 sur Apple M5, dans Unity `6000.6.2f1` sous Rosetta avec HDRP `17.6.0` et Burst désactivé pour les sessions batch. La création depuis une copie sans scène dérivée et la mise à jour de la vallée locale ont produit le même fichier de placements. Une réouverture a conservé les empreintes de la scène et des placements.

La couverture ajoute 47 531 touffes réparties dans 255 tuiles. Le test contrôle les quatre quadrants, l’écart de hauteur entre les touffes et les exclusions du sentier et de l’eau par échantillonnage. Le coefficient d’échelle verticale couvre 0,26 à 1,72, avec 0,43 au 10e centile et 1,16 au 90e. Les deux tests EditMode et les huit tests PlayMode ont réussi. Les vues Metal à 1 280 × 720 montrent une clairière et un versant hors de la parcelle du départ.

Pour reproduire, ouvrir ou mettre à jour `L_FirstValley` avec **EVORIA → First Valley → Create or open HDRP scene**, puis lancer **Play**. Comparer la clairière depuis X = −52 m et Z = 28 m et le versant depuis X = −108 m et Z = −69 m, à hauteur d’yeux. Traverser une lisière et longer le ruisseau pour vérifier la variation des tailles, la flexion proche et la transition vers le sol lointain. Les mesures de performance en Player et le rendu DirectX 12 restent à vérifier. [Réglages](GRAPHICS_PIPELINE.md#herbe-interactive-de-la-vallée)

Les journaux, rapports et captures locaux se trouvent dans `Logs/meadow-validation/`.

## The First Valley comme scène de démarrage

Vérifications du 29 novembre 2026 sur Apple M5, avec Unity `6000.6.2f1` (`770e33f6875c`) sous Rosetta, HDRP `17.6.0` et Metal. L’option `--burst-disable-compilation` permet de lancer les contrôles sur ce poste après l’erreur du linker Burst.

| Vérification | Résultat |
|---|---|
| Compilation et EditMode | 3 tests réussis. Les contrôles couvrent les réglages HDRP, les références de la scène de démarrage et le laboratoire d’arbres. |
| PlayMode | 7 tests réussis. L’index 0 charge `L_FirstValley` avec le rig de locomotion, sa caméra principale et le contact au sol. Les contrôles de la caméra, des entrées et des collisions utilisent des colliders créés en mémoire. |
| Reconstruction | `L_FirstValley` a été reconstruite dans une copie sans scène de vallée ni scène prototype. Le générateur du laboratoire d’arbres a aussi recréé sa scène dans cette copie. |
| Assets | Les 713 GUID sous `Assets` sont uniques. Les fichiers ont leurs `.meta` et les binaires Git LFS nécessaires sont matérialisés. La scène versionnée reprend le fichier de la sauvegarde de la prairie. |

Pour rejouer les suites, lancer `-batchmode -runTests -testPlatform EditMode`, puis la même commande avec `PlayMode`. Fournir `-projectPath`, `-testResults` et `-logFile` à chaque commande. Les résultats locaux sont dans `Logs/first-valley-integration/`.

Pour vérifier la reconstruction, copier `Assets`, `Packages` et `ProjectSettings` dans un dossier séparé, déplacer `L_FirstValley.unity` et son `.meta` hors de son dossier `Assets`, puis lancer Unity avec `-batchmode -quit -executeMethod Evoria.Environment.Editor.FirstValleySetup.CreateScene`. Rejouer avec `-executeMethod Evoria.Trees.Editor.TreeLaboratoryBuilder.Create -tree-lab-refresh-scene` pour vérifier le laboratoire. Fournir le chemin de la copie via `-projectPath`.

## Fougère mâle adulte

Le 29 novembre 2026, la source Blender 5.2.1 LTS a été rouverte et auditée. Les contrôles FL-01 (couronne adulte) et FL-02 (fronde fertile) couvrent les ancrages, 13 frondes dont 4 fertiles, et 6 402 points de contrôle au revers. Les vues à échelle contrôlée et la provenance sont conservées dans le [dossier fougère mâle](art/vegetation/FLORA_MALE_FERN_BLOCKOUT_01.md).

## Prêle des bois

Le 30 novembre 2026, la source Blender 5.2.1 LTS a été rouverte et auditée. Le contrôle FL-04 couvre deux poses de l’axe fertile, quatre axes stériles et le profil intégral d’un verticille à 11 rameaux primaires. Le rhizome et les attaches ont été mesurés. Le réglage humide est resté stable sur trois images de contrôle. Les sept rendus, les cotes et la provenance figurent dans le [dossier prêle des bois](art/vegetation/FLORA_WOOD_HORSETAIL_BLOCKOUT_01.md).

## Ruisseaux, rivières et cascades du pack 3D

Le 1er décembre 2026, Blender 5.3 a généré les assets 69 à 76 dans `ArtSource/EVORIA_Assets_3D_LOD0_68/06_Eau_Rivieres_et_Cascades/` en 39 s, avec `blender -b --factory-startup --python 00_Outils_Unity_et_GitHub/EVORIA_construire_eau_rivieres_cascades.py`. Les contrôles hors moteur ont rouvert chaque `.blend` et réimporté chaque `.fbx` dans Blender :

- Couches présentes dans chaque FBX : `_solide_LOD0`, `_solide_LOD1`, `_solide_LOD2`, `_eau` et `_ecume`, avec les empties de raccord et d'émetteurs. Aucune caméra ni lumière.
- Raccords : la section d'extrémité garde les mêmes 79 sommets en LOD0, LOD1 et LOD2 (77 pour `74`). `raccord_amont` est à (0 ; 8 ; 0) pour `69`, à (2,34 ; 5,66 ; 0) pour le virage `70`, à (0 ; 14 ; 4) pour `73` et à (0 ; 38 ; 4) pour la section `76`.
- Les GLB déclarent `alphaMode: BLEND` pour les matériaux d'eau et d'écume.
- Cascade `73` : chute de 3,9 m, impact à 1,34 m du rebord après 0,89 s, vitesse verticale de 8,7 m/s. La référence `waterfall-simulation.md` donne 4 m, 1,35 m et 0,90 s.
- Triangles LOD0 du solide : de 11 420 (`70`) à 30 916 (`73`), et 73 676 pour la section `76`. Le détail figure dans `rapport_generation_eau.json`.

### Intégration HDRP des modules d'eau

Le 1er décembre 2026, Unity `6000.6.2f1` sous Windows, en Direct3D 12 sur une NVIDIA GeForce RTX 4060 Laptop GPU, a exécuté `-executeMethod Evoria.Environment.Editor.WaterModules.BuildFromCommandLine`, l'équivalent des menus `EVORIA/Water`. Le premier import complet du projet a pris 8 min, les reconstructions suivantes 17 s. Le journal ne contient aucune erreur.

- Sources copiées depuis `ArtSource` vers `Assets/_Project/Environment/Water/Models/` et `Assets/_Project/Audio/Water/`. Les FBX sont importés en mètres avec les axes cuits, sans caméra ni lumière, en Read/Write pour la hauteur d'eau.
- 13 matériaux `HDRP/Lit` dans `Environment/Water/Materials/`. L'eau est transparente et réfractive, avec un IOR de 1,333 et les couleurs et épaisseurs de The First Valley. L'écume a une priorité de tri de 2. Roches et sols reprennent les cartes de granite, schiste, terre, gravier, mousse et jonc de The First Valley.
- Textures périodiques générées dans `Environment/Water/Textures/` : normales et détail de courant, écume, goutte, et masque 3D de brume.
- 8 prefabs `Environment/Water/Prefabs/Water_69_StreamStraight` … `Water_76_SectionStreamWaterfallPool`. Chacun a un `LODGroup` à 3 niveaux et un seul `MeshCollider` sur `_solide_LOD0`, avec `FootstepSurface` en gravier. Le composant `WaterModuleFlow` fait défiler les normales dans le sens du courant et fournit la hauteur d'eau à `ImmersiveLocomotion`.
- Cascades : `Local Volumetric Fog` sur `emetteur_brume_pied`, embruns en `ParticleSystem`, `AudioSource` 3D en boucle sur `source_son_cascade`. Les tronçons et le bassin jouent `ShallowStream.wav`.
- Scène `Assets/_Project/Scenes/WaterLaboratory.unity` : les 8 modules dans un sol troué à leur emprise, le soleil et le volume `FirstValleyHDRP`, et le rig d'exploration avec la locomotion de The First Valley branchée sur l'eau des modules.
- Captures réelles du moteur, en 1600 × 900 après 24 rendus : [cascade de 4 m](images/water-waterfall-4m.png), [section ruisseau–cascade–bassin](images/water-section-stream-waterfall-pool.png), [plan de la section](images/water-section-plan.png), [vue d'ensemble](images/water-laboratory-overview.png).

Tests : `-runTests -testPlatform EditMode` donne 19 réussites sur 19. Ce total comprend les 16 cas de `WaterModulePrefabTests` (couches, LOD, collision unique, matériaux HDRP transparents, longueur et dénivelé des raccords, eau 0,40 m sous la berge, cuvette distincte du bief amont, brume, embruns et son), plus les tests Foundation et hêtre existants. `-testPlatform PlayMode -testFilter Evoria.Tests.WaterModulePlayModeTests` donne 2 réussites sur 2 : défilement de toutes les surfaces de la cascade, embruns émis, laboratoire chargé en Play avec 8 modules et le rig, sans erreur. Les autres suites PlayMode n'ont pas été relancées, car aucun fichier existant n'a été modifié.

Restent à faire : les vues rasantes en mouvement, la mesure GPU par couche (surfaces, brume, particules) en Player Windows DirectX 12 et macOS Metal décrite dans [stream-and-waterfall.md](../.agents/skills/evoria-water-simulation/references/stream-and-waterfall.md), et la comparaison avec une surface HDRP Water `River`.

## Prototype de faune

Vérification du 29 novembre 2026 sur macOS Apple Silicon avec l’éditeur `6000.6.2f1`, HDRP `17.6.0` et Input System `1.19.0`. Le laboratoire de faune est inscrit dans les scènes du Player après la vallée.

| Contrôle | Résultat |
|---|---|
| Import et EditMode | Compilation réussie et 3 tests réussis, dont l’ouverture de la scène de démarrage et le contrôle des références. |
| PlayMode | 8 tests réussis. Les 3 scénarios de faune vérifient l’écoute suivie d’un retour au repas, la fuite jusqu’au couvert et les besoins de soif et de fatigue satisfaits en autonomie. |
| Rendu HDRP | Capture de la scène en PlayMode sur Apple M5 avec Metal, 1 280 × 720, après 18 images de rendu dans la caméra de revue. Image locale `Logs/wildlife-validation/WildlifeLaboratory.png`. Le modèle géométrique sert aux essais d’articulation. |
| Player macOS | Build Apple Silicon terminé avec le code 0. L’application contient les deux scènes et démarre sur Metal à 1 280 × 720. Journaux locaux `BuildMac.log` et `PlayerMac.log`. |

Pour reproduire les tests depuis la racine du dépôt, fermer Unity puis lancer les deux suites séparément avec l’éditeur exact. Le poste de validation a utilisé `--burst-disable-compilation` pour contourner un défaut de permission du linker natif Burst de cette installation. Les rapports XML et journaux restent dans `Logs/wildlife-validation/`.

```bash
unity_evoria=/Applications/Unity/Unity-6000.6.2f1/Unity.app/Contents/MacOS/Unity
mkdir -p Logs/wildlife-validation
for suite in EditMode PlayMode; do
  "$unity_evoria" -batchmode -nographics --burst-disable-compilation \
    -projectPath "$PWD" -runTests -testPlatform "$suite" \
    -testResults "$PWD/Logs/wildlife-validation/$suite.xml" \
    -logFile "$PWD/Logs/wildlife-validation/$suite.log" || break
done
```

Pour rejouer les réactions à la caméra du joueur, entrer dans le laboratoire avec **F6**, utiliser **Espace** depuis le point de départ, puis approcher à découvert. Pour la routine autonome, relancer la scène et observer depuis le point de départ. [Commandes](SETUP.md#observer-le-chevreuil) · [Conception](WILDLIFE_DESIGN.md)

### Perception, mémoire et choix de trajet

Le 29 novembre 2026 sur macOS Apple Silicon, Unity `6000.6.2f1` et HDRP `17.6.0`, les suites complètes ont réussi avec 3 tests EditMode et 12 tests PlayMode, dont 7 pour le chevreuil. Les nouveaux scénarios vérifient que l’animal entend des pas hors de son champ de vision, choisit une activité ailleurs après avoir fui, rejoint la berge par un détour et ne satisfait pas sa faim lorsque le site de nourriture est indisponible. Ces résultats concernent `WildlifeLaboratory` sur `main`. La branche `codex/valley-asset-pack` génère `L_FirstValley`, avec 17 animaux du pack de modèles et trois animaux de l’assemblage de la vallée.

Les rapports XML du rejeu des deux suites effectué avant le commit sont dans `Logs/wildlife-ai-validation/recheck/`.

Rejouer la commande ci-dessus avec `Logs/wildlife-ai-validation/` comme dossier de sortie. Le filtre PlayMode `Evoria.Tests.WildlifePlayModeTests` exécute uniquement les scénarios de faune.

Le Player Apple Silicon `Builds/macOS/EvoriaWildlifeAI.app` a été compilé avec Unity `6000.6.2f1`. Le build contient la vallée, le laboratoire et l’assembly de faune actualisée. Sa commande utilise `-buildTarget osxuniversal -buildOSXUniversalPlayer` et le journal local `Logs/wildlife-ai-validation/BuildMac.log` confirme la réussite.

## Source Blender du grizzly

Le 30 novembre 2026 sur macOS Apple Silicon, Blender `5.3.0` a ouvert la scène `Grizzly` et son armature de 105 os. Le fichier contient les deux cartes de couleur, sans bibliothèque externe liée. Les cinq cartes PNG de 2 048 × 2 048 accompagnent le modèle. Le fichier s’ouvre avec des avertissements de dépendances Blender pour `Grizzly_Wind` et `Grizzly_Turbulence`. La syntaxe du script Python a été vérifiée sans l’exécuter. Cette vérification porte sur les sources Blender déposées dans `ArtSource`.

Depuis la racine du dépôt, ouvrir le fichier et contrôler les armatures avec Blender `5.3.0`.

```bash
blender --background --factory-startup --disable-autoexec \
  ArtSource/Wildlife/Grizzly/grizzly.blend --python-exit-code 1 \
  --python-expr 'import bpy; print([(a.name, len(a.bones)) for a in bpy.data.armatures])'
```

## Compétence d’éclairage avancé

Vérifications du 1er décembre 2026. La compétence, ses 36 profils, ses 64 procédures et ses outils ont été contrôlés hors moteur. Codex découvre le skill depuis le dépôt principal. Les essais Unity de la matrice sont à exécuter. Le relevé du checkout principal indique Unity `6000.2.13f1`, HDRP demandé `17.6.0` et HDRP `17.2.0` au lock et au cache. [Rapport, sources et limites](validation/ADVANCED_LIGHTING_SKILL.md)

## Compétence géologie et sols forestiers

Le [rapport de création et de validation documentaire](validation/GEOLOGY_GROUND_SKILL.md) détaille les 152 paires GEO, les 44 scénarios, les tests de catalogue et la découverte du skill par Codex.

GEO-077 a été vérifié dans Blender et en Player Windows Direct3D 12 avec Unity 6000.2.13f1 et HDRP 17.2.0. Le rapport relie les cotes, le prefab, les quatre essais isolés et les mesures QHD. [Rapport GEO-077](art/geology/GEO-077/RAPPORT.md)

GEO-081 a été vérifié dans Blender et dans un Player HDRP 17.2 sur le banc d’essai, avec un tour du filon, des coupes et trois LOD. Le benchmark QHD couvre les lots de 0, 10 et 100 galets veinés. [Rapport GEO-081](art/geology/GEO-081/RAPPORT.md)

## Séparation des assets naturels et de l’éclairage

Le [rapport d’audit graphique](validation/ASSET_LIGHTING_SEPARATION_AUDIT.md) présente l’adoption du standard commun, les contrôles d’export, les corrections d’import à préparer et le rejeu HDRP du hêtre.


## Compétence arbres V2

Vérifications du 1er décembre 2026. Le skill historique a reçu des parcours de réemploi et un catalogue de 21 fiches, trois candidats alpins compris. Les 17 README historiques concordent avec leur archive. Les outils de sélection et les manifests ont été éprouvés hors moteur, et le chêne a été audité en lecture seule. La divergence de résolution HDRP et les essais de Player à rejouer sont consignés dans le [rapport V2](validation/ADVANCED_TREE_SKILL_V2.md).

## WAT-047 — Cascade basse sur seuil

Le banc isolé qualifie deux régimes sous Blender 5.2.1 et Unity 6000.2.13f1 HDRP 17.2.0. Le rapport donne les cotes, chronologies, prises et statuts par scénario. [Rapport et preuves WAT-047](art/waterways/WAT-047/RAPPORT.md)

## Publication des skills et sources naturelles

Le 2 décembre 2026 sur Windows, Unity `6000.6.2f1` et HDRP `17.6.0` ont importé le projet et compilé les scripts en mode batch (code de sortie 0). Pour reproduire cette vérification depuis la racine du projet, récupérer les objets Git LFS d’`Assets/`, puis lancer `Unity.exe -batchmode -nographics -quit -projectPath . -logFile Logs/publication-unity.log`.

Les 97 fichiers JSON et les 19 scripts Python ajoutés ou modifiés passent l’analyse syntaxique. Les 19 fichiers Blender ajoutés ou modifiés ont des pointeurs Git LFS valides et des objets conformes à leurs empreintes SHA-256. Les paires asset–`.meta` et les GUID des nouveaux éléments Unity ont été vérifiés.
