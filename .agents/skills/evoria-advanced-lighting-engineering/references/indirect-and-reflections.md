# Lumière indirecte et réflexions d’environnement

## Diffus indirect

Sépare l’ambiance issue de la convolution diffuse du ciel, les rebonds sur les surfaces et l’occlusion. Mesure des sphères grises dans l’ouverture, sous un arbre et dans une cavité à exposition fixe. Isoler la lumière directionnelle permet de comparer le niveau diffus et de repérer une fuite ou un bake qui survit à la nuit.

| Méthode | Vient de | Décision et limite à éprouver |
|---|---|---|
| Ambient probe et ciel | Couleur directionnelle filtrée du ciel | Socle sans DXR. Synchroniser scène, ciel visible, environnement ambiant et spéculaire. Mesurer la portée de l’occlusion et la lisibilité de l’intérieur. Consigner mode de mise à jour et captures. |
| Lightmaps et sondes historiques | Calcul précalculé pour géométrie et éclairage définis | Utiliser pour les structures et contributions stables qui le justifient. Une source mobile ne produit pas de nouveaux rebonds dans un bake. Identifier le sky bake. |
| APV | Grille volumétrique adaptative de sondes, données de bake, interpolation | Régler espacement, groupes de scènes et subdivision. Inspecter cellules, invalidité, seams et fuites en cavité. Les objets dynamiques peuvent lire la grille. Les rebonds stockés restent liés à la géométrie et à l’éclairage échantillonnés. |
| Lighting Scenarios | Jeux de coefficients précalculés dans un Baking Set | Calibrer plusieurs états et leur subdivision compatible. Blending possible selon options du package et de l’asset. Mesurer mémoire, streaming, latence, transitions et persistance. Contrôler que la géométrie de saison et de canopée supporte les données. |
| Sky Occlusion APV | Valeur d’occlusion et éventuellement direction calculées au bake, couleur du ciel actualisée | Approche du diffus du ciel variable. Vérifier mode de lumière et GPU lightmapper, puis les valeurs bake et la mise à jour ambiante. Les récepteurs suivent le changement du ciel. Les occluders pris en compte restent ceux du calcul. Sur la version observée, le bake traite les contributeurs comme opaques et gris par défaut. Isoler l’effet des feuilles dans le Baking Set et contrôler les fuites après changement. |
| SSGI | Traçage écran à partir de profondeur/couleur, reconstruction et historique | Ajoute des relations dynamiques visibles. Les bords, disocclusions et parties hors écran éprouvent l’effet, notamment quand le joueur se retourne. Tester le chemin de secours réellement sélectionné. |
| RTGI et RTAO | Géométrie accélérée selon les passes et le matériel | Mesurer reconstruction, mise à jour des instances, déformation, matériaux supportés, bruit et coût. RTAO mesure de l’occlusion. RTGI traite le diffus selon le mode. Garder la référence raster. |

Vérifie par matériau le remplacement ou le mélange effectif de la contribution indirecte. Isole native, ambiant et données précalculées avant toute compensation. Un soleil de midi dans un bake donne un mauvais témoin nocturne. Avec l’éclairement nocturne réel, une surexposition peut amplifier une fuite imperceptible de jour. [APV à l’exécution](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/probevolumes-understand-changing-lighting-at-runtime.html) · [SSGI](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Override-Screen-Space-GI.html)

## Spéculaire indirect

Vérifie d’abord l’hypothèse de rendu. Le manuel HDRP 17.2 décrit un chemin par défaut qui essaie l’information écran si disponible, puis les Reflection Probes valides et le ciel. Planar et RT ont leurs propres conditions et priorités de passage. HDRP peut mélanger ou choisir les contributions selon couverture, poids d’influence, roughness, mode et matériau. Vérifier les passes dans le package et sur la surface ciblée. Le reflet spéculaire direct des sources est évalué avec la géométrie source/surface/observateur.

| Méthode | Utilité | Limites et contrôle |
|---|---|---|
| Ciel | Socle distant et stable, image convoluée par rugosité | Rendu différent du ciel visible si environnement figé. Vérifier luminosité, convolution, masque et révision au coucher. |
| Reflection Probe cubemap | Environnement local valide hors champ dans son volume d’influence | Erreur de parallaxe sur reflets nets, contenu obsolète ou transition de sonde. Choisir proxy et influence quand applicables, et une capture à budget borné. |
| Planar Reflection Probe | Plan calme avec parallaxe dépendante de la caméra, particulièrement visible au bassin | Coût d’un autre rendu, culling, reflet d’objets hors masque et limites de l’approximation plane. Tester eau animée et brume. |
| SSR | Mouvement des reflets issus des informations visibles | Géométrie hors écran absente, historique au bord, profondeur occultée, limitations par roughness/transparence. Prévoir sonde/plan/ciel selon le récepteur et vérifier la transition. |
| Ray-traced reflections | Géométrie hors champ selon les instances et le masque du mode actif | Portée et roughness limites, matériaux et passes spécifiques, denoise, coût notamment à la lisière. Garder un profil sans DXR. |

Planifie les captures de sondes selon la scène, le dernier état pertinent, les seuils d’écart, la visibilité et le coût. Déclenche un rafraîchissement si le ciel, les nuages ou la zone de reflet changent suffisamment. Rétablis un secours cohérent au saut d’heure. Pour la preuve, placer sphères chrome et rugueuse, flaque et bassin. Tourner la caméra dès qu’un arbre passe le bord, vérifier les transitions de sondes et isoler la contribution qui vole la priorité. Mesurer reflets et ciel au même instant et sous brouillard. Une référence Path Tracing peut aider si l’intégralité du matériau et de la scène est supportée. [Hiérarchie HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/how-hdrp-calculates-color-for-reflection-and-refraction.html) · [Matrice T28–T36 et T58](test-matrix.md)
