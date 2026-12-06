# Contrôle qualité · Pinus cembra HD

Test 02 · 6 décembre 2026 · Blender 5.2.1 LTS. Maître éditable MODEL_ONLY, en revue visuelle au catalogue. [Modèle livré](<../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Pinus_Cembra_HD.blend>) · [Analyse des références](../../art/trees/cembra-hd/ANALYSE_REFERENCES.md)

## Couronne et aiguilles

| Vue | Constat |
|---|---|
| Images 1 et 11, arbre entier sous deux azimuts | Masse verte continue dans les grands lobes et différences d’épaisseur entre étages. Le fût reste visible sous le premier étage et par quelques passages intérieurs. Les poussées terminales et les recouvrements se lisent sur les deux faces. |
| Image 16, regard vers le haut | Les branches porteuses se devinent entre les nappes vertes. Les latérales se terminent en masses épaisses, avec des contours et des hauteurs décalés. |
| Image 61, profondeur du feuillage | Les aiguilles de l’année ressortent plus claires que les cohortes établies. La macro montre les faisceaux imbriqués, les faces pâles, les bourgeons et le bois fin qui porte la pousse. |
| Image 71, groupe reproducteur | Les cônes compacts aux teintes bleues violacées apparaissent parmi les aiguilles. La densité du couvert masque une partie des cônes selon l’angle. |

Le relevé des pixels verts de la vue 3D donne **89,6 % de couverture à l’intérieur des largeurs de couronne échantillonnées de face et 90,5 % au revers**. Le calcul classe les pixels par dominante verte sur chaque ligne horizontale de l’image. Il rapporte le nombre de pixels verts à la largeur cumulée des lignes entre leurs deux extrêmes verts. Il complète la comparaison visuelle des images 1, 11 et 16. Cette mesure décrit la projection à l’écran, avec les lumières de revue.

## Bois, écorce et appuis

| Vue ou contrôle | Constat |
|---|---|
| Image 21, collet | Les sept axes latéraux sont prolongés sous le sol. Cinq affleurent aux points sondés de la partie intermédiaire. Une ramification latérale se soulevait dans la première vue. Après correction, sa face inférieure mesurée à ce point est à −25,9 mm. Le moignon visible présente une extrémité irrégulière. |
| Image 31, deux rasantes, à 42 cm du fût | Les ombres s’inversent au bord des sillons et de la cicatrice. Les écailles courtes, les bords fracturés et les fissures axiales fragmentées reprennent les signes relevés dans T-018, T-022 et T-049 et sur le témoin botanique. Le roux demeure local au bois usé. |
| Image 41, mode Solide, à 6,4 cm | Les sillons, les bosses du fût et le bord des plaques modifient le relief. La subdivision locale améliore les petits raccords de surface. Quelques arêtes restent perceptibles à ce grossissement. |
| Image 51, jonction de branches, à 64 cm du fût | Les charpentières s’élargissent en rejoignant le tronc. Le grain se recourbe au raccord et les variations d’écorce s’atténuent selon le calibre. |
| Image 31, essai sec, humide et retour sec | Le réglage d’humidité assombrit les creux et révèle de petits reflets dans les zones les plus marquées. Le retour à zéro retrouve l’aspect mat au cadrage et à l’éclairage identiques. |

## Mesures du maître

| Contrôle | Résultat |
|---|---|
| Échelle et emprise | Sommet évalué à 15,72 m au-dessus du pivot. Emprise horizontale de 11,59 × 10,68 m. Bois enfoui jusqu’à 0,81 m. Diamètre à 1,30 m de 0,609 m en moyenne sur 16 azimuts, de 0,586 à 0,618 m. |
| Bois porteur | 2 722 534 sommets et 2 722 016 faces, une composante connexe, zéro arête non manifold. Continuité du volume sur 54 insertions principales, 182 secondaires et 15 axes racinaires dont des ramifications. |
| Aiguilles | 19 111 pousses instanciées depuis 10 prototypes, 3 533 833 fascicules et 17 669 165 aiguilles en volume. Audit des cinq bases de chaque groupe dans les prototypes. Écart maximal de 0,984 mm entre deux bases d’un groupe. Longueur mesurée dans les prototypes de 38 à 86 mm, variations d’instance en plus. |
| Cônes | 121 cônes à écailles fermées, comptés sur la source des organes. |
| Relief | 80 lèvres d’écorce attachées. Champ signé de −54,35 à +23,72 mm, valeurs extrêmes locales comprenant les cicatrices. Mesures évaluées par hauteur ci-dessous. |
| Matières et dépendances | Huit matériaux procéduraux de l’arbre. Zéro image et zéro bibliothèque externe dans la source. Plan d’inspection et lumières dans la scène d’aperçu. |
| Réouverture et réemploi | Réouverture réussie depuis la bibliothèque centrale. Ajout de la seule collection d’arbre dans un fichier vide, avec ses 19 111 pousses actives et les données de ses prototypes rendues locales. Le constructeur historique du fût du mélèze a conservé son volume fermé et ses attributs après le test de la géométrie partagée. |
| Source comprimée | 247 472 535 octets, environ 236 Mio. Construction depuis le candidat sur ce poste en environ 43 s. La cadence d’un peuplement et le budget moteur restent à mesurer lors d’une intégration. |

### Déplacement géométrique évalué

Distances absolues entre chaque sommet du bois porteur et sa position après Geometry Nodes.

| Z en mètres | Médiane en mm | 95e centile en mm | 99e centile en mm |
|---|---:|---:|---:|
| 0,05 à 2 | 2,37 | 12,52 | 21,76 |
| 2 à 5 | 1,84 | 9,48 | 19,99 |
| 5 à 9 | 1,28 | 5,38 | 9,19 |
| 9 à 14 | 0,79 | 3,69 | 6,59 |

Empreinte SHA-256 du maître livré

`f2fca2678392e2e41f7a6577a597120f1aba97b0608fe57e623af3bb78234f45`

[Rapport technique](../../art/trees/cembra-hd/RAPPORT_TECHNIQUE.md) · [Capitalisation](../../art/trees/cembra-hd/CAPITALISATION.md)
