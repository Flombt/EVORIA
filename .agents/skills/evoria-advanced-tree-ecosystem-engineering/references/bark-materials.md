# Écorces, relief et matériaux multicouches

Appliquer le [standard du tronc, de l’écorce et des appuis](workflows/trunk-bark-standard.md) et le [standard commun de production des assets naturels](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#préparer-les-matériaux-et-leurs-réponses).

## Lire la famille de surface en mètres

| Famille | Relief et réponse à contrôler |
|---|---|
| Lisse | Courbure douce, faible amplitude, rides et bourrelets locaux. Le grain fin suit le tissu. |
| Fibreuse ou striée | Fibres orientées et sillons de plusieurs tailles, avec inflexions aux nœuds. |
| Profondément fissurée | Parois, bifurcations et interruptions. Les creux dominants modifient ombre et profil. |
| Écailleuse ou fragmentée | Plaques inégales avec recouvrement, épaisseur et bords d’effritement aux endroits visibles. |
| Liégeuse | Masses volumétriques, crevasses, lèvres et pores à leur propre échelle. [Liège](cork-oak-rendering.md) |
| Exfoliante, papyracée ou stratifiée | Lèvres minces avec attaches, transitions de tissu sous les couches soulevées et zones d’âge visibles. |
| Humide, brûlée ou en décomposition | Réponse par état de tissu, film local, épaisseur et relief de charbon ou de matière dégradée. |

## Adapter la recette au taxon et au stade

| Fiche | Trait à traduire en volume ou en matériau |
|---|---|
| [Chêne pédonculé](catalog/01-feuillus-temperes/quercus-robur/README.md) | Pour un vétéran, sillons porteurs irréguliers, renflements et transitions de tissus aux insertions. Une cavité appartient à l’individu documenté. |
| [Hêtre commun](catalog/01-feuillus-temperes/fagus-sylvatica/README.md) | Surface argentée généralement lisse, faible relief, plis, cicatrices elliptiques et bourrelets ponctuels observés aux fourches. |
| [Bouleau verruqueux](catalog/01-feuillus-temperes/betula-pendula/README.md) | Fût argenté à lenticelles fines, sombres et transversales. Distinguer ces marques des grandes cicatrices d’insertion. Graduer les fissures sombres du pied mature et sculpter les pelures papyracées localement. Vérifier les verrucosités des jeunes rameaux. |
| [Chêne-liège](catalog/04-mediterraneens/quercus-suber/README.md) | Liège épais en plaques avec parois et crevasses en volume. La récolte relève d’un état documenté propre à la variante. |
| [Pin sylvestre](catalog/03-coniferes-montagnards/pinus-sylvestris/README.md) | Fissuration gris-brun au pied adulte et passage à des écailles plus rousses en haut. Échantillonner plusieurs hauteurs. |
| [Sapin pectiné](catalog/03-coniferes-montagnards/abies-alba/README.md) | Jeune écorce grise et relativement lisse, cloques résinifères quand observées, évolution vers fissures et écailles avec l’âge. |
| [Épicéa commun](catalog/03-coniferes-montagnards/picea-abies/README.md) | Écailles brunâtres d’étendue et de décollement adaptés au stade. Examiner leurs tailles et leur distribution sur des photos de même âge. |
| [Mélèze d’Europe](catalog/03-coniferes-montagnards/larix-decidua/README.md) | Plaques et crevasses du brun-gris adulte, teintes internes rougeâtres par endroits et bois jeune plus lisse. |

Sur un vieux sujet olivier, fais converger les fibres vers les torsions et cavités. Pour le châtaignier dont la fiche montre des sillons spiralés, règle leur torsion autour du fût puis varie largeur et espacement. Pour les écorces à plaques ou à lenticelles, prends les références du taxon et du stade comme guide de répartition par zone. Les matériaux génériques et dalles de détail sont des outils de production. Les rythmes, profils et transitions de tissus restent propres à l’espèce.

## Préparer les canaux et les couches

| Donnée | Contrat de surface ligneuse |
|---|---|
| Base Color | Pigmentation sRGB du tissu et de ses marques intrinsèques. Isoler la couleur seule, le blanc argenté restant lisible sous diffuse. Les ombres, reflets directionnels et la lumière ambiante sont produits par la scène. |
| Normales et détail | Base tangent-space cohérente au bake et à l’import. Ajouter fibre et pore en détail à échelle métrique, avec force et filtrage adaptés. Inspecter le mélange aux coutures et les mips. |
| Hauteur et déplacement | Carte linéaire avec niveau neutre, échelle et sens consignés. Mesurer le relief quand l’échelle de référence ou le maillage le permet. Pour lèvres, creux et ruptures lisibles, mailler ou déplacer réellement. |
| Rugosité et AO | Écorce et bois diélectriques à metallic nul. Rugosité en donnée propre et AO de micro-occlusion séparée de la couleur. En HDRP/Lit, pack R metallic, G AO, B détail, A smoothness. Appliquer `1 − roughness` si la rugosité source est perceptuelle et complémentaire. |
| Masques | Identifier cavité et bois apparent distinctement de l’AO, plus humidité, mousse, lichen, altération, exposition au givre et à la neige selon le scénario. Renseigner leur canal, unité ou remappage et le repli. |

Assembler écorce, sous-couche et bois apparent selon la rupture observée. Affecter à la mousse et au lichen leurs supports et leur propre matière. Choisir la composition des recouvrements et tester l’humidité puis le dépôt sur chaque support concerné. Dans les vues proches, les mousses en touffes et les thalles dont le contour se détache peuvent recevoir une petite géométrie. Pour les croûtes minces, utiliser matière et relief faible.

Choisir texels/m d’après le cadrage, l’étendue UV et les mips. Une dalle de 2048 px répétée sur 2 m fournit 1024 texels/m sur son axe avant déformation UV. Comparer les résolutions utiles, notamment 2K et 4K lorsqu’elles sont candidates, à géométrie et lumière constantes. Réserver 8K à un gain observé et un coût mesuré. Employer dalles partagées, masque d’individu, détail procédural ou texture de détail et retouche locale. Enjeu distinct de la résolution, vérifier le changement d’échelle du motif aux fourches et sa répétition sur un tour de fût.

[Matériaux d’Evoria](../../evoria-shaderlab-materials/SKILL.md) · [Photogrammétrie](tree-photogrammetry.md) · [Audit de l’écorce](tree-quality-audit.md)
