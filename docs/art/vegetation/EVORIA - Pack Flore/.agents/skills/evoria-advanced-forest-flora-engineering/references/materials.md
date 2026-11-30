# Matériaux PBR et optique végétale

## Répartition des signaux

| Signal | Acquisition ou construction | Contrôle |
|---|---|---|
| Couleur de base | Construire depuis lumière diffuse neutralisée, charte et relevé recto-verso, ou procédure de texture sourcée | Texture couleur sRGB. Une ombre d’éclairage appartient au rendu et l’AO à sa carte |
| Relief | Répartir entre épaisseur du mesh, plis, nervures visibles, normal tangent, microdetail et hauteur facultative | Import Unity de type Normal Map. Vérifier l’orientation en lumière rasante, en particulier le signe des vallées et la convention de vert |
| Smoothness et métal | Mesurer la largeur du reflet visuellement. À encodage égal, smoothness = 1 − roughness. Feuilles, bois, pétales et thalles sont traités comme diélectriques | Texture de données linéaire, métal à zéro pour ces organes, reflets contrôlés avant usage de couche supplémentaire |
| Transparence de contour | La carte alpha représente la couverture, conserver de la couleur dilatée hors du bord pour les mips | Comparer seuil, couverture mip, ombre portée et contour TAA. Inspecter pixels de bord et orientation en plongée |
| Transmission et diffusion | Épaisseur relative, nervures plus opaques, pigment filtrant et différences recto/verso. Sur pétale fin, calibrer le bord clair et la zone d’onglet | Tester le mode HDRP choisi avec lumière arrière, face et côté, exposition verrouillée. Transmission sans ajout d’émission décorative |
| Âge et environnement | Masques de nervures, âge, déchirures, zones sèches, humide, neige, boue ou givre. Les valeurs décrivent le matériau de l’organe | Les états sont fournis par les systèmes actifs et les transitions gardent les détails du taxon |

Dans HDRP 17.2, la Mask Map assemble `R` metallic, `G` AO, `B` detail mask et `A` smoothness. Choisir `sRGB (Color Texture)` désactivé et vérifier compression BC/format sur chaque plateforme. Garder les cartes d’épaisseur et masques de déformation linéaires. Vérifier l’existence et la registration du Diffusion Profile dans la version et le Volume utilisés. Le montage de référence du dépôt est expliqué dans le pipeline graphique (`docs/GRAPHICS_PIPELINE.md` dans le projet EVORIA). [Mask Map et Detail Map HDRP 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Mask-Map-and-Detail-Map.html)

## Choix par organe

- **Feuille et fronde.** Partir de Lit opaque ou Alpha Clipping, avec double face et mode de normale comparés sur une pente et un revers. Modéliser les nervures structurantes et dégrader les nervures fines en normal. Le revers peut être glauque, tomenteux, plus clair ou plus sombre selon la fiche. Tester Transmission/Translucent ou l’option associée au profil de diffusion dans la version utilisée. Une feuille translucide garde une bonne lecture de la lumière bloquée par les nervures. Une succulente transmet surtout à la marge et demande épaisseur et rugosité propres.
- **Fleur.** Différencier sépale, pétale et pollen. Comparer en contre-jour la transmission aux extrémités et celle du tube ou de l’onglet. Vérifier la lecture des motifs à l’intérieur de la corolle. Un pétale cireux, un pétale mat et une cloche veloutée ont des distributions de reflet différentes. Adapter les poils aux pixels visibles plutôt qu’augmenter uniformément l’alpha.
- **Bois jeune et microrelief.** Diriger lenticelles, nervure et stries vers l’axe qui les porte. Utiliser masque de hauteur à micro-échelle sur une pierre ou un tronc, placer les surplombs et silhouettes en vraie géométrie. Sur une mousse, conserver sa couleur diffuse et les transitions au substrat, avec une normal map à taille réelle. Pour thalles et sporophores, travailler séparément surface exposée et hyménophore ou revers.
- **Aquatique.** Les feuilles immergées conservent leurs propriétés propres. Comparer la même géométrie avec le Volume d’eau actif au-dessus et au-dessous. Turbidité, extinction et caustiques viennent de l’eau. Éviter un second assombrissement basé sur l’intégralité de la profondeur dans le matériau de plante. Pour une flottante, vérifier reflets, interface et absence de scintillement quand la surface bouge.

## Humidité, pluie et neige

La pluie assombrit parfois les surfaces mates et augmente la netteté des reflets selon le tissu. Ajuster depuis prises sèches/humides en lumière identique. Utiliser un masque de réception des faces orientées, une réserve d’interception par organe et un seuil de saturation artistique borné auquel excès et égouttement peuvent être délégués. Une goutte visible en macro est un effet près de la caméra si l’eau ou VFX l’expose. Distribuer rosée/givre suivant conditions de condensation/gel, masques d’exposition et températures de la scène. La neige garde le support, la gravité et la fonte comme entrées. Voir [réactions aux champs](environment-response.md).

## Matériaux partagés et tentatives de qualité

D’abord valider un exemplaire et son mips/alpha dans le moteur. Comparer une lame géométrique mince à une carte découpée dans une parcelle, à silhouette et densité proches. Mutualiser les atlas de la même échelle et les paramètres de matériaux par groupes. Garder les nuances et diagnostics spécifiques en UV ou variantes de texture. Augmenter résolution en fonction de texels visibles, quantité de cartes résidentes et compression. Tester 2K/4K par atlas avant de créer une texture dédiée plus lourde. Vérifier ombres, GBuffer/Forward, motion vectors, culling double face et compatibilité instancing dans le Frame Debugger. [Budgets et mesures](performance.md)
