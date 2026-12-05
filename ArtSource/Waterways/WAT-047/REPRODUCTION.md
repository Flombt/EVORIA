# WAT-047 — Reproduire le banc

## Blender 5.2.1

Ouvrir [WAT-047.blend](../../../ASSETS_3D_READY/Water/WAT-047.blend). La vue d’ouverture cadre le plateau blanc de trois quarts. Les scènes Contexte naturel et Étiage sont dans le sélecteur. Les trois surfaces d’eau sont des maillages avec clés de forme et UV. Dans FLOW_GUIDES, contrôler la lèvre, le point d’impact et les limites de la zone de saut. Dans PORTS, vérifier le pivot et les repères IN et OUT. Afficher VALIDATION pour suivre les traceurs. Entre les marqueurs de la Timeline, l’eau passe de l’approche à la lame puis à l’écume et à l’exutoire.

Pour refaire la source et les preuves, lancer depuis ce dossier.

```powershell
rtk proxy D:/Applications/Blender/blender.exe -b --python build_wat047.py -- --output WAT-047-travail.blend
rtk proxy D:/Applications/Blender/blender.exe -b WAT-047-travail.blend --python review_wat047.py -- --output D:/WAT047Proof --audit --shots studio contexte cote profil dessus rasant etiage gris jour-a jour-b jour-c nuit jour-sans-soleil vue-b-sans-soleil
rtk proxy D:/Applications/Blender/blender.exe -b WAT-047-travail.blend --python review_wat047.py -- --output D:/WAT047Frames/blanc --sequence blanc --count 270 --width 1920 --height 1080 --eevee --samples 16
rtk proxy D:/Applications/Blender/blender.exe -b WAT-047-travail.blend --python review_wat047.py -- --output D:/WAT047Frames/nature --sequence nature --count 270 --width 1920 --height 1080 --eevee --samples 16
rtk proxy D:/Applications/Blender/blender.exe -b WAT-047-travail.blend --python review_wat047.py -- --output D:/WAT047Frames/ralenti --sequence ralenti --start 0.35 --slow 4 --count 120 --width 1440 --height 810 --eevee --samples 16
rtk proxy ffmpeg -framerate 30 -i D:/WAT047Frames/blanc/%04d.png -framerate 30 -i D:/WAT047Frames/nature/%04d.png -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0[v]" -map "[v]" -c:v libx264 -pix_fmt yuv420p D:/WAT047Proof/WAT-047-vitesse-reelle.mp4
rtk proxy ffmpeg -framerate 30 -i D:/WAT047Frames/ralenti/%04d.png -c:v libx264 -pix_fmt yuv420p D:/WAT047Proof/WAT-047-ralenti-4x.mp4
rtk proxy python analyse_wat047.py D:/WAT047Proof D:/WAT047Proof/Analyses
```

Le script d’analyse utilise NumPy, Pillow et Matplotlib. Le plan de comparaison optique utilise les images sans soleil, prises avec la même caméra que chaque vue jour. Pour refaire le témoin FBX de validation, utiliser `export_wat047_fixture.py` sur la scène naturelle. L’export sélectionne les deux collections de témoins et conserve l’échelle métrique.

## Player Windows isolé

La [scène WAT-047-Laboratory](../../../Assets/_Project/Environment/Waterways/Waterfalls/WAT-047/Validation/WAT-047-Laboratory.unity) contient le prefab, les témoins, le support et les lumières. Le prefab s’utilise avec un pivot à l’origine du datum IN. Le champ State Index choisit le régime (0 nominal, 1 étiage). Les scripts, matériau et cartes reconstruisent la lame et les effets dans le Player. Pour raccorder, prendre la cote d’eau, le fond, les directions et la classe du profil du régime choisi.

Pour reproduire le build mesuré, créer un projet Unity de travail à part, par exemple `D:/WAT047Lab/Project`, avec l’éditeur 6000.2.13f1, HDRP 17.2.0, Visual Effect Graph 17.2.0 tel que résolu par ce package et les modules Unity physique, IMGUI, conversion d’images et JSON. Copier le répertoire du module avec ses fichiers .meta en conservant son chemin sous Assets. Le script de validation configure un pipeline de labo et régénère les assets de la scène témoin dans ce projet. Lancer l’éditeur depuis ce projet de travail.

```powershell
$env:EVORIA_WAT047_WORK = 'D:/WAT047Lab'
$env:EVORIA_WAT047_SOURCE = 'D:/EVORIA/ArtSource/Waterways/WAT-047'
rtk proxy 'C:/Program Files/Unity/Hub/Editor/6000.2.13f1/Editor/Unity.exe' -batchmode -nographics -quit -projectPath D:/WAT047Lab/Project -executeMethod Evoria.Waterways.Editor.Wat047LaboratoryBuilder.BuildLocalPlayer -logFile D:/WAT047Lab/build.log
rtk proxy D:/WAT047Lab/Player/WAT047.exe -force-d3d12 -screen-fullscreen 0 -screen-width 1152 -screen-height 648 -wat047Evidence D:/WAT047Lab/PlayerEvidence -logFile D:/WAT047Lab/Player.log
rtk proxy python D:/EVORIA/ArtSource/Waterways/WAT-047/analyse_wat047.py D:/WAT047Proof D:/WAT047Proof/Analyses --player D:/WAT047Lab/PlayerEvidence
```

[Rapport](../../../docs/art/waterways/WAT-047/RAPPORT.md) · [Calage](../../../docs/art/waterways/WAT-047/CALAGE.md)
