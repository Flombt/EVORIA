# Admettre un asset dans Evoria

Appliquer la [validation minimale du `.blend`](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#vérifications-essentielles) à une mission `MODEL_ONLY`. La grille de résolution reste utilisable dans Blender. Les mesures d’import et de Player qualifient les opérations Unity demandées.

## Résolution des textures

| Résolution candidate | Usage à vérifier dans le Player |
|---|---|
| 1K | Petit élément secondaire ou surface éloignée. Contrôler le niveau de mip visible sur le trajet. |
| 2K | Point de départ pour un élément courant dont les dimensions, UV et distance permettent un détail suffisant. |
| 4K | Sujet focal, grande surface ou plan rapproché qui montre un gain visible par rapport au 2K. |
| 8K | Source de baking ou cas exceptionnel rendu à courte distance. Tester le 4K, le découpage ou l’atlas et contrôler la résidence mémoire. |

Estime les texels utiles selon la surface UV occupée et les mètres couverts. Un atlas de 2K dont une espèce occupe la moitié de la largeur fournit environ 1K sur cette largeur. Compare albédo, normales et masques séparément. Ajuste le maximum et la compression à l’import pour chaque cible et relève la taille importée, le format et les mips résidents lorsque la donnée est disponible. Le poids PNG ou EXR sur disque ne mesure pas la mémoire texture en jeu.

## Fiche de contrôle

| Élément | Valeur à relever |
|---|---|
| Provenance | URL ou source interne, auteur, version ou date et conditions pertinentes |
| Droits | Usage, attribution, modification et redistribution des sources, dont dépôt GitHub |
| Identité | Chemin, taille en mètres, orientation, pivot, statut provisoire ou accepté |
| Géométrie | Triangles et matériaux par LOD, silhouette, transitions, collisions si utiles |
| Textures | Nombre, résolution, UV, espace de couleur, carte PBR et compression par plateforme |
| Rendu et mémoire | Matériau HDRP, API, distances et captures, mémoire du mesh et des textures |

1. Renseigne provenance et droits avant import. Lorsque le produit peut être utilisé mais que ses sources sont restreintes, documente la récupération légitime et applique les conditions au dépôt.
2. Fais vérifier l’échelle, les normales, les coutures du baking et les textures sous un éclairage neutre puis le ciel cible. Inspecte l’asset au sol dans la scène prévue et au franchissement de ses LOD.
3. Compare la plus petite résolution valable et une plus détaillée au même cadrage et avec le même niveau de qualité. Relève les différences utiles dans la source ou la réponse de livraison. Actualise au besoin le [registre des assets](../../../../docs/ASSET_REGISTER.md).
