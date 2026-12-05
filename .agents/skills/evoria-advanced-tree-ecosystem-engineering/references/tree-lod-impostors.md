# LOD, cross-fades et imposteurs multivues

## Échelonner par taille à l’écran

| Niveau | Éléments à préserver |
|---|---|
| Proche | Collet, racines et géométrie visible, détail d’écorce, feuilles et microhabitats de premier plan |
| Intermédiaire proche | Silhouette, grosses branches, structure et volumes structurants |
| Intermédiaire éloigné | Simplifier branches secondaires, regrouper les feuilles, recycler les petits supports |
| Lointain | Maillage ou imposteur, contours et répartition de vides lisibles depuis le parcours |

Pour le bois, garder au LOD proche les appuis utiles, ouvertures, lèvres et fissures qui donnent un profil ou une auto-ombre perceptibles. Retopologiser et concentrer le maillage dans ces zones. Transférer progressivement les reliefs secondaires vers hauteur et normales, puis vers le détail partagé. Vérifier de profil le même volume avant, pendant et après transition. En cas de saut d’ombre ou de creux, maintenir le relief plus loin ou déplacer le seuil suivant sa taille à l’écran. [Standard du tronc](workflows/trunk-bark-standard.md)

Dans `LODGroup`, utilise les seuils de hauteur relative à l’écran. La projection varie avec taille du sujet, distance, FOV, viewport et bounds. À titre d’estimation pour un sujet centré en perspective, la fraction verticale vaut environ `hauteur / (2 × distance × tan(FOV_vertical/2))`. Privilégie un seuil mesuré sur l’asset réel. Un Hero Tree peut conserver plus longtemps les éléments visibles du profil. [LOD Group Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/lod/lod-group/class-lodgroup)

## Assurer la continuité

1. Superpose LOD proches et distants au même pivot. Contrôle hauteur, déport, points d’attache et contours sous plusieurs angles. Les grosses racines ancrées et zones de collision restent cohérentes lors du remplacement. Compare la boîte de culling à la géométrie au repos et en mouvement. Applique une marge métrique cohérente avec l’espace et l’échelle des os importés.
2. Évalue cross-fade ou dithering seulement si passes et shaders le prennent en charge. Compare couleur, profondeur, ombre, motion vectors et TAA pendant la zone de double représentation. Vérifie la restriction `Animate Cross-fading` si GPU Resident Drawer est visé. Ajuste largeur et timing selon l’objet. [Instanciation](tree-gpu-instancing.md)
3. Pour un imposteur, bake plusieurs vues d’azimut et d’élévation. Définis pivot, profondeur, normales et alpha utiles à la restitution. Selon le cas, une sélection de vues ou une interpolation limite les sauts lors des panoramiques. Vérifie trous de couronne et ombres, avec ciel et sol comme fonds. Pour une caméra haute, compare une vue supplémentaire et un LOD maillé stable.
4. Allège en parallèle animation, gouttes, organismes et contacts selon des seuils propres. L’état d’habitat persiste quand le détail s’éteint. Préserve la pose aux attaches actives du scénario.

Rejoue deux approches et deux reculs, vue rasante, dessus et rotation rapide, avec soleil latéral et fond de ciel. Relève positions de seuil, coût des doubles passes et différences de silhouette. [Canopée](tree-canopy.md) · [Tree Laboratory](tree-laboratory.md)
