# Ortie dioïque

*Urtica dioica* L. · Urticaceae · **flora-urtica-dioica** · Révision 01 · 1er décembre 2026

[Planche botanique A3](Planche_Ortie_dioique.pdf) · [Source Blender](FLORA_URTICA_DIOICA_BLOCKOUT_01.blend) · [Fiche du Pack Flore](../../../EVORIA%20-%20Pack%20Flore/.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-urtica-dioica.md)

## Traits vérifiés

- **Identité, stade et taille.** GBIF confirme *Urtica dioica* L. au rang espèce. Le portrait suisse donne **50 à 120 cm** pour le port et **juin à septembre** pour la floraison. La clé suisse décrit des limbes matures de **5 à 15 cm**. La tige jeune et le limbe en cours d’expansion peuvent être plus petits. [GBIF 7960979](https://api.gbif.org/v1/species/7960979) · [Info Flora / Flora Helvetica 2018](https://www.infoflora.ch/fr/flore/urtica-dioica.html) · [Clé du genre *Urtica*](https://www.infoflora.ch/fr/flore/urtica.html)
- **Feuillage.** Les feuilles sont opposées décussées, à base souvent cordée, munies de grandes dents et d’une pointe plus longue que les dents latérales. Les limbes supérieurs tendent à s’allonger. Quatre stipules libres sont décrites à chaque nœud. Les poils urticants sont mêlés à des poils plus courts. Le relevé d’Ensikat et collègues donne **1,38 mm** pour la longueur de poil urticant indiquée pour l’espèce. [Info Flora](https://www.infoflora.ch/fr/flore/urtica-dioica.html) · [K. Taylor, 2009](https://doi.org/10.1111/j.1365-2745.2009.01575.x) · [Ensikat et al., tableau 1](https://www.mdpi.com/2072-6651/13/2/141)
- **Floraison femelle.** Cette vivace est généralement dioïque. Les panicules partent des aisselles et tendent à pendre chez la femelle. La description britannique relève quatre axes d’inflorescences par nœud fertile et une fleur femelle verdâtre à périanthe formé de deux pièces grandes et deux petites, autour d’un ovaire à stigmate en touffe. [K. Taylor, 2009, description et section VIII](https://doi.org/10.1111/j.1365-2745.2009.01575.x) · [Macro de la fleur femelle, Pancrat](https://commons.wikimedia.org/wiki/File:Urtica_dioica_fleurs_femelles.jpg)
- **Rhizome.** Le réseau rampant et sympodial produit des racines ramifiées et des pousses aux nœuds. Les rhizomes jeunes peuvent être rougeâtres et le liège des plus vieux est jaunâtre. La revue de *Preslia* rapporte généralement des rhizomes dans les **20 premiers centimètres** du sol et une architecture variable selon le milieu. [K. Taylor, section VI A](https://doi.org/10.1111/j.1365-2745.2009.01575.x) · [M. Šrůtek et M. Teckelmann, 1998](https://www.preslia.cz/article/495)

## Choix de modélisation

Le sujet est **une touffe clonale femelle en floraison**, avec trois tiges fertiles, une tige végétative intermédiaire et deux jeunes pousses. Les classes décrivent l’avancement des pousses de la touffe. L’emprise totale en X × Y mesure **0,853 × 0,614 m**. La silhouette atteint **Z = +1,113 m** et les racines descendent jusqu’à **Z = −0,141 m**. Les nœuds du rhizome occupent **0,640 m** suivant X et se répartissent entre **3,8 et 7,1 cm** sous le niveau nominal du sol. Le trajet des rhizomes, les effectifs d’organes et les dimensions de la touffe sont propres à cette reconstruction.

| Tige | Stade | Hauteur de l’apex de la tige | Paires | Nœuds fertiles |
| --- | --- | ---: | ---: | ---: |
| A01 | Femelle mature | 1,102 m | 12 | 5 |
| A02 | Femelle mature | 0,968 m | 11 | 4 |
| A03 | Femelle mature | 0,832 m | 10 | 5 |
| A04 | Végétative intermédiaire | 0,667 m | 9 | 0 |
| A05 | Jeune pousse | 0,438 m | 8 | 0 |
| A06 | Jeune pousse | 0,302 m | 7 | 0 |

Les **114 limbes** sont des maillages triangulés à épaisseur réglable. Les 14 nœuds fertiles portent **56 axes de panicules** et leurs ramifications. Le modèle répartit des fleurs verdâtres le long de ces axes et détaille le périanthe et les stigmates en géométrie sur le témoin suivi en macro. Les poils sont présents sur les limbes et les tiges à deux tailles. La carte de nervation incorporée suit le limbe et le matériau du revers accentue le relief des nervures.

## Réouverture et contrôles Blender

### Studio, échelle et cadrage

Le fichier livré a été rouvert dans un processus distinct sous **Blender 5.2.1 LTS**. La scène **01 · Présentation studio**, la caméra de trois quarts et la vue caméra sont actives à l’ouverture. Les neuf scènes sont en métrique à l’échelle 1 avec **Z vertical**. Le pivot **PIVOT · interface du sol** est en **(0, 0, 0) m**. Le plan blanc mat est sous l’extrémité racinaire la plus basse avec un écart de **0,06 mm**. Une source principale diffuse éclaire de trois quarts, avec un remplissage plus faible et un contre-jour doux.

Les **neuf PNG opaques** proviennent de cette source à l’image 1, sous Cycles avec débruitage et calcul sur RTX 5070 Ti Laptop sous OptiX. La vue de présentation couvre toute la géométrie avec au moins **5,5 %** de marge au bord. Les vues des feuilles isolent le même limbe, ses poils et son pétiole. Les vues rapprochées conservent le fond blanc.

### Rhizome, paires de feuilles et panicules

- Les **11 segments de rhizome** partagent **12 nœuds** dans un seul réseau. Les bases des six tiges coïncident avec leurs nœuds d’ancrage à moins de **0,001 mm**. Les **38 racines adventives** prennent naissance à proximité de ces mêmes nœuds, à l’intérieur des raccords du rhizome.
- Les **57 paires** sont opposées. Entre deux nœuds successifs, la rotation s’écarte de 90° de moins de **9,8°**. Les faces supérieures des 114 limbes ont une orientation cohérente en projection locale. Le limbe témoin A01.N06.G mesure **14,8 × 7,0 cm**. Son pétiole mesure **3,94 cm** le long de sa courbe.
- Les **56 axes axillaires** mesurent **4,9 à 9,4 cm** le long de leurs courbes et sont plus longs que les pétioles du nœud correspondant. Leurs extrémités descendent de **3,0 à 6,6 cm** sous leur insertion. La vue 08 vérifie les pièces vertes et les stigmates clairs en touffe.

### Édition et géométrie transférable

Le point d’insertion du limbe témoin a été déplacé de **10,97 mm**. Le centre de l’extrémité du pétiole a suivi avec un écart inférieur à **0,001 mm**. Un déplacement du nœud A01.N06 de **10,93 mm** a entraîné le centre de la tige au raccord, le pétiole témoin et l’axe florifère témoin. La pose a été rétablie après ces essais. Dans une collection de tige, sélectionner l’origine du nœud ou du limbe pour modifier la pose. Le texte Blender **EVORIA · Lire le modèle** précise les commandes d’édition.

Un export glTF temporaire de la collection évaluée a donné **771 maillages et un pivot**. La collection `FLORA_EXPORT` contient les organes du seul sujet. Le plan, les caméras, les lumières et le profil de section des tiges sont rangés dans leurs collections dédiées. Le contrôle glTF porte sur le périmètre et les surfaces évaluées. La source conserve ses graphes de matériaux et ses courbes. La géométrie évaluée pour la revue studio représente **2 085 132 triangles**.

## Placement

Le portrait suisse associe l’ortie dioïque aux **sols riches en nitrates**, notamment en milieux perturbés. Il indique l’étagement collinéen à subalpin, parfois alpin. Les repères Landolt sont **H 3+w+, L 3, R 3, T 3+, N 5**. Les lisières et les berges sont des situations candidates selon la fiche. [Info Flora, écologie](https://www.infoflora.ch/fr/flore/urtica-dioica.html#ecologie) · [K. Taylor, sections II et III](https://doi.org/10.1111/j.1365-2745.2009.01575.x)

### Essai du bord de chemin

Le test utilise une grille de **25 cm** et huit orientations, de 0° à 315° par pas de 45°. Il vérifie d’abord la clairance du chemin sur l’ensemble de la géométrie projetée, puis l’emprise des organes souterrains de la touffe dans la zone commune aux deux masques. Les intervalles métriques sont des paramètres du scénario de contrôle.

| Paramètre de l’essai | Valeur |
| --- | --- |
| Chemin et bord protégé | Bande de **1,20 m** centrée sur Y = 0, avec un bord préservé de **0,25 m**. Limite côté implantation à Y = +0,85 m. |
| Zone riche | X de −2,14 à +2,14 m et Y de 0,77 à 2,36 m. |
| Zone perturbée | X de −1,91 à +1,91 m et Y de 0,81 à 2,15 m. |
| Échantillonnage | X de −2 à +2 m et Y de 0,75 à 2,50 m, soit **1 088** combinaisons de position et d’orientation. |

| Décision | Nombre |
| --- | ---: |
| Admis | **223** |
| Intersection du bord protégé | 340 |
| Ancrage hors de la zone riche | 387 |
| Ancrage hors de la zone perturbée | 138 |

Dans les poses admises, l’écart minimum mesuré entre l’emprise entière et la limite du bord protégé est de **2,49 cm**. Aux quatre points témoins, les huit rotations sont admises dans la plage centrale et rejetées au bord protégé, dans le chemin et dans la zone latérale riche dont l’ancrage franchit la limite de perturbation. Les contrôles portent sur un masque métrique synthétique calculé avec le maillage de la touffe.

### Données à confirmer

La provenance du témoin de calibration, l’extension réelle du rhizome, sa vitesse de progression et la chronologie locale restent à mesurer. La calibration du masque de station demande des données sur la richesse du sol, la perturbation, le pH, l’humidité, la température et les contraintes de maintien du chemin.

## Vues rendues

| Vue | Champ horizontal | Contrôle |
| --- | ---: | --- |
| [01 · Présentation studio](Vues/01-presentation-studio.png) | 1,175 m | **2 816 × 3 400 px**, silhouette entière sur blanc, tous les stades de la touffe et ancrage. |
| [02 · Touffe vue du dessus](Vues/02-touffe-dessus.png) | 0,981 m | Emprise, vides entre les pousses et rotation des feuilles. |
| [03 · Touffe de profil](Vues/03-touffe-profil.png) | 1,157 m | Échelonnement des hauteurs et axes fertiles pendants. |
| [04 · Nœuds opposés](Vues/04-noeuds-opposes.png) | 398 mm | Paires de feuilles successives, stipules et départs axillaires. |
| [05 · Panicules femelles](Vues/05-panicules-femelles.png) | 86,8 mm | Deux panicules du même côté du nœud témoin, filaments et glomérules. |
| [06 · Limbe recto](Vues/06-limbe-recto.png) | 134,7 mm | Denture, base cordée, nervures principales et poils. |
| [07 · Limbe revers](Vues/07-limbe-revers.png) | 132,8 mm | Gamme de poils et nervures en relief au revers du même limbe. |
| [08 · Fleurs femelles en macro](Vues/08-fleurs-femelles-macro.png) | 14,5 mm | Périanthe, petites fleurs ramifiées et stigmates en touffe. |
| [09 · Rhizome et racines](Vues/09-rhizome-ancrage.png) | 1,011 m | Raccord des six tiges, nœuds, racines et radicelles. |

## Crédits des macrophotographies

Notices vérifiées le **1er décembre 2026**. Les trois photographies de la planche sont reproduites proportionnellement dans leur cadrage d’origine.

| Témoin | Stade, provenance et échelle | Source et licence |
| --- | --- | --- |
| Jerome Prohaska, 2007 | Gros plan d’une panicule femelle en floraison. Localité et échelle graphique non indiquées. | [Notice et fichier original](https://commons.wikimedia.org/wiki/File:Urtica_dioica_female.jpg) · [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/) |
| Pancrat, 28 septembre 2008 (EXIF) | Fleurs femelles dont une à stigmate déployé. Mire de **1 mm** dans l’original. Localité non indiquée. | [Notice et fichier original](https://commons.wikimedia.org/wiki/File:Urtica_dioica_fleurs_femelles.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| Flappy Pigeon, 19 septembre 2020 | Macro de nervation et de la marge d’un limbe développé à Gover Valley, St Austell, Cornouailles, Royaume-Uni. Photo sans mire. | [Notice et fichier original](https://commons.wikimedia.org/wiki/File:Stinging_Nettle_Leaf_Detail.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
