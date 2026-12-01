# Choix HDRP, VFX et requêtes runtime

Ce guide prépare une future mission Unity. La validation de la source WAT termine en [vue 3D Blender](../validation/viewport.md).

## Vérifier et choisir

1. Vérifier `ProjectVersion.txt`, manifest, lock, package résolu, asset HDRP effectif par tier, Frame Settings de caméra (eau, réfraction et options liées), Volume et API graphique. Lire la [matrice de versions](../integration/version-matrix.md). Pour une surface de jeu, produire un essai à caméra fixe et un Player cible. Faire varier l’aire, le niveau et les paramètres sélectionnés.
2. Préférer Pool pour une petite étendue calme soutenue par le test, River pour une surface de courant où géométrie et simulation conviennent, Ocean/Sea/Lake pour les vastes zones ou la houle. Tester `WaterGeometryType.Custom` avec le rendu, profondeur, orientation, query et vue immergée du vrai mesh. Une géométrie acceptée en entrée demande encore une preuve de l’effet sur le recouvrement, le courant, la simulation et les requêtes.
3. Pour une pente hors prise en charge, une lame verticale ou un film, utiliser mesh animé, Shader Graph/HLSL compatible HDRP, ou solution locale. Pour les chutes, séparer lame principale, air entraîné, impact, mousse advectée, spray et brume. Pour chaque effet, fournir un profil d’émission, vitesse, durée de vie et règle de budget, avec LOD. Le shader natif ou le shader local intervient sur une seule couche de surface visible dans une même zone.
4. Si utile, consulter les Water Samples présents dans le package résolu, recopier uniquement ce qui est autorisé par la licence et la configuration. Les exemples de Pool, Glacier ou Waterline servent à apprendre les fonctionnalités, puis à vérifier les besoins EVORIA sur de propres scènes.

### Cartes de courant natives 17.2.0

Dans une texture importée en linéaire, RG code la direction 2D et B l’influence. Le défaut +X utilise `(1, 0.5, 1)`. Calibrer axes, bornes et coordonnées locales avec les cardinales et le mode de diagnostic Current. Les groupes de bandes s’appliquent à l’agitation pour River, à la houle pour Ocean/Sea/Lake et aux rides pour Pool. Le réglage natif porte l’advection visuelle avec une vitesse uniforme par groupe. Pour tester une stagnation, une renverse ou une accélération locale des objets, exposer un champ hydrologique signé séparé. [Cartes de courant HDRP 17.2](https://docs.unity.cn/Packages/com.unity.render-pipelines.high-definition%4017.2/manual/water-create-a-current-in-the-water-system.html)

## Requêtes de consultation

Contrat de données proposé, côté hydrologie et adaptateur. Les paramètres sont position monde, corps d’eau optionnel, instant ou snapshot. Retourner état `Valid`, `Dry`, `Outside`, `Uninitialized`, `Unavailable` ou `Stale`. Un retour valide porte `waterBodyId`, timestamp, provenance, méthode, cote moyenne, hauteur de surface rendue si disponible, cote de fond ou profondeur et confiance, vitesse vectorielle locale en m/s, débit moyen signé en m³/s, température et qualité du milieu si disponibles, et état d’immersion. Une donnée absente reste explicitement absente. La profondeur d’eau est surface moins fond, l’immersion compare surface et hauteur du point.

Dans le package 17.2.0 le composant natif expose `ProjectPointOnWaterSurface(WaterSearchParameters, out WaterSearchResult)`. `currentDirectionWS` donne une **direction**. La vitesse locale et le débit proviennent du domaine WAT. Pour la projection, vérifier `scriptInteractions` et les options CPU ou de récupération de données du pipeline selon le package. Respecter le booléen retourné et contrôler tolérance, convergence, contour du corps, erreurs de bord et latence. Pour un point dans un bassin surplombé, filtrer les corps par emprise, connectivité et volume. Une chute ou un film exige une stratégie de domaine adaptée. Hystérésis et cohérence visuelle se testent au ras de la surface. Les diagnostics de laboratoire indiquent leur fournisseur.

Les colliders du fond, des blocs et des plantes interactives appartiennent aux solides. Des volumes ou triggers servent à filtrer des requêtes d’eau. Le GPU peut animer des éléments nombreux, avec projections CPU ciblées pour la caméra, l’interaction et la faune. Comparer les échantillons des deux représentations et éviter toute lecture GPU bloquante en boucle.

[Références HDRP](../sources.md#unity) · [Animation](../animation/blender-and-runtime.md) · [Interfaces](../integration/ownership.md)
