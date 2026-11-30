# Prêle des bois d’EVORIA

*Equisetum sylvaticum* L. · Equisetaceae · `flora-equisetum-sylvaticum` · 30 novembre 2026

- [Fiche du catalogue](../../../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/01-ferns-horsetails/flora-equisetum-sylvaticum.md)
- [Planche botanique](FLORA_WOOD_HORSETAIL_BLOCKOUT_01_Planche.pdf)
- [Source Blender éditable](../../../ArtSource/Vegetation/Horsetails/Equisetum/sylvaticum/FLORA_WOOD_HORSETAIL_BLOCKOUT_01.blend)
- [Script de construction et de contrôle](../../../Tools/Blender/Vegetation/build_wood_horsetail_blockout.py)

## Traits vérifiés

- **Stades et échelle.** Flora Helvetica décrit des tiges fertiles de 20 à 50 cm, de 2 à 5 mm de diamètre, avec 10 à 18 côtes. L’axe est d’abord brun pâle et sans rameaux. Il persiste, verdit et produit des verticilles après émission des spores. Les tiges stériles atteignent habituellement 20 à 50 cm, parfois 80 cm. La fenêtre indicative suisse de sporulation est avril–mai. [Info Flora / Flora Helvetica](https://www.infoflora.ch/fr/flore/equisetum-sylvaticum.html) · [Flora of North America](https://efloras.org/florataxon.aspx?flora_id=1&taxon_id=233500626)
- **Gaines et rameaux.** Les gaines portent 3 à 6 lobes formés de dents soudées. Les rameaux grêles, arqués et retombants se ramifient à un ou deux niveaux successifs. Le strobile apical flétrit après émission des spores. Une description nord-américaine rapporte des strobiles de 15 à 30 mm et leur caducité. [Info Flora](https://www.infoflora.ch/fr/flore/equisetum-sylvaticum.html) · [Northern Ontario Flora](https://www.northernontarioflora.ca/?id=1000485&m=H1) · [Field Museum / SERNEC](https://sernecportal.org/portal/taxa/index.php?clid=2541&taxauthid=1&tid=82599)
- **Support.** À l’échelle des prêles, le rhizome sombre, ramifié et noueux porte des racines aux nœuds. Kew confirme le port rhizomateux de l’espèce. [World Flora Online / Flora of China](https://www.worldfloraonline.org/taxon/wfo-7000000217) · [Kew / POWO](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:303325-2)
- **Comparaison avec la grande prêle.** Le diagnostic illustré repose sur le port retombant et les ramifications des verticilles de la prêle des bois. Chez *E. telmateia*, l’axe stérile ivoire porte de nombreux rameaux typiquement simples, et l’axe fertile dépérit après la sporulation. Les deux macros de Stefan.lefnaer montrent aussi la différence des gaines et portent chacune leur propre barre de 10 mm. [Info Flora, *E. telmateia*](https://www.infoflora.ch/fr/flore/equisetum-telmateia.html) · [Watson et Dallwitz](https://www.delta-intkey.com/britht/www/telmatei.htm)
- **Identité.** Le rang espèce, le nom accepté et la famille concordent entre le catalogue, GBIF et Kew. [GBIF 2687929](https://api.gbif.org/v1/species/2687929) · [Kew / POWO](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:303325-2)

## Choix de modélisation

La scène utilise le mètre, l’axe Z vertical et un pivot de colonie à l’émergence de S01 sur le sol (`0, 0, 0`). Les trois autres émergences sont aussi à `Z = 0`. Le rhizome relie les quatre axes. Les raccords souterrains sont situés à 9,7–13,2 cm de profondeur dans la coupe de lecture. Cette coupe utilise un sol en retrait, aligné sur le même niveau que le sol de la scène humide.

Chaque axe aérien est une courbe Bézier à 14 côtes avec un contrôle `Joint` par nœud. La gaine et les sous-arbres verticillés suivent ce contrôle. Les attaches secondaires pilotent leurs points sur les courbes primaires. Les secondaires ont des flèches et des azimuts variables. Certaines portent une ramification de troisième ordre. Les deux poses fertiles ont des nœuds homologues et la même origine locale à l’émergence. Leur décalage horizontal facilite la lecture de profil. La pose tardive conserve un strobile flétri de 11 mm comme instant transitoire.

| Axe | Hauteur mesurée au-dessus du sol | Diamètre basal de construction | Entre-nœuds | Verticilles de rameaux |
|---|---:|---:|---:|---:|
| F01A, fertile initial | 33,3 cm | 4,15 mm | 8 | 0 |
| F01B, fertile reverdi | 37,4 cm | 4,38 mm | 8 | 5 |
| S01, stérile adulte | 46,3 cm | 4,17 mm | 13 | 11 |
| S02, stérile adulte | 35,5 cm | 3,25 mm | 13 | 11 |
| S03, stérile adulte | 40,3 cm | 3,75 mm | 13 | 11 |
| S04, stérile adulte | 26,6 cm | 2,80 mm | 13 | 11 |

L’emprise des tiges de la colonie est de 75,9 × 56,8 cm. Les nombres de rameaux, la distribution des entre-nœuds, les profondeurs et les profils de courbure sont des réglages du blockout.

## Données à confirmer

Relever sur un témoin de station la provenance, l’étendue et la profondeur du rhizome, ainsi que le diamètre et l’entraxe des nœuds à plusieurs étages. Mesurer les longueurs, angles et nombres de rameaux par ordre. Relever la date de sporulation et l’intervalle jusqu’à la chute du strobile. Calibrer sur place l’humidité du support, le pH, le substrat et la température. La section externe est représentée dans le blockout. Les canaux internes et les cotes de coupe anatomique restent à étudier sur un témoin.

## Vues rendues

Les vues de colonie humide et de témoin plus sec documentent les essais d’habitat de cette étude. Pour cadrer une nouvelle étude en studio, prendre la fougère mâle comme référence. [Rendu sur fond blanc](./media/FLORA_MALE_FERN_BLOCKOUT_01_Crown.png)

| Vue | Contrôle |
|---|---|
| [01 · Colonie humide](media/FLORA_WOOD_HORSETAIL_BLOCKOUT_01/01-colonie-humide.png) · [02 · Témoin plus sec](media/FLORA_WOOD_HORSETAIL_BLOCKOUT_01/02-colonie-temoin-sec.png) | Caméra et lumière communes. Quatre silhouettes et points d’émergence visibles sur la litière. |
| [03 · Deux états de l’axe fertile](media/FLORA_WOOD_HORSETAIL_BLOCKOUT_01/03-axe-fertile.png) | Champ horizontal de 60,9 cm, mire de 10 cm. Entre-nœuds de 15,8 à 51,2 mm pour F01A et de 18,4 à 60,1 mm pour F01B, mesurés entre centres de nœuds. |
| [04 · Verticille de profil](media/FLORA_WOOD_HORSETAIL_BLOCKOUT_01/04-verticille-profil.png) · [05 · Même verticille vu de dessus](media/FLORA_WOOD_HORSETAIL_BLOCKOUT_01/05-verticille-dessus.png) | S01.N07 dans sa pose sur l’axe, avec 11 primaires, 88 secondaires et 22 ramifications de troisième ordre. Champs de 43,0 et 53,5 cm. Mire de 5 cm sur chaque vue. |
| [06 · Rameaux secondaires de profil](media/FLORA_WOOD_HORSETAIL_BLOCKOUT_01/06-rameaux-secondaires.png) | Sous-arbre R03 du verticille S01.N07, isolé. Champ horizontal de 19,7 cm et mire de 1 cm. |
| [07 · Coupe de l’ancrage](media/FLORA_WOOD_HORSETAIL_BLOCKOUT_01/07-rhizome-coupe.png) | Rhizome, racines et jonctions des quatre tiges. Champ horizontal de 77,1 cm et mire de 10 cm. |

## Contrôles exécutés

La source livrée a été rouverte depuis `ArtSource` dans Blender **5.2.1 LTS** sous Windows. Les sept images sont des rendus Cycles de cette source rouverte à 40 échantillons maximum, avec débruitage et seed `423008`.

| Essai | Résultat |
|---|---|
| Unités et dépendances | Cinq scènes en métrique à 1,0. Pivot de colonie à l’origine. Deux cartes du sol incorporées et aucune bibliothèque liée. |
| FL-04, organes | Six tiges mesurées sur la géométrie évaluée. Gaines de 3 à 5 lobes. Strobiles attachés au nœud terminal des deux poses fertiles. Strobile précoce de 24 mm et reste flétri de 11 mm. |
| FL-04, attaches et courbures | Raccords de courbes mesurés sous chacun des six axes avec un écart inférieur à 0,1 µm à la jonction. Les 465 primaires partent à l’intérieur de leur axe porteur. Les 3 096 secondaires et les 344 rameaux de troisième ordre rejoignent leurs attaches. Les pointes secondaires descendent de 1,2 à 55,2 mm en Z entre insertion et extrémité. |
| FL-04, cadrage | Le verticille entier entre dans les deux cadrages. Sa géométrie reste à au moins 10,0 % des bords du profil et à 4,5 % des bords de la vue haute. Les cinq mires ont été vérifiées en projection. |
| Édition après réouverture | Déplacement de 20,1 mm du nœud S01.N07 et de 4,2 mm d’une attache sur R03. Les courbes évaluées suivent les contrôles avec une erreur inférieure à 0,001 mm. Gaines et sous-arbres suivent leurs parents. Les contrôles ont été remis à la pose initiale. |
| Humidité forestière stable | Indice de surface 0,72 maintenu aux images 1, 60 et 120. Déplacement des pivots mesuré à 0 m. Rugosité de la tige 0,354 et rugosité du sol 0,686. Le témoin à 0,16 donne respectivement 0,522 et 0,899 sous la même lumière. L’indice est une entrée de shader normalisée. |

Pour retoucher la colonie, sélectionner `Forest soil / Colony pivot` pour le déplacement d’ensemble et les objets `Joint`, `Ray` ou `Secondary socket` pour la pose des organes. La scène `03 Diagnostic whorl` réutilise le verticille de la colonie et `04 Diagnostic branch` réutilise précisément son rameau R03. Le texte Blender `EVORIA - Study notes` rappelle les repères et l’entrée `wetness` de l’objet `Forest moisture`.

Depuis la racine du dépôt, rejouer la réouverture, l’audit JSON et les rendus avec cette commande.

```powershell
blender --background ArtSource/Vegetation/Horsetails/Equisetum/sylvaticum/FLORA_WOOD_HORSETAIL_BLOCKOUT_01.blend --python-exit-code 1 --python Tools/Blender/Vegetation/build_wood_horsetail_blockout.py -- --reopened --audit --render --output Sorties/prele-des-bois-revue
```

Les deux cartes du sol requises pour reconstruire cette étude sont fournies avec [le dossier Textures du générateur](../../../Tools/Blender/Vegetation/Textures/). Les crédits figurent au bas du dossier.

## Crédits de la planche

Notices vérifiées le 30 novembre 2026. Les images d’observation sont reproduites par mise à l’échelle, avec leurs mires d’origine lorsqu’elles existent. Les photographies et l’illustration conservent leurs droits propres.

| Observation | Auteur, date et provenance | Droits et notice |
|---|---|---|
| Strobiles sur tiges brun pâle et débuts de ramification | Nefronus, 30 avril 2020, Tchéquie. Photo sans mire. | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [Notice du fichier](https://commons.wikimedia.org/wiki/File:Equisetum_sylvaticum_fertile_stem.jpg) |
| Axe ramifié et strobile, fig. 91 | Nathaniel Lord Britton et Addison Brown, *An Illustrated Flora*, 2ᵉ éd., 1913. Le repère 2/3 appartient au tirage historique. | [Domaine public, BHL](https://www.biodiversitylibrary.org/item/26377) · [Notice du fichier](https://commons.wikimedia.org/wiki/File:BB-0091_Equisetum_sylvaticum.png) |
| Nœud ramifié d’*E. sylvaticum* | Stefan.lefnaer, 16 août 2017, Riebeis, Basse-Autriche. Mire de 10 mm. | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [Notice du fichier](https://commons.wikimedia.org/wiki/File:Equisetum_sylvaticum_sl14.jpg) |
| Nœud ramifié d’*E. telmateia* subsp. *telmateia* | Stefan.lefnaer, 5 août 2017, Kreuttal, Basse-Autriche. Mire de 10 mm. | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · [Notice du fichier](https://commons.wikimedia.org/?curid=64324274) |
| Port forestier vu de dessus | Robert Flogaus-Faust, 31 mai 2021, près de Dreieich-Offenthal, Allemagne. Photo sans mire. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Notice du fichier](https://commons.wikimedia.org/wiki/File:Equisetum_sylvaticum_RF.jpg) |
| Sol de laboratoire, couleur et normale | eye-candy.xyz / Poly Haven. Cartes Mud Forest déjà inscrites au registre d’EVORIA, incorporées à la source Blender. | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [Notice de la texture](https://polyhaven.com/a/mud_forest) |
