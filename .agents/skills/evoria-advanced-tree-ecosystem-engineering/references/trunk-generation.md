# Tronc, sections et jonctions organiques

Le [standard du tronc, de l’écorce et des appuis](workflows/trunk-bark-standard.md) définit les contrôles communs au fût, au collet et aux charpentières.

## Générer les volumes porteurs

Commence par une ou plusieurs courbes racines–cime, en mètres. Échantillonne par longueur d’arc ou par courbure, avec un repère transporté le long de la courbe. Un repère parallèle limite les retournements sur les tronçons presque droits. Ajoute une torsion explicite pour les fibres ou cannelures que la référence montre. Un rayon `r_0(s)` décroît en moyenne et peut augmenter localement au collet, à une bifurcation ou un bourrelet. Place des sections témoins avant et après chaque variation structurante. Interpole rayon, ovalisation, orientation et déport des centres. Des harmoniques à faible fréquence en `θ` conviennent aux cannelures relevées, avec amplitude bornée et coefficients continus le long de l’axe. Calibre leur influence d’après les sections et attaches.

| Préparation | Géométrie |
|---|---|
| Droit, incliné, courbe ou sinueux | Courbe continue, section irrégulière liée à l’échelle de l’individu |
| Torsadé ou noueux | Orientation des fibres suivie par les UV, accroissements locaux raccordés |
| Bifurqué ou multiaxe | Plusieurs axes reliés par jonctions sculptées, implicites ou pontées, avec colliers et longueurs de transition |
| Fusion locale ou déformation | Volume commun ancré à une cause structurale ou observée, continuité de fibre documentée |
| Creux ou partiellement effondré | Enveloppe à épaisseur lisible, intérieur et lèvre de rupture, collision sur l’enveloppe utile |

## Traiter la continuité

1. Génère un volume grossier puis résous les jonctions charpentières et le collet. Un champ implicite local, un remeshing ou un pontage sur anneaux contrôlés peuvent créer un raccord. Sculpte les évasements et les crêtes de fourche qui appartiennent à l’individu. Inspecte le raccord de part et d’autre et en coupe pour déceler un tube traversant, un cap droit exposé ou un volume écrasé.
2. Place les nœuds aux anciennes insertions. Des fibres contournent la zone, la texture se déforme vers le col anatomique, et une blessure reçoit un bourrelet d’âge variable. Un moignon cassé se termine par un volume de rupture ainsi qu’une différence de matière.
3. Cartographie les UV en mètres le long des axes. Pour une écorce qui traverse une jonction, compare continuité par transfert UV, projection locale avec masque ou retouche manuelle. Vérifie le transfert des attributs de section, UV et déformation après la fusion. Fais suivre le grain à chaque branche avec la transition visible à la grille UV.
4. Rééchantillonne les segments et décime le milieu des fûts réguliers. Préserve collet, goulots, ruptures et cavités au LOD visible. Vérifie sections, faces inversées, auto-intersections et normales sur un tour complet.

[Branches](branching-architecture.md) · [Collet et racines apparentes](exposed-roots.md) · [Écorce](bark-materials.md)
