# Tronc, sections et jonctions organiques

## Générer les volumes porteurs

Commence par une ou plusieurs courbes racines–cime, en mètres. Échantillonne par longueur d’arc ou par courbure, avec un repère transporté le long de la courbe. Un repère parallèle limite les retournements sur les tronçons presque droits. Ajoute une torsion explicite pour les fibres ou cannelures que la référence montre. Un rayon `r_0(s)` décroît en moyenne et peut augmenter localement au collet, à une bifurcation ou un bourrelet. Pour la section, multiplie ce rayon par une somme d’harmoniques à faible fréquence en `θ`, avec une déformation positive bornée et des coefficients qui évoluent le long de l’axe. Ajuste la résolution là où la silhouette se voit.

| Préparation | Géométrie |
|---|---|
| Droit, incliné, courbe ou sinueux | Courbe continue, section irrégulière liée à l’échelle de l’individu |
| Torsadé ou noueux | Orientation des fibres suivie par les UV, accroissements locaux raccordés |
| Bifurqué ou multiaxe | Plusieurs axes reliés par jonctions sculptées, implicites ou pontées, avec colliers et longueurs de transition |
| Fusion locale ou déformation | Volume commun ancré à une cause structurale ou observée, continuité de fibre documentée |
| Creux ou partiellement effondré | Enveloppe à épaisseur lisible, intérieur et lèvre de rupture, collision sur l’enveloppe utile |

## Traiter la continuité

1. Génère un volume grossier puis résous les jonctions charpentières et le collet. Un champ implicite local, un remeshing ou un pontage sur anneaux contrôlés peuvent créer un raccord. Teste que l’opération conserve la forme de chaque axe, les arêtes fines et le creux souhaité.
2. Place les nœuds aux anciennes insertions. Des fibres contournent la zone, la texture se déforme vers le col anatomique, et une blessure reçoit un bourrelet d’âge variable. Un moignon cassé se termine par un volume de rupture ainsi qu’une différence de matière.
3. Cartographie les UV en mètres le long des axes. Pour une écorce qui traverse une jonction, compare continuité par transfert UV, projection locale avec masque ou retouche manuelle. Aligne la répétition des textures sur les axes et limite les coutures près des points de vue.
4. Rééchantillonne les segments et décime le milieu des fûts réguliers. Préserve collet, goulots, ruptures et cavités au LOD visible. Vérifie sections, faces inversées, auto-intersections et normales sur un tour complet.

[Branches](branching-architecture.md) · [Collet et racines apparentes](exposed-roots.md) · [Écorce](bark-materials.md)
