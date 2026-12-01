# WAT-047 — Cascade basse sur seuil

Au 1er décembre 2026, le lot est au statut **VisualReview**. Banc métrique réutilisable en Blender et Unity. Les résultats s’appliquent aux deux profils et aux témoins décrits ci-dessous.

[Source Blender](../../../../ArtSource/Waterways/WAT-047/WAT-047.blend) · [Studio](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-studio.png) · [Contexte naturel](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-contexte.png) · [Côté fixe](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-cote-fixe.png) · [Dessus](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-dessus.png) · [Rasant](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-rasant.png) · [Étiage](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-etiage.png)

[Vitesse réelle, 18 s, 1080p](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-vitesse-reelle.mp4) · [Ralenti ×4, 4 s](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-ralenti-4x.mp4) · [Prefab Unity](../../../../Assets/_Project/Environment/Waterways/Waterfalls/WAT-047/WAT-047.prefab) · [Scène Unity](../../../../Assets/_Project/Environment/Waterways/Waterfalls/WAT-047/Validation/WAT-047-Laboratory.unity) · [Reproduction](../../../../ArtSource/Waterways/WAT-047/REPRODUCTION.md)

## Banc hydraulique et supports

| Grandeur | Nominal | Étiage |
| --- | ---: | ---: |
| Chute libre lèvre–bassin | 0,500 m | 0,495 m |
| Cotes IN / lèvre / OUT | +0,115 / 0,000 / −0,500 m | +0,060 / −0,030 / −0,525 m |
| Largeur aux ports / à la lèvre | 0,60 / 0,60 m | 0,46 / 0,43 m |
| Débit permanent imposé IN et OUT | 0,060 m³/s | 0,018 m³/s |
| Vitesse moyenne à IN / lèvre / OUT | 0,500 / 1,550 / 0,500 m/s | 0,270 / 1,220 / 0,224 m/s |
| Emprise mouillée réceptrice | 0,95665 m² | 0,73343 m² |
| Volume prismatique à la cote d’essai | 0,191 m³ | 0,128 m³ |
| Position d’impact sur l’axe aval | 0,895 m | 0,788 m |
| Épaisseur normale à la lèvre → au pied | 64,5 → 28,6 mm | 34,3 → 12,5 mm |
| Vol calculé lèvre → pied | 319,28 ms | 317,68 ms |
| Vol observé sur le traceur à 120 Hz | 325 ms | 325 ms |
| Écume observable après le pied | 42 ms | 42 ms |

La lèvre est à Z = 0,40 m, sur le témoin rocheux. OUT se trouve à Z = 1,80 m. La lame transporte le flux au-dessus de l’intervalle entre la lèvre et le pied. Seuls IN et OUT proposent un raccord. Les volumes de bassin reposent sur une section prismatique simplifiée entre le fond Y = −0,700 m et la cote d’eau. Le scénario impose Q par profil en régime stationnaire. La largeur et les sommets de la surface sont mesurés. Q et le volume de stockage sont des calculs de banc.

Le contexte utilise les témoins originaux `LAB_GEO143`, `LAB_APPROACH`, `LAB_POOL` et `LAB_OUT`. Leur syntaxe référence les interfaces GEO-143, WAT-014 et WAT-062, dont les assets restent au statut Planned. La roche, les rives et les végétaux génériques sont des témoins de scène. Le prefab porte l’eau et ses contrôles. Les supports se choisissent au placement. Les références documentaires et droits sont consignés avec la source. [Calage préalable](CALAGE.md) · [Provenance](../../../../ArtSource/Waterways/WAT-047/References/PROVENANCE.md)

## Source éditable et modèle de jeu

Blender 5.2.1, métrique à facteur 1, pivot à X = Y = Z = 0 et axe +Y vers l’aval. La source a été fermée puis rouverte en processus distinct. La première scène et la caméra studio trois quarts sont actives. Les deux autres scènes montrent le contexte et l’étiage. La lame est fermée, de topologie fixe, avec face supérieure, face inférieure, tranches, UV et attribut d’épaisseur. Elle contient 6 890 sommets, 6 888 quads et 12 clés de forme dans chaque régime. Le toit de la lame est mesuré sans écart supérieur à 2,21 mm sur les six images et cinq sections de contrôle. Les écarts d’épaisseur restent sous 0,001 mm à ces sections.

