# Mélanges de matériaux et continuité sol-roche

Choisir selon observable. Employer Terrain Layer pour étendue de sol, patch proche pour relief et silhouettes locales, matériau de mesh pour roche orientée, decal pour une trace mince sans silhouette. Vérifier les passes et le support HDRP actif. Le [guide d’intégration](../unity/delivery.md) porte les conditions de version.

1. Lire hauteurs, normales et masques du terrain. Établir une origine et une unité en mètres pour la projection, puis partager échelle et convention de hauteur entre sol et mesh. La plage de height d’une carte n’est pas automatiquement une amplitude physique en mètres.
2. Choisir les couches qui font réellement la transition. Comparer une ligne en coupe sur sols/roches, masques visualisés et rendu après fusion. Construire variations basse fréquence, zones de contact et hauteurs du brassage à échelle du matériau. Ne pas imposer quatre couches au même endroit si deux suffisent.
3. Harmoniser le mélange de normales dans un référentiel commun, renormaliser. Lorsque UV et repères diffèrent, convertir proprement les normales et vérifier le test sur pente. Utiliser la même surface de basse fréquence des deux côtés.
4. Si un patch recouvre le terrain, rendre la bordure irrégulière et immerger les bords non visibles dans le volume. Privilégier les frontières à base de hauteur, matrice et appuis réels. Éviter surfaces coplanaires et cutters invisibles au-dessus du terrain. Les decals demandent une vérification d’ordre de projection, normales et coût, notamment avec plusieurs couches et près de l’eau.
5. Mesurer les mêmes caméras pour le matériau simple, le blend, l’ajout de patch et le decal. Inspecter mémoire, ombres, overdraw et normales compression. Les réglages de couches et height blend sont qualifiés dans le package résolu.

Pour **bloc–terre**, régler l’enfouissement en premier puis ajouter matrice de contact ou dépôt indépendant. Pour **sentier–litière**, alterner poches de sol nu, débris et végétation en amenuisant le masque graduellement. Pour **sable–gravier**, mesurer le changement de fraction et masquer la matrice dans de vrais interstices. Pour **berge–affleurement**, conserver la continuité d’orientation de matière et profils réels de relief.

Contrôler la couture en clay, normale, rendu neutre et Player sous pluie si disponible. Regarder à 10–30 cm lorsque accessible, et pendant une marche avec changements de LOD et de lumière. [RG-21](../validation/scenarios.md#rg-21) · [RG-22](../validation/scenarios.md#rg-22)
