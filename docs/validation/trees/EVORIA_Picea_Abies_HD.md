# Contrôle qualité · EVORIA_Picea_Abies_HD

[Maître Blender](<../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Picea_Abies_HD.blend>) · [Fiche technique](../../art/trees/picea-hd/RAPPORT_TECHNIQUE.md)

Contrôle dans Blender 5.2.1 LTS sur la scène `EVORIA_PREVIEW` et dans le graphe évalué. Le verdict technique porte sur le fichier maître. L’appréciation artistique du propriétaire reste ouverte.

## Couronne et feuillage

| Orientation horizontale | Occupation verte dans les rangées de silhouette |
|---|---:|
| 1 · Front | 85,6 % |
| 11 · Côté | 86,5 % |
| 21 · Opposée | 87,9 % |
| 31 · Autre côté | 86,5 % |

La mesure compte les pixels verts dans la largeur occupée par le couvert à chaque ligne, sur le fond neutre du viewport et à exposition fixe. Les quatre vues ont été examinées, ainsi que la vue par dessous à hauteur d’œil et la plongée. Les masses se recouvrent en profondeur, avec des rameaux retombants sur les étages bas et une flèche plus ouverte. Le premier essai laissait transparaître le fût et plafonnait entre 23,1 et 29,0 % selon cette mesure. Le maître densifie les insertions le long des axes et les aiguilles sur les rameaux, en conservant leurs dimensions. Le cembro et le pin à crochets présentaient environ 90 à 92 % dans la même famille de mesures. Les petites ouvertures aux étages et près de la flèche donnent à ce sujet élancé une silhouette distincte.

| Contrôle | Constat |
|---|---|
| Aiguilles | 55 101 360 aiguilles 3D évaluées, dont 29 991 056 vert profond, 17 567 385 intermédiaires et 7 542 919 printanières au réglage auteur. |
| Rameaux | 31 345 modules distribués sur les supports. Douze prototypes, 327 007 axes de rameaux établis et 229 169 axes de l’année. Les douze propositions hors contact ont été écartées. |
| Anatomie | 21 558 aiguilles contrôlées dans les prototypes entre 8,97 et 26,57 mm avant variation d’échelle des modules. Les centres des bases pénètrent chacun leur stérigmate d’au moins 0,098 mm, et les centres des bases des stérigmates pénètrent leur axe porteur d’au moins 0,060 mm à la valeur de longueur d’auteur. Tous les modules retenus sont ancrés sur le bois évalué. |
| Lumière et couleur | En lumière diffuse, les verts tendres se lisent sur les pointes des rameaux, surtout à l’approche. La vue inférieure en contre-jour conserve des profondeurs et des pointes fines. L’alternance printemps, été et retour au printemps à pose fixe donne une transition discrète à l’échelle de l’arbre. |
| Cônes | 41 cônes pendants et 3 333 écailles. Les cônes s’attachent sous des rameaux du milieu et du haut du houppier. La vue de détail montre le pédoncule et le chevauchement des écailles. |

## Tronc, raccords et appuis

| Contrôle | Constat |
|---|---|
| Dimensions | 30,375 m au-dessus du pivot. Emprise 11,123 × 10,322 m. Diamètre moyen évalué de 0,834 m à 1,30 m sur 12 diamètres. Profondeur maximale sous le pivot 0,877 m. |
| Fût | Une composante fermée de 5 759 020 sommets et 5 757 298 faces, zéro arête non-manifold. 118 emplantures principales, 715 secondaires et 19 axes de racines intégrés à l’union. Les continuations sont séparées par ordre. |
| Collet | Les huit racines latérales sont raccordées au fût. Six des huit points de surface sondés affleurent. Deux points ont déjà plongé sous Z = 0. Le placement ajuste ensuite ces parties au relief de la station. |
| Écorce | 491 lèvres géométriques. Le relief de la surface a été comparé à environ 37 cm sous deux rasantes opposées puis en mode Solide à environ 12 cm. Les creux, écailles et lèvres sont visibles à géométrie seule. Quelques facettes restent perceptibles au cadrage le plus rapproché en mode Solide. |
| Emplanture | Le départ principal visible à l’image 91 présente un raccord continu au fût et une transition du grain vers les petits axes. |

| Bande du fût | Déplacement absolu médian | 95e centile | 99e centile |
|---|---:|---:|---:|
| 0 à 2 m | 2,09 mm | 6,42 mm | 10,65 mm |
| 2 à 6 m | 1,20 mm | 4,92 mm | 8,37 mm |
| 6 à 15 m | 1,05 mm | 4,32 mm | 7,64 mm |
| 15 à 29 m | 0,70 mm | 3,81 mm | 7,16 mm |

## Commandes évaluées

| Réglage essayé | Modules établis | Aiguilles | Aiguilles en teinte printanière |
|---|---:|---:|---:|
| Valeurs d’auteur | 31 345 | 55 101 360 | 7 542 919 |
| Densité à 0,50 | 31 345 | 26 754 864 | 3 659 166 |
| Rameaux secondaires à 0,40 | 19 231 | 32 064 013 | 4 512 281 |
| Proportion printanière à 0 | 31 345 | 55 101 360 | 0 |
| Proportion printanière à 1 | 31 345 | 55 101 360 | 9 047 023 |
| Retour à la valeur d’auteur | 31 345 | 55 101 360 | 7 542 919 |

Entre les valeurs extrêmes de longueur testées, le déplacement maximal observé sur le témoin est de 37,70 mm et ses sommets à l’insertion restent fixes. La commande d’épaisseur change l’orientation en conservant les bases des 20 modules sondés. La variation de graine préserve aussi ces bases. Le réglage du pigment, la rugosité, le microrelief et la visibilité des écailles ont été rejoués dans le graphe évalué.

## Réouverture et charge

- Source autonome de 526 570 296 octets, environ 502 Mio. Zéro image et zéro bibliothèque liée. Contrôles de réouverture effectués depuis la bibliothèque centrale. La collection ajoutée dans un document vierge conserve les 31 345 modules, les matières et les commandes.
- En aperçu Matériau, le maximum observé est de **13 506 Mio de RAM** pour Blender et **9 793 Mio de VRAM** sur la carte RTX 5070 Ti Laptop, pour un seul maître sur ce poste. Les instances représentent environ 1,515 milliard de triangles de rameaux et d’aiguilles si développées. Les mesures caractérisent le maître et son aperçu interactif.
- Les cinq fichiers HD antérieurs et la source métrique de l’épicéa ont conservé leurs empreintes SHA-256.
