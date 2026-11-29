# Photogrammétrie des surfaces et fragments organiques

## Choisir un sujet et une capture

Les écorces, souches, racines exposées, troncs morts, champignons ou fragments stables sont de bons sujets si leur accès et les droits le permettent. Un arbre vivant entier avec feuilles mobiles, ombres et occlusions change rapidement entre vues. Réserve la reconstruction à des surfaces stables ou combine scan et modélisation. Consigne lieu, conditions de capture, licence, source, taille connue et points de référence. Privilégie une lumière diffuse et un recouvrement suffisant, avec une référence d’échelle et de couleur. Pour une cavité, capture les vues utiles en profondeur.

| Étape | Contrôle à effectuer |
|---|---|
| Reconstruction | Résoudre transformations et échelle, masquer arrière-plan et zones qui ont bougé, examiner la densité de données |
| Nettoyage | Retirer objets parasites, triangles isolés et doubles couches, conserver bords et creux de silhouette |
| Traitement d’images | Extraire un albédo de matière. Comparer ombres directionnelles, reflets et dérive de couleur à une vue de référence. |
| Retopologie et UV | Garder en volume fractures, cavités et contours utiles. Préparer coutures, mips et texels/m. |
| Baking et matériaux | Projeter normales et relief avec cage, contrôler halos, AO de contact et paramètres PBR distincts |

## Relier le scan à la production

Pour une dalle d’écorce, calcule sa taille en mètres, corrige illumination et coutures, puis compare l’échelle des motifs sur plusieurs troncs. Pour une souche ou racine unique, conserve un maillage de silhouette et bake les petites fibres. Les ombres profondes définitivement incrustées changent mal d’éclairage. Garde un élément de contrôle et inspecte ces régions après re-éclairage sous HDRP.

Renseigne source, auteur, droits et restrictions avant tout téléchargement ou import d’asset. Vérifie stockage, attributs Git LFS, réutilisation de texture et budget VRAM. Compare rendu et observations d’origine sous luminosité fixée. [Registre des assets](../../../../docs/ASSET_REGISTER.md) · [Assets Evoria](../../evoria-photorealistic-assets/SKILL.md) · [Densité des matériaux](bark-materials.md)