Le jeu reconstruit les surfaces et le mouvement à partir du profil SI. HDRP/Lit utilise une carte d’épaisseur normalisée par régime, l’indice 1,333 et un réglage d’absorption. Les deux maillages de jeu conservent le même arc. L’écume et les billboards de gouttes et de brume sont locaux et partagent l’horloge d’impact. Le backend choisi est un VFX de maillages piloté en C#. Le profil de qualité est évalué avec ce backend. La voie Visual Effect Graph est `NotTested`. La fragmentation intégrale n’était pas un observable discriminant du gabarit à lame cohérente. FLIP/APIC est `NotTested`.

[Audit Blender](Preuves/Blender/blender-audit.json) · [Inventaire](Preuves/inventaire-export.json) · [Courbes](Preuves/courbes-impact.png) · [Coupe cotée](Preuves/coupe-cotee.png)

## T21 — Raccord et cotes

**Pass sur les témoins**. Les deux régimes sont contrôlés aux extrémités des meshes dans Blender et le Player. Les contrôles portent sur les cotes d’eau, fonds, largeurs, classes, sens et débits calculés. Dans le Player, les 31 sommets de chaque coupe témoin importée donnent 0,600 m de largeur et un écart de cote inférieur à 0,001 mm au nominal. Les coupes locales des deux régimes satisfont les tolérances du calage. Le premier traceur sort à 3,375 s au nominal et à 7,125 s en étiage. La liaison avec les trois modules futurs est `NotTested`. [Raccords mesurés](Preuves/HDRP/player-context.txt) · [Chronométrage nominal](Preuves/Blender/blender-timeline-nominal.csv) · [Chronométrage étiage](Preuves/Blender/blender-timeline-etiage.csv)

## T34 — Advection en plan fixe

**Pass**. La première moitié de la prise à vitesse réelle montre trois traceurs qui passent dans le cadre fixe par l’approche, la lèvre, le vol et le bassin. Les traces proviennent des transformations animées réellement lues à 120 Hz après réouverture et sont confrontées aux images à 30 i/s. Le premier traceur passe IN à 0,158 s, la lèvre à 0,550 s et OUT à 3,375 s au nominal. [Coordonnées](Preuves/Blender/blender-timeline-nominal.csv) · [Courbes](Preuves/courbes-impact.png) · [Clip](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-vitesse-reelle.mp4)

## T36 — Vol, profil et écume

**Pass pour la lame cohérente**. Impact à 0,875 s, émission d’écume à 0,917 s et écart maximal au calcul de 7,4 ms pour les événements des deux régimes sur une tolérance de 34 ms. La coupe montre l’épaisseur jusqu’à l’intersection avec le bassin. Les 120 images du ralenti échantillonnent la source toutes les 8,33 ms. La branche fragmentée est `NotTested`. La plage 0,25–0,75 m a été étudiée par calcul de sensibilité, avec deux hauteurs contrôlées dans la source. [Sensibilité](Preuves/sensibilite.csv) · [Coupe cotée](Preuves/coupe-cotee.png) · [Ralenti](../../../../ArtSource/Waterways/WAT-047/Previews/WAT-047-ralenti-4x.mp4)

## T39 — Plateau, exposition et export

**Pass**. Grande principale, remplissage plus faible et contre-jour. Le plan blanc mat est sous la base. Carte diffuse linéaire à 18 %, exposition AgX à +0,35, médiane du gris délivré (197, 197, 197) et du blanc de comparaison (243, 243, 243). La caméra d’ouverture montre l’ensemble de la station et l’ombre de contact. L’inventaire du prefab contient l’approche, la lame, l’exutoire, les quatre repères et les effets. Le plateau, les caméras, les lumières, les repères visuels et les témoins FBX appartiennent au laboratoire. [Carte grise](Preuves/Blender/gris.png) · [Mesures](Preuves/mesures.json) · [Inventaire](Preuves/inventaire-export.json)

## T40 — Reflet du soleil

**Pass dans Blender**. Même pause à l’image 32. Le centre de la variation de luminance de la strate réfléchie se déplace de 279 px vers la gauche entre les deux orientations du soleil à caméra fixe. Avec le deuxième angle lumineux conservé, déplacer la caméra décale le centre de 93 px vers le haut. Les comparaisons utilisent des prises ambiantes avec soleil coupé à chaque position. La fenêtre de recherche part de la géométrie spéculaire du bassin et le shader conserve son relief. [Jour A](Preuves/Blender/jour-a.png) · [Jour B](Preuves/Blender/jour-b.png) · [Caméra B](Preuves/Blender/jour-c.png) · [Mesures et projections](Preuves/mesures.json)

