# Construire une section ruisseau–cascade–bassin

## Dessiner la section

1. Commence par une coupe de l’amont, de la chute et de l’aval, avec niveaux en mètres, direction et relevés des roches au-dessus et sous la surface. Lis cette coupe depuis la berge et depuis le parcours. Un point de départ est la jonction avec une rive rocheuse et une poche de végétation humide.
2. Dans une scène d’essai, vérifie les options de l’asset HDRP, des Frame Settings et des réglages d’eau pour chaque plateforme. Compare la surface native au besoin d’orientation par tronçon et de raccord local. Pour une solution sur maillage, expose le niveau, la largeur et la vitesse que l’artiste peut ajuster en amont de la validation.
3. Vérifie le niveau du plan là où le profil de fond change. Donne aux UV de ruisseau un axe dans le sens de l’écoulement et garde l’échelle des motifs cohérente au passage d’un segment à l’autre. Un champ de direction peut traiter les virages et remous localisés. Teste-le avec des flèches ou un damier animé.

## Composer la chute

| Couche | Mise en place et diagnostic |
|---|---|
| Lame principale | Maillage continu orienté du bord de chute au pied. Inspecter la silhouette de côté, puis le défilement vertical et la stabilité du raccord en haut. |
| Turbulence et écume | Localiser la mousse aux obstacles, au pied et en aval. Laisser le mouvement reprendre le courant du bassin ou du ruisseau. Réduire la répétition par un masque à variation d’échelle. |
| Gouttelettes et brume | Concentrer les projections près du point d’impact. Ajuster taille, vitesse, durée et bornes. Comparer la superposition avec les surfaces transparentes en regard rasant. |
| Roches et berges | Montrer des objets submergés selon profondeur et réfraction. Régler une bande humide selon le niveau et les embruns, puis vérifier la continuité de smoothness côté sec. |
| Son | Placer une source principale au pied, puis atténuer les sons des tronçons selon la distance. Contrôler le fondu en suivant le chemin. |

## Rejouer les vérifications

1. Compare deux angles rasants et un angle élevé. Fais sortir du cadre un élément réfléchi. Identifie le repli attendu lorsque la contribution screen-space disparaît.
2. Remonte le cours d’eau depuis le bassin, passe le pied de chute et tourne à proximité. Vérifie le sens, les discontinuités, la stabilité de la mousse et les jonctions sèches/humides. Désactive chaque couche pour isoler une anomalie ou un coût.
3. Mesure une caméra proche au pic d’émission et une vue éloignée. Note coût des surfaces, caustiques éventuelles et VFX, résolution et API. Sur un profil sans la fonctionnalité native choisie, vérifie la surface alternative, les rives et les silhouettes. Calibre chaque profil sur le Player de sa plateforme. [Pipeline graphique](../../../../docs/GRAPHICS_PIPELINE.md)
