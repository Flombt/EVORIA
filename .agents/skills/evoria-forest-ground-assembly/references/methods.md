# Composer les couches et les transitions

## Lire le sol dans sa station

Le [guide GEO des horizons](../../evoria-advanced-geology-ground-engineering/references/geology/soils-and-deposits.md) porte les critères pédologiques et les dépôts. Choisir la base minérale et les horizons observables. Décrire leurs épaisseurs, granulats, agrégats, racines et caractère progressif des transitions. Déterminer le type d’humus sur une coupe documentée. La dominante arborée, la pente, la profondeur et le régime hydrique orientent les proportions. Comparer couverture à aiguilles et couverture à feuilles par structure, encombrement et saison.

Pour un sentier, distinguer axe praticable, épaule, bord de litière, petites rigoles et vides. Les études de [sentier plat](../../../../ASSETS_3D_READY/Ground/sentier_plat.blend) et [sentier courbe](../../../../ASSETS_3D_READY/Ground/sentier_courbe_montee.blend) servent de sources de reprise à inspecter. Relever les défauts de pente ou continuité avant extraction. Partir des [coupes et sentiers GEO](../../evoria-advanced-geology-ground-engineering/references/modeling/soil-and-path-tiles.md) pour module, matrice et relief.

## Composer sur la topologie cible

Pour un patch, partager origine en mètres, tangente, normale, résolution et hauteur de bord. Échantillonner une zone de marge, puis définir densités et exclusions en coordonnées du terrain. Poser les appuis prioritaires comme rochers et racines. Instancier les débris visibles et les colonies à une densité contrôlée. Terminer par le matériau de fond et les détails de surface de moyenne distance. Employer les courbes et instances sélectionnées dans le coordinateur. Garder source, masque et objets éditables. Une liaison future peut soumettre des paramètres de largeur et densité sans modifier l’échelle des textures.

Suivre les [mélanges GEO](../../evoria-advanced-geology-ground-engineering/references/materials/terrain-blends.md) pour height, normales dans un repère commun et marges. Éviter les bandes coplanaires et les répétitions à phase fixe. Répartir les poches de feuilles, terre et cailloux selon le relief et la station. Lorsqu’une flaque existe, conserver la surface et les masques de WAT et du mouillage, et réduire les instances incompatibles dans son emprise. Estimer les coûts d’instances et de recouvrement par surface. Réserver les choix de colliders et de batching au livrable d’intégration.

## Revoir les joints

Appliquer `PREVIEW_ROCKS` ou `PREVIEW_MACRO` selon la profondeur et le détail. Placer deux patchs adjacents à même échelle, suivre le bord en vue rase puis en marche, vérifier le clay des appuis et les matières sec/humide à même lumière. Contrôler les bords aux angles obliques. Préserver la continuité du passage, l’irrégularité des marges et l’horizon qui donne la profondeur.
