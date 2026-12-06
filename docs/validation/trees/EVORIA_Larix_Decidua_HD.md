# Contrôle qualité · EVORIA Larix decidua HD

Test 01 · 6 décembre 2026 · Blender 5.2.1 LTS. Maître éditable MODEL_ONLY, un mélèze adulte à feuillage d’été. Statut du catalogue `Visual Review`, en attente de validation artistique. [Modèle livré](<../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Larix_Decidua_HD.blend>) · [Rapport technique](../../art/trees/larix-hd/RAPPORT_TECHNIQUE.md)

## Revue dans Blender

| Cadrage | Constat et comparaison |
|---|---|
| Images 1 et 11, volumes entiers de deux côtés, à environ 50 m du fût | Flèche unique, étages irréguliers et couronne ouverte. Les extrémités se redressent par endroits et des rameaux plus fins s’infléchissent. La continuité verticale et les vides reprennent les caractères relevés dans les séries B-002, B-016 et B-024. Des prolongements feuillés ont été ajoutés dans les zones trop vides des versions de travail. |
| Image 21, collet, à 3,72 m | Le profil s’élargit et se prolonge dans les racines qui percent le plan de plantation. Les fibres suivent l’allongement du collet. Les plaques bombées de la première version ont laissé place à des reliefs plus bas et irréguliers. |
| Image 31, fût et cicatrice à 44 cm, deux éclairages rasants | Cadrage et exposition fixes. Les ombres s’inversent dans la cuvette et au droit des pelures. Le roux demeure local près du vieux bois exposé. Les sillons interrompus et les lèvres s’appuient sur T-003, T-040 et T-042. La patine s’appuie sur la photographie botanique. |
| Image 41, mode Solide, à 15 cm du fût | La cuvette et son bourrelet subsistent en géométrie, avec des crêtes qui modifient la silhouette. Certaines lèvres gardent des facettes à cette distance. |
| Image 51, jonction de charpentière à 68 cm | Le bois s’élargit dans le raccord et la continuité se lit au départ de la branche et sur le relais secondaire visible. La réduction du relief sur les axes plus étroits adoucit la transition. |
| Images 61 et 71, pousse proche et vue par dessous | Rosettes, bases fichées dans leurs brachyblastes, aiguilles isolées sur le bois long, relief des faces et variantes de vert observés. Les pousses reprennent les observations de F-016 et F-017. Les épaules de certains brachyblastes restent simples à l’échelle de quelques centimètres. |

Les contrôles ont été effectués dans la vue 3D de Blender sur la version livrée. [Fiche des 100 références et sources botaniques](../../art/trees/larix-hd/ANALYSE_REFERENCES.md)

## Mesures et réouverture

| Contrôle | Résultat |
|---|---|
| Dimensions évaluées | Sommet à 29,00 m au-dessus du pivot. Emprise horizontale de 11,12 × 10,20 m. Maillage jusqu’à 0,84 m sous le repère du sol. À Z = 1,30 m, diamètre de 0,749 m en moyenne sur 16 azimuts, de 0,738 à 0,759 m. |
| Appuis | Pivot et plan de revue à Z = 0. Sept axes sondés sur le maillage évalué. Quatre percent le plan aux points sondés et trois y passent déjà dessous. Les sept extrémités des axes descendent sous le repère, de −0,24 à −0,46 m. |
| Enveloppe porteuse | 3 736 969 sommets, 3 737 139 faces, une composante connexe, zéro arête non manifold. Fusion de 69 insertions principales et 492 secondaires. Le nettoyage a retiré 9 265 sommets isolés par le remesh. |
| Relief | 72 lèvres géométriques. Champ signé mesuré de −34,8 à +14,0 mm, avec les extrema locaux des reliefs et cicatrices. Les mesures par hauteur ci-dessous portent sur la déformation évaluée de l’enveloppe. |
| Feuillage et organes | 13 452 instances évaluées, 8 prototypes de pousses, 3 245 931 aiguilles géométriques représentées par les instances. De 28 à 40 aiguilles par rosette. 102 pédoncules comptés sur la géométrie des cônes. |
| Matériaux et dépendances | Quatre matériaux procéduraux de l’arbre. Le plan de revue a son propre matériau neutre. Zéro image, zéro nœud de texture image ou d’environnement et zéro bibliothèque externe dans la source. |
| Réouverture et réemploi | Réouverture réussie depuis la bibliothèque centrale dans la scène d’aperçu. Ajout de la seule collection d’arbre dans un fichier vide, avec ses 13 452 instances actives et son pivot d’origine. Test de régression de l’ancien constructeur du fût réussi avec ses UV et ses données `Wind`. |
| Empreinte du fichier | 239 150 676 octets, soit 228 Mio. Reconstruction locale en environ 97 s. Ces mesures concernent le maître Blender pour un seul arbre. |

### Déplacement géométrique par hauteur

Valeur absolue du déplacement des sommets entre le maillage de base et le modificateur évalué. Les amplitudes baissent avec la hauteur. Les valeurs regroupent fût et bois soudé à la hauteur mesurée.

| Z en mètres | Médiane en mm | 95e centile en mm | 99e centile en mm |
|---|---:|---:|---:|
| 0,05 à 2 | 1,87 | 7,88 | 13,31 |
| 2 à 5 | 1,33 | 7,15 | 13,14 |
| 5 à 12 | 0,71 | 3,37 | 5,66 |
| 12 à 22 | 0,52 | 2,60 | 4,71 |

Empreinte SHA-256 du maître livré

`6aae8c11efd72f6832f1294018260e56351219fb5412bd311e240925a2b0f42b`

[Capitalisation du Test 01](../../art/trees/larix-hd/CAPITALISATION.md)
