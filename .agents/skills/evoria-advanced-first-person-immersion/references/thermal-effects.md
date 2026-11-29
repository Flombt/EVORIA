# Chaleur, convection et distorsion optique

## Accrocher le signal à une source

Des gradients de température et de masse volumique peuvent modifier l’indice de l’air. La déviation apparente dépend du chemin des rayons dans ces gradients. Dans Evoria, identifie la roche chauffée, le sol, la lave ou le panache qui entraîne l’effet. Pour un miroitement près d’une surface, traite une fine bande dont la localisation suit la projection du sol. Pour un panache, dirige une animation montante ou advectée par le vent, avec vitesse, épaisseur et dissipation liées au contexte. La vapeur, la fumée visible ou la convection restent à la charge des producteurs environnementaux. [Transferts thermiques Evoria](../../evoria-advanced-fluid-engineering/references/thermal-fluid-dynamics.md)

## Composer le rendu

1. Utilise d’abord une géométrie ou un VFX de distorsion local, si HDRP fournit le chemin compatible. Un matériau peut transformer la couleur en espace écran autour de la projection de la source. En custom pass, échantillonne une couleur valide et limite la zone par profondeur ou masque pour éviter que le premier plan se déforme.
2. Donne une direction à la distorsion via gradient, bruit continu et advection. Calibre son amplitude en pixels de la résolution interne, sa disparition à distance et son ancrage dans le monde lors d’un changement de vue. La caméra se déplace dans le champ, tandis que la source reste en monde. Préserve le regard et les bords solides dans les zones où un joueur s’approche.
3. Vérifie l’ordre transparence et distorsion pour une lame d’eau, une fumée ou un volume superposé. Offre un repli composé de panache et de contraste ou d’une distorsion atténuée, selon la cible et le profil du joueur.
4. Échantillonne des courbes d’intensité dérivées de température ou d’âge de la source sans redéfinir le champ thermique. Le déclenchement et le fondu restent reproductibles après chargement.

Prends un point de mire au-dessus de la source et un autre devant. Compare caméra fixe, approche et changement de direction du vent en DX12 ou sur l’API cible. Note la zone distordue en pixels, le déplacement maximal, la transparence, les traînées et le coût de passe. [HDRP](hdrp-integration.md) · [Exemple de déplacement UV](../assets/examples/CameraLensDistortion.hlsl) · [Confort](camera-accessibility.md)
