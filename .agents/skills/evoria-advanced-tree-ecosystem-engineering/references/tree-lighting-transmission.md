# Lumière à travers les feuilles et ombres de canopée

Pour la réponse du fût, de l’écorce et des racines, suivre le [standard ligneux](workflows/trunk-bark-standard.md#calibrer-lumière-et-états-locaux). Au pied, tester la même pose au soleil rasant et à l’ombre mobile de la canopée. Le matériau garde ses paramètres intrinsèques pendant ces comparaisons.

## Caler feuille et groupe optiques

Observe une feuille au soleil, en ombre et sur silhouette à contre-jour. Établis des variations de teinte, densité de tissu et épaisseur selon les faces. Une feuille transmet et diffuse une part de la lumière incidente. Le fond et l’éclairage changent le contraste. Utilise un profil et une épaisseur adaptés au chemin HDRP, vérifie les nervures et la variation entre feuilles, et maintiens ombres internes et contrastes de couronne. [Leaf shaders](leaf-shaders.md) · [Diffusion Profiles HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/diffusion-profile-reference.html)

## Éprouver le soleil dans la forêt

1. Fixe orientation et intensité du soleil, ciel, exposition et tonemapping. Prévois soleil de face, contre-jour et vue sous les branches. Ajuste d’abord l’enveloppe de la couronne et les trouées qui laissent passer le soleil. Compare au repos et en rafale.
2. Règle les cascades et résolution des ombres à la portée utile. Sur les contacts du sol et du tronc, compare l’apport de Contact Shadows. Inspecte frange de cutout, dither, TAA et continuité des ombres dans les LOD. À distance, évalue un simplifié porteur d’ombre en conservant la masse.
3. Pour la brume, associe l’éclairage volumétrique à la position du soleil, à la visibilité des trouées et à une densité de milieu. Le sous-bois, la prairie et le pied d’une cascade peuvent avoir des profondeurs différentes. Compare ombres volumétriques si disponibles, reprojection et lisibilité en mouvement. [Brume locale HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/local-volumetric-fog-volume-reference.html)
4. Relève coût des ombres et des volumes seuls, puis au pic avec vent, eau et pluie. Valide trajectoire, relief et bord du soleil avec les mêmes réglages. Une hausse artificielle d’émission dans l’ombre change le contraste botanique.

[Éclairage avancé EVORIA](../../evoria-advanced-lighting-engineering/SKILL.md) · [Contrat matériau de l’arbre](workflows/asset-pipeline.md) · [Canopée](tree-canopy.md) · [Performance](tree-performance.md)
