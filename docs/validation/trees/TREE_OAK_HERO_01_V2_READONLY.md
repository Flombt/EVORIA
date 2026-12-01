# Audit V2 en lecture seule du chêne pédonculé

Audit du 1er décembre 2026 pour `TREE_OAK_HERO_01`. Le catalogue Unity indique `Visual Review`. Les preuves historiques sont consultables dans le [rapport Blender et Unity](TREE_OAK_HERO_01.md). Cette mission vérifie une partie de l’état actuel sans retouche du modèle.

## Inspection de la source

Blender 5.2.1 LTS a ouvert [la source éditable](../../../ArtSource/Trees/TREE_OAK_HERO_01.blend) en arrière-plan avec `--factory-startup --disable-autoexec --background` avant le fichier. Le script de lecture a interrogé les données et le système de fichiers, puis a quitté sans sauvegarder. Les deux scènes utilisent des mètres à échelle 1. Le fichier contient 21 courbes, les collections `Scaffolds`, `High definition wood`, `Leaf and shoot studies`, `Colliders and anchors` et les quatre LOD. Le high poly conserve des modifiers de subdivision et déplacement. Aucun node group ni aucune bibliothèque Blender liée n’a été relevé. Les 17 images de type FILE sont empaquetées. Les chemins externes correspondant à ces noms ne se résolvent pas dans le dossier du .blend, ce qui ne bloque pas la lecture des données empaquetées.

| Collection | Maillages | Sommets de source | Polygones de source |
|---|---:|---:|---:|
| LOD0 | 11 | 1 182 514 | 985 720 |
| LOD1 | 3 | 169 978 | 161 876 |
| LOD2 | 3 | 69 494 | 62 599 |
| LOD3 | 3 | 28 440 | 23 477 |

Le relevé compte les données Blender avant évaluation de l’export. Le [prefab sérialisé](../../../Assets/_Project/Environment/Trees/TREE_OAK_HERO_01.prefab) contient deux blocs LODGroup, un MeshCollider et aucune déclaration Camera ou Light. Le [FBX](../../../Assets/_Project/Environment/Trees/TREE_OAK_HERO_01.fbx) et le prefab ont leurs GUID associés. Le test d’instanciation dans Unity et le profilage restent à rejouer sur une configuration résolue.

## Sélection ouverte et réemploi

Les deux vues Blender du port et du collet, une capture Unity du collet et trois concepts Factory du chêne ont été ouverts. Le concept de cavité provient de la campagne nocturne. La vue de rameau de pin a été ouverte pour vérifier le chemin d’une référence photographique distincte. Les auteurs, types, chemins et empreintes des sept images figurent dans [l’index de sélection](../../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/evidence/curated-references.json). Les rendus du chêne sont des preuves historiques associées à sa fiche. Leur révision binaire exacte n’est pas donnée par les fichiers d’image.

| Composant | Décision pour ce contrôle | Preuve et retest |
|---|---|---|
| Port libre, charpentières et vides | KEEP | La vue trois quarts montre une couronne dissymétrique, une charpentière basse et plusieurs fenêtres. Garder les courbes et vérifier face/profil et couronne nue en cas de retouche. [Vue Blender historique](blender/neutral/04-three-quarter.png) |
| Collet et axes racinaires | KEEP pour le volume de référence | Plusieurs gros axes se prolongent dans le fût et plongent au sol sur les prises. Les racines plus exposées du concept indiquent une possibilité de station. Vérifier la jonction sur une pente séparée. [Blender](blender/neutral/07-roots.png) · [Unity](unity/02-roots.png) |
| Grain autour d’une fourche du collet | ADAPT ciblé à confirmer | Les deux captures montrent une zone étroite de grain fortement dévié près d’une jonction. Avant retouche, isoler la zone en clay, afficher UV, normales et bake sous la même lumière. Le concept sert à comparer la direction générale, avec son relief exagéré. |
| Creux basal | KEEP pour l’implantation, profondeur actuelle à vérifier | Le bord et l’intérieur se lisent sur la prise Blender. La vue Unity rasante assombrit l’intérieur. Confirmer par coupe sur la version courante. L’ancienne mesure de profondeur reste attribuée au rapport historique. |
| Organes proches, vent, performance et omissions de studio en Player | BLOCKED pour une conclusion actuelle | L’inventaire et les prises ouvertes ne suffisent pas à certifier leur fonctionnement actuel. Ouvrir les vues du feuillage et les LOD, puis tester le chemin réel en Player. |

Recommandation pour une future mission REPAIR du collet : conserver les courbes, volumes et contacts qui passent les contrôles. Retoucher seulement la transition de matière si le défaut est reproduit sur le même asset. Vérifier la cavité à exposition constante avec une coupe. Les cibles historiques du chêne et les sources taxonomiques restent dans sa [fiche](../../art/trees/TREE_OAK_HERO_01.md).

## Intégrité

Empreintes SHA-256 mesurées avant et après l’ouverture de Blender. Les cinq comparaisons concordent.

| Fichier | SHA-256 |
|---|---|
| TREE_OAK_HERO_01.blend | `839d0520becbb5a104db30e39cbbfdc5f03fe9201694ef60d66c04d4d386b242` |
| TREE_OAK_HERO_01.fbx | `aa0eeb39f1c67bac5d06cd9a546d40ec7884d7bf3f3ce45e55d3f3f9a4e6aeb1` |
| TREE_OAK_HERO_01.fbx.meta | `5b80c5f07c4fd22eb6b3b4b8f51a991e580c41c06b5312e412b07c5e018ce144` |
| TREE_OAK_HERO_01.prefab | `5c1bb69e4fe4215a7c60ca18dc7946a80182b9193954870b24f484bce28afe22` |
| TREE_OAK_HERO_01.prefab.meta | `241182f59a97d3b5d59bc6596f5baf7cec9bcb838b1de2d890851c4ef3353082` |

GUID FBX `7077bf8eca8965047950238862a48bdf`, GUID prefab `7d7a120326edaff4585c2ead7890da57`.
