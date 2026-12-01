# Écorces, relief et matériaux multicouches

## Lire la famille de surface en mètres

| Famille | Relief et réponse à contrôler |
|---|---|
| Lisse, bandes horizontales ou papyracée | Petites lenticelles, marques et exfoliations. Au gros plan, quelques lèvres minces captent la lumière. |
| Rugueuse, fibreuse ou verticalement striée | Profils allongés, grain orienté et sillons de plusieurs tailles. Éviter des lignes de répétition à hauteur d’œil. |
| Profondément fissurée, écailleuse ou en plaques | Épaisseurs, lèvres, fissures et faces exposées. Les plus grosses cassures modifient la silhouette. |
| Liégeuse ou très épaisse | Plaques irrégulières, creux et texture poreuse, détail macro distinct. [Liège](cork-oak-rendering.md) |
| Exfoliante, multicolore ou partiellement décollée | Zones d’âge et de couleur liées aux plaques, pas à un bruit de teinte isolé. |
| Humide, brûlée ou en décomposition | Réponse par état de tissu, film local, épaisseur et relief de charbon ou de matière dégradée. |

Pour un bouleau du profil retenu, réserve les couches fines aux zones documentées et garde une base d’un autre âge. Sur un platane, compose des fronts de plaques distincts. Pour un vieux sujet olivier, fais converger les fibres vers les torsions et cavités. Pour pins et eucalyptus, pars d’une référence exacte de l’essence et de l’âge. Pour un cerisier qui les montre, calibre les lenticelles horizontales en vue rapprochée.

## Préparer les canaux et les couches

1. Calibre la structure à trois échelles. La grosse géométrie suit le fût et les bords de plaques. Le relief intermédiaire se bake en height/normal ou parallax bordé. La microstructure vient d’une Detail Normal ou d’un matériau partagé. Teste près du collet, en lumière rasante et sur un plan mobile.
2. Prépare les cartes selon le [standard commun de production des assets naturels](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#préparer-les-matériaux-et-leurs-réponses). Pour l’écorce et le bois, garde la réponse diélectrique et des matériaux distincts aux cicatrices lorsque le tissu exposé le justifie. Contrôle l’AO seule près du collet avant d’associer la lumière de scène.
3. Combine base, bois apparent, mousse, lichen, humidité, neige, glace, poussière, terre et résine avec masques selon relief et milieu. Peins les limites de décollement et de rupture. Donne des priorités lorsque plusieurs couches se recouvrent et réserve la géométrie superposée aux formes qui en ont besoin.
4. Choisis texels/m d’après cadrage, étendue UV et mips. Une dalle de 2048 px répétée sur 2 m fournit 1024 texels/m sur son axe. Compare 1K, 2K, 4K et 8K en fonction du détail réellement observable. Utilise détails partagés, atlas, streaming et retouches locales. Compare mémoire et répétition à plusieurs distances.

[Matériaux d’Evoria](../../evoria-shaderlab-materials/SKILL.md) · [Photogrammétrie](tree-photogrammetry.md) · [Audit de l’écorce](tree-quality-audit.md)
