# Atlas dendrologique d’Evoria

L’[atlas JSON](../assets/atlas/tree-species.json) contient 68 taxons distribués dans huit groupes de travail. Six fiches documentées couvrent la bibliothèque initiale. Les 62 entrées candidates identifient un taxon et un groupe à explorer, avec un lien de recherche Kew. L’admission au rendu et au biome suit la documentation d’un profil d’espèce et d’un individu de référence. [Catalogue taxonomique Kew](https://powo.science.kew.org/) · [Atlas forestier du JRC](https://forest.jrc.ec.europa.eu/en/european-atlas/atlas-download-page/)

## Bibliothèque initiale

| Taxon et variantes | Hauteur décrite dans la source | Signes à comparer |
|---|---|---|
| `Quercus robur`, adulte et vétéran de berge | Peut atteindre 40 m selon l’UCC | Couronne ouverte, charpentières, lobes et base du limbe, gland pédonculé. Pour le vétéran, choisir cavités et racines observées. |
| `Betula pendula`, adulte | Jusqu’à 30 m dans la fiche UCC | Rameaux pendants, écorce claire exfoliante avec marques foncées et silhouette légère |
| `Pinus sylvestris`, adulte | 23–27 m en moyenne dans la fiche JRC, avec sujets plus hauts | Aiguilles par deux, partie haute du fût rousse, cônes et couronne selon station |
| `Salix alba`, berge | Jusqu’à 30 m dans la fiche JRC | Feuillage étroit pâle, rameaux souples et réaction au site alluvial |
| `Quercus suber`, intact ou régénération | Plage habituelle de 15–20 m dans la fiche EUFORGEN | Plaques épaisses, feuilles coriaces persistantes et état de liège documenté |
| `Olea europaea`, vieux verger | 8–15 m dans la fiche JRC | Tronc court et multiaxe, feuilles vert argenté, histoire de taille, floraison puis olives |

Les tailles ci-dessus gardent leur contexte dans les fiches. Un maximum décrit ne définit pas une hauteur minimale ni la hauteur d’un individu à produire. Les traits racinaires varient avec le sol et la documentation. [Chêne pédonculé, UCC](https://www.ucc.ie/en/tree-explorers/trees/a-z/quercusrobur/) · [Bouleau, UCC](https://www.ucc.ie/en/tree-explorers/trees/a-z/betulapendula/) · [Pin et saule, JRC](https://forest.jrc.ec.europa.eu/en/european-atlas/atlas-download-page/) · [Chêne-liège, EUFORGEN](https://www.euforgen.org/fileadmin/bioversity/publications/pdfs/1323_Cork_oak__Quercus_suber_.pdf) · [Olivier, JRC](https://forest.jrc.ec.europa.eu/media/atlas/Olea_europaea.pdf)

## Parcourir les taxons candidats

| Groupe | Points à documenter avant création |
|---|---|
| Feuillus tempérés | Chênes, hêtres, bouleaux, érables, frênes, ormes, châtaigniers, tilleuls, peupliers, saules, aulnes, charmes, platanes, noyers, merisiers et robiniers. Comparer organes, port, base du tronc et contexte de station. |
| Conifères | Pins, sapins, épicéas, mélèzes, cèdres, cyprès, genévriers, douglas, ifs, séquoias et araucarias. Vérifier axe et cône, groupes d’aiguilles, écailles et persistance selon taxon. |
| Méditerranéens | Olivier, chêne-liège, chêne vert, pin parasol, pin d’Alep, cyprès, figuier, caroubier, arbousier, pistachier, amandier. Vérifier port jeune et mature, contraintes sèches et gestion. |
| Tropicaux et équatoriaux | Kapokier ou fromager, hévéa, acajou, teck, fromager rouge, figuiers, palétuviers, banian et palmiers. Consigner la région exacte. Vérifier contreforts, échasses, racines aériennes, stipe et palmes selon l’espèce. |
| Désertiques et semi-arides | Acacia au sens local, baobab, tamaris, arbre de Josué et autres sujets de climat sec. Le nom « acacia » demande un taxon confirmé. |
| Montagnards et boréaux | Mélèzes, épicéas, pins et bouleaux de stations froides. Documenter port exposé et abrité, neige et substrat. |
| Fruitiers | Pommiers, poiriers, cerisiers, pêchers, pruniers, agrumes, abricotiers, grenadiers et manguiers. Distinguer cultivar, pratiques de taille et calendrier propre au lieu. |
| Formes remarquables | Ginkgo, séquoia géant, eucalyptus multicolore, figuier à racines aériennes, cyprès à genoux, vieux arbres creux. Relier le trait à l’espèce ou à l’histoire de l’individu. |

## Ajouter ou qualifier une fiche

1. Confirme le nom scientifique et les synonymes auprès d’un référentiel comme Kew. Garde un identifiant technique stable. Les taxons d’un groupe ne sont pas tous adaptés à une même carte. Note aire, station, stade et climat du sujet retenu.
2. Pour une fiche `documented`, remplis station, hauteur en mètres et sa qualification, port, branches, racines, écorce, feuillage, reproduction, saisons et organismes associés. Chaque trait décrit ses sources et sa base. `documented` indique un trait documenté dans ce contexte, `site_dependent` une décision conditionnée par la station et `contextual` une possibilité écologique à confirmer sur le support. `unknown` garde un champ à documenter sans valeur inventée.
3. Compare des silhouettes monochromes et des vues de détail à la même distance, avec une coupe de sol. Pour les racines, choisis à partir des observations locales et note les inconnues. Pour les organismes, confirme le support, le biome et la saison dans une source appropriée. Distingue la présence d’un habitat de son occupation.
4. Lance le [validateur de structure](../scripts/validate_tree_atlas.py) et fais l’[audit botanique](tree-quality-audit.md). Le validateur contrôle données, unités, champs et citations internes. La lecture des sources et l’observation établissent la justesse du profil.

```powershell
python .agents/skills/evoria-advanced-tree-ecosystem-engineering/scripts/validate_tree_atlas.py .agents/skills/evoria-advanced-tree-ecosystem-engineering/assets/atlas/tree-species.json
```

[Modèle de données](procedural-tree-generation.md) · [Fiche d’individu](../assets/templates/tree-design-review.md) · [Microhabitats](tree-microhabitats.md)
