# Feuilles HDRP, découpe et transmission

## Préparer deux faces et leur épaisseur

Commence avec HDRP/Lit et un matériau alpha-clip à double face lorsque la géométrie est une card. Calibre cutoff, face arrière et normales avec feuille face au soleil, à l’ombre, en arrière-lumière et vue de tranche. Compare le mode de normales double face avec les UV et tangentes réels. Uniformise où nécessaire la découpe dans couleur, profondeur, ombres et motion vectors. Observe bords des mips, halos, scintillement et efficacité du détourage. [Double-Sided HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Double-Sided.html) · [Lit HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/lit-material-inspector-reference.html)

Compare un matériau Translucent et un chemin de transmission/SSS selon les options effectivement disponibles. Renseigne le profil de diffusion et la carte d’épaisseur dans le modèle choisi. Les nervures épaisses peuvent modifier la relation entre transmission et absorption. Le résultat dépend de l’orientation et de la lumière. Calibre face supérieure, face inférieure, rugosité et teinte avec les mêmes références. Réserve l’émission aux matériaux qui émettent effectivement et les réglages artistiques de teinte au bon canal. [Diffusion Profile HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/diffusion-profile-reference.html)

## Construire les cas difficiles

- Pour le mouillage, ajuste localement lumière spéculaire, roughness et micro-normales à partir d’un masque d’eau. Conserve les déplacements du limbe dans les passes qui le voient. Les gouttes plus grandes peuvent être des instances proches, les plus petites se lisent par un film.
- Pour la découpe, vérifie la conservation de couverture vers les petits mips, les couleurs sur les bords alpha et les seuils attribués à chaque qualité. Mesure surdessin avec des cards plus conformées et des mips bien réglés.
- En Shader Graph ou HLSL, branche la déformation en vertex et définis comment reconstruire ou tourner les normales des feuilles. Compare quand le vent agite un rameau et quand l’arbre est immobile. Contrôle la position précédente et les motion vectors si le shader les personnalise.
- Pour un imposteur, reproduis le volume d’ombre et les changements d’éclairage pertinents. Une couleur déjà fortement éclairée peut être doublée par l’éclairage runtime. Calibre au soleil et en ombre.

Observe feuille entière, card, rameau et groupe sur fond de ciel et de sol. Note épaisseur, répartition face avant/arrière, réglage de profil de diffusion, limites de la passe et temps de trame. [Anatomie](leaves-microstructure.md) · [Transmission de canopée](tree-lighting-transmission.md) · [LOD](tree-lod-impostors.md)
