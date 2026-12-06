# EVORIA · Rapport technique de l’arolle HD

Maître éditable MODEL_ONLY, Blender 5.2.1 LTS. Un individu adulte vigoureux, vert de fin de printemps et d’été. Le port reprend les 5 858 guides du sujet principal de `TREE_SWISS_STONE_PINE_HERO_01`, avec deux ajustements de profondeur des racines secondaires. Graine `200762`. [Maître Blender](<../../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Pinus_Cembra_HD.blend>) · [Analyse des références](ANALYSE_REFERENCES.md)

## Architecture

| Composant | Construction et reprise |
|---|---|
| Ancrage | Échelle métrique, axe haut Z, pivot `Anchor_Ground · Z up` à `(0, 0, 0)`. Sept axes latéraux principaux partent du collet et se ramifient. Des attaches sont disponibles pour les racines et des départs de branche. |
| Bois porteur | Fût, collet, axes racinaires et charpentières de gros calibre forment une enveloppe soudée, remesh 6,7 mm. La zone de fût comprise entre 0,065 et 2,93 m bénéficie d’une subdivision locale. Les prolongements minces rejoignent le bois porteur par des extrémités effilées. Les vieux moignons ont une cassure axiale irrégulière. |
| Écorce | Les champs `cembra_primary_m` et `cembra_secondary_m` commandent la géométrie évaluée. Des champs distincts pilotent les sillons interrompus, les joints de plaques, les épaulements asymétriques et les cuvettes de cicatrice. Des lèvres attachées au fût portent de vraies contre-dépouilles. Les fibres sont transportées sur les axes des racines et des branches. |
| Matière du fût | Le groupe `EVORIA · Pinus cembra bark layers` associe des couches de périderme par âge, des zones oxydées, des fissures et une patine fine. Le réglage `Crevice moisture` agit sur la couleur et la rugosité des creux. Les fibres et les lamelles de l’ordre du millimètre utilisent bump et déplacement de matière. |
| Feuillage | Dix prototypes de pousses composées en vraie géométrie, chacun avec un axe, des latérales, des bourgeons et des fascicules de cinq aiguilles. La section de chaque aiguille comporte trois faces. Deux faces internes peuvent recevoir une bande claire procédurale via les coordonnées de face. Les cohortes établies sont plus sombres que les feuilles de l’année. |
| Distribution | Un support de points par prototype dans `02 · Living fascicles`. Geometry Nodes conserve rotations, échelles et instances éditables. Les points suivent la hiérarchie des guides. Les tiers vivants rapprochent les pousses aux extrémités, font se rejoindre des masses de couches différentes et gardent les différences de vigueur entre familles de rameaux. |
| Cônes | Groupes de cônes ovoïdes fermés, brun ou bleu-violet, à écailles géométriques imbriquées. Attaches courtes sur les branches porteuses, dans le haut de la couronne. |

La collection `EVORIA_Pinus_Cembra_HD` est le point d’entrée pour réutiliser l’arbre. La scène `Pinus cembra HD · Authoring` contient les guides, leurs attaches et les prototypes. La peau porteuse est un maillage éditable. Le script lit les guides métriques du candidat et reconstruit le volume et les placements. Les déplacements et les matériaux se retouchent dans Blender.

## Aperçu et reproduction

La vue d’ouverture de `EVORIA_PREVIEW` emploie le profil `PREVIEW_VEGETATION`. La scène de revue porte des lumières neutres et un plan de plantation à Z = 0. Les images 1, 11 et 16 montrent la couronne de deux côtés et depuis le sol. Les images 21, 31 et 41 rapprochent le collet et l’écorce. Les images 51, 61 et 71 ciblent les raccords, les aiguilles et les cônes. Les deux couches rasantes à l’image 31 utilisent la même pose et la même exposition.

La source représente un seul état vert statique. Le vent, les variations phénologiques et le budget d’un peuplement nécessitent leur propre validation si le modèle est utilisé en environnement. La géométrie du fût et le nombre d’instances sont mesurés dans le fichier livré. [Rapport de contrôle qualité](../../../validation/trees/EVORIA_Pinus_Cembra_HD.md)

Reconstruction dans un espace de travail depuis la racine d’EVORIA.

```powershell
rtk proxy D:/Applications/Blender/blender.exe --background --factory-startup --offline-mode --disable-autoexec ASSETS_3D_READY/Trees/TREE_SWISS_STONE_PINE_HERO_01.blend --python-exit-code 1 --python Tools/Blender/Trees/produce_cembra_hd.py -- --output .evoria-work/cembra-hd/Cembra_Work.blend
```

[Script de production](../../../../Tools/Blender/Trees/produce_cembra_hd.py) · [Capitalisation](CAPITALISATION.md)