## T41 — Soleil éteint et lune indépendante

**Pass dans Blender**. Même cadrage, même image 32 et exposition +0,35. Soleil seul sur la prise jour, soleil éteint et source lune activée dans la prise nocturne. Le 95e centile de luminance linéarisée d’affichage dans la zone réfléchie descend de 0,941 à 0,021. Le reflet nocturne reste faible sur la lame sous la source lunaire. [Jour](Preuves/Blender/jour-a.png) · [Nuit](Preuves/Blender/nuit.png) · [Paramètres](Preuves/mesures.json)

## T45 — Réflexion hors écran

**Pass sur la transition du banc**. Caméra en translation latérale de 0,234 m et inclinaison progressive. Le bloc orange sort intégralement à l’image 15, avec la projection de son image miroir encore dans le bassin cadré. La sonde HDRP reste active dans toutes les poses. Le SSR apporte jusqu’à 13 niveaux supplémentaires dans le différentiel rouge–vert (sRGB 8 bits) avant la sortie. À la dernière pose avec le bloc partiellement visible, le 95e centile de l’écart absolu de luminance linéarisée entre rendu SSR + sonde et sonde seule vaut 0,0000 dans la zone mesurée. Il vaut 0,0000 après la sortie. Le repli à la sonde est continu dans ce dispositif. Le coût différentiel isolé SSR/sonde est `NotTested`. Dans le clip, SSR + sonde est à gauche et sonde seule à droite. [Clip comparatif](Preuves/HDRP/t45-comparatif.mp4) · [Mesures](Preuves/t45-mesures.json) · [Poses SSR](Preuves/HDRP/t45-ssr.csv) · [Poses repli](Preuves/HDRP/t45-repli.csv)

## T61 — Couches VFX et profil du Player

**Pass pour le détail et le temps de trame mesuré**. Windows Player de développement, Unity 6000.2.13f1, HDRP 17.2.0, D3D12 sans DXR, profil Ultra du laboratoire, RTX 5070 Ti Laptop, cible 2560 × 1440, synchronisation verticale désactivée. Six vues, trois combinaisons de couches et 80 trames mesurées après échauffement par combinaison. À 4,02 m, pic de 36 gouttes et 9 quads de brume. La brume décroît entre 4 et 5,5 m. Les gouttes décroissent entre 9 et 12 m. À 18 m la lame passe de 3 296 à 880 triangles. Le pied et l’arc restent visibles. Le test juxtaposant une cascade à 3,63 m et trois lointaines conserve ces budgets.

| Cas complet | Temps de trame P50 / P95 | Main CPU P95 | Soumission + attente de lecture P95 | Triangles dessinés au pic |
| --- | ---: | ---: | ---: | ---: |
| Une cascade proche | 7,25 / 10,40 ms | 10,14 ms | 8,94 ms | 12 982 |
| Une proche et trois lointaines | 8,56 / 13,65 ms | 13,64 ms | 10,55 ms | 33 502 |

**Blocked pour les temps GPU et thread de rendu isolés.** Unity retourne zéro pour ces compteurs dans la capture HDRP hors écran, y compris via le sampler de caméra. La colonne soumission + attente correspond à une mesure synchrone avec lecture GPU. Elle inclut la soumission CPU et la synchronisation du pilote. [Brut Player](Preuves/HDRP/t61-player.csv) · [Courbes et distances](Preuves/detail-distance.png) · [Proche](Preuves/HDRP/t61-0.png) · [Ensemble](Preuves/HDRP/t61-5.png)

## Périmètre de validation

Les deux profils de la source, le métrage, l’animation et le composant du banc sont prêts pour une revue dans ce périmètre. L’admission de la cascade dans la Vallée, la compatibilité avec les trois voisins de production, le HDRP 17.6 et les débits de terrain restent `NotTested`. Le projet isolé utilise le lock HDRP 17.2.0 avec Unity 6000.2.13f1. L’exécution identifie le pipeline de labo et conserve intégralement les réglages partagés d’EVORIA. [Rapport des versions et du profil](Preuves/HDRP/player-context.txt)
