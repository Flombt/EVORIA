# Construire un bloc, du volume à la peau

Partir d’une famille de forme mesurable, d’une roche parent et d’un contexte. Relever trois dimensions, plusieurs sections, base d’appui, saillies majeures et au moins un plan de rupture. La silhouette d’un même bloc peut se lire très différemment dans deux vues orthogonales. Produire ces vues en argile grise avant d’appliquer des détails.

| Niveau | Méthode | Contrôle |
|---|---|---|
| Masse et silhouette | Composer convexités et concavités de sections inégales. Couper avec plans structuraux non tous orthogonaux. Laisser quelques variations d’épaisseur et zones d’appui lisibles. | Trois silhouettes, contact en coupe, contrôle de volume et absence de pied plat exposé. |
| Ruptures porteuses | Définir pans, joints, enclaves et plans bas. Utiliser sculpture, coupe booléenne, SDF/remesh ou assemblage maîtrisé. Retoucher plans après remesh pour restaurer les arêtes. | Continuité de deux ou trois faces, écarts d’ouverture, ombre due à la vraie géométrie. |
| Relief secondaire | Ajouter éclats, bords arrondis, alvéoles et zones d’altération seulement aux endroits où l’histoire et le témoin les expliquent. | Gros plan, variation de courbure et différenciation frais/ancien. |
| Grain et microfracture | Utiliser un champ parent aux mêmes dimensions pour surfaces exposées et cassées. Déplacer en géométrie seulement si couverture en pixels, ombre et silhouette le justifient. | Lecture à 10–30 cm lorsque accessible, filtrage en mouvement, détail sans effet d’échelle agrandie. |

Pour des pans anguleux, placer les grandes coupes avant les petits éclats. Pour un bloc allongé, faire varier les sections, même si les deux extrémités suivent le même axe. Pour une plaque, préserver la courbure et l’irrégularité du chant. Pour un cœur d’altération, arrondir en priorité les angles et bords accessibles du bloc parent et conserver croûte ou altérite dans la zone où elle est observée.

Pour un bloc fendu, attribuer un repère aux deux parties avant de les séparer. Conserver ce repère et un repère de coupe dans le fichier. Contrôler leur rapprochement virtuel, puis choisir décalage, appuis et quartiers manquants plausibles. Pour un amas, construire le contact et la gravité avant le scatter. Les résidus invisibles peuvent participer à un proxy simple si les vides importants restent libres.

Pour un repère monumental, choisir d’abord les vues de vallée, puis le niveau des yeux et une vue rase du sol. Utiliser grain ou détail répétable de roche mère au même texel/m que ses fragments, masque méso non périodique pour joints et rupture et forme à vraie échelle. Tester le contour du LOD à distance et la collision près du trajet. [Fractures](fractures-and-weathering.md) · [Contacts](../ecology/placement.md) · [Performance](../unity/performance.md)
