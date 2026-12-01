# Angélique des bois — Contrôles de la planche et de la source

*Angelica sylvestris* L. · Apiaceae · `flora-angelica-sylvestris` · catégorie 07, entrée 096<br>
Étude EVORIA du **30 novembre 2026** · [Planche botanique](Planche_Angelique_des_bois.pdf) · [Source Blender](FLORA_ANGELICA_SYLVESTRIS_BLOCKOUT_01.blend)

## Références et échelle documentées

- GBIF confirme le rang d’espèce, le nom accepté et la famille. Flora Helvetica donne **0,50 à 1,50 m** de hauteur usuelle, jusqu’à **2 m**, un limbe pouvant atteindre **60 cm**, des divisions ultimes de **3 à 8 cm**, **20 à 40 rayons** primaires et un fruit de **4 à 6 mm**. **Juillet à septembre** est le repère de floraison du portrait suisse. [GBIF 5371818](https://api.gbif.org/v1/species/5371818) · [Info Flora / Flora Helvetica](https://www.infoflora.ch/fr/flore/angelica-sylvestris.html)
- La tige souvent rougeâtre et creuse, les feuilles à divisions dentées, les grosses gaines, les ombelles bombées à rayons duveteux et le fruit comprimé à ailes latérales ont guidé la construction. Le fruit se compose de deux méricarpes portant chacun deux ailes. [Info Flora](https://www.infoflora.ch/fr/flore/angelica-sylvestris.html) · [CNPF, fiche de l’Angélique sauvage, p. 41](https://bourgognefranchecomte.cnpf.fr/sites/socle/files/cnpf-old/plantes_forestieres_2001.pdf#page=43)
- Une photographie légendée de jeunes feuilles donne un repère végétatif daté du **8 mai 2012**, avec la taille et l’âge du pied à préciser. Elle est citée dans la planche. [Wild Food Plants, photographie de jeunes feuilles](https://wildfood.torrens.org/plants/A/Angelica/index.cgi?show=sylvestris_B.jpeg)

| Photographie reproduite | Stade, provenance et échelle | Source et licence |
| --- | --- | --- |
| A · Christian Fischer, 26 juillet 2011 | Port fleuri, nord-est de la Basse-Saxe, Allemagne. Sans mire. | [Notice](https://commons.wikimedia.org/wiki/File:AngelicaSylvestris.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) |
| B · Stefan.lefnaer, 26 août 2018 | Fruit vert de la sous-espèce nominale, Rohrwald, Basse-Autriche, vers 270 m. Macro avec **mire originale de 5 mm**. Les bandes claires de part et d’autre du corps du fruit montrent ses ailes. | [Notice](https://commons.wikimedia.org/wiki/File:Angelica_sylvestris_subsp._sylvestris_sl8.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| C · Krzysztof Ziarnek, Kenraiz, 22 septembre 2025 | Ombelle fructifère, à l’ouest de Pogorzelica, nord-ouest de la Pologne. Sans mire. | [Notice](https://commons.wikimedia.org/wiki/File:Angelica_sylvestris_kz05.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

Notices et licences consultées le 30 novembre 2026. Reproduction proportionnelle des photographies et conservation de leur cadrage. Les barres de la première page sont calculées à partir des caméras orthographiques du modèle.

## Choix de modélisation

Trois scènes montrent une jeune phase feuillée et deux états d’une même architecture adulte. La tige adulte porte une ombelle terminale et cinq latérales. La fructification est placée sur les axes O01 et O03, avec des teintes olive à paille. Les autres axes représentent une floraison finissante. La forme et la profondeur des racines, la grandeur du jeune pied, les espacements et la palette sont des choix d’étude. Les cotes ci-dessous sont mesurées sur les maillages évalués.

| Scène | Hauteur au-dessus du support | Point bas des racines | Feuilles | Seed | Triangles évalués |
| --- | ---: | ---: | ---: | ---: | ---: |
| Jeune feuillé | 0,348 m | -0,107 m | 6 | 9617 | 168 828 |
| Floraison | 1,404 m | -0,149 m | 10 | 9621 | 2 025 709 |
| Fructification partielle | 1,406 m | -0,149 m | 10 | 9621 | 3 269 728 |

## Réouverture de la source Blender

Contrôle exécuté sur le fichier livré, rouvert avec **Blender 5.2.1 LTS** (`9e2066aef7ef`). Les trois scènes sont en métrique à l’échelle 1 avec Z vertical.

- **Ancrage.** `COLLET` se trouve à **(0, 0, 0) m** dans chaque scène. La souche traverse le niveau de pose. La tige pénètre dans le volume de la souche et toutes les géométries du sujet descendent du collet. L’essai de translation du collet a entraîné la souche, la tige et l’organe témoin. La pose initiale est enregistrée.
- **Ombelle composée.** Chaque ombelle converge au nœud N1. Ses ombellules convergent chacune à un nœud N2. Les six ombelles adultes comptent **34, 24, 27, 22, 25 et 21** rayons primaires. En floraison, les 34 ombellules de la terminale portent **910 rayons secondaires**. Après un déplacement d’environ **11,18 mm** d’un N2 dans chaque scène adulte, son rayon primaire et ses rayons secondaires ont suivi. L’écart mesuré au centre de la section terminale du rayon primaire est resté inférieur à **0,0002 mm**. Les deux essais ont été remis à la pose d’origine.
- **Fruit.** **928** fruits évalués sur les deux axes. Douze maillages partagés, de **4,64 à 5,62 mm** de longueur. Chaque maillage porte deux méricarpes et quatre ailes. Les attaches coïncident avec les extrémités des pédicelles. Le fruit de la vue 09 mesure **5,62 mm** dans son axe longitudinal.
- **Géométrie et édition.** Zéro triangle dégénéré dans la géométrie évaluée. La source conserve des maillages, des courbes et des matériaux éditables. Les collections Studio ne portent que les caméras et les lumières. Le bloc de texte `EVORIA · Lire le blockout` repère les scènes et les commandes d’édition.

Pour retrouver un contrôle en Blender, choisir la scène et la caméra numérotée. La caméra indique le calque de vue et la résolution du PNG. Activer ce calque pour le rendu et le choisir sur le nœud `Render Layers` du compositeur.

## Vues rendues

Dix PNG RGB opaques, calculés dans la source rouverte avec Cycles. Contrôle visuel des silhouettes, des organes et du cadrage sur blanc uni. Les champs sont les largeurs de projection orthographique.

| PNG | Champ horizontal | Contrôle |
| --- | ---: | --- |
| [01 · Jeune phase feuillée](Vues/01-jeune-port.png) | 0,982 m | Port entier en trois quarts, feuilles basales et souche. |
| [02 · Tige en fleurs](Vues/02-floraison-port.png) | 1,280 m | Port adulte entier et disposition des six ombelles. |
| [03 · Fructification partielle](Vues/03-fructification-port.png) | 1,280 m | Cadrage identique à 02. Ombelles O01 et O03 fructifères. |
| [04 · Feuille composée](Vues/04-feuille-composee.png) | 56,1 cm | Rachis, pennes, folioles dentées et base de pétiole. |
| [05 · Ombelle terminale de dessus](Vues/05-ombelle-dessus.png) | 22,9 cm | Disposition et espaces entre ombellules. |
| [06 · Rayons convergents](Vues/06-ombelle-convergences.png) | 22,6 cm | Nœud commun des rayons primaires et départs secondaires. |
| [07 · Gaine foliaire](Vues/07-gaine-insertion.png) | 14,4 cm | Gaine renflée autour de la tige et départ du pétiole. |
| [08 · Ombellule fructifère](Vues/08-fruits-ombellule.png) | 35,0 mm | Fruits verts à paille, attaches et bractéoles. |
| [09 · Ailes du fruit](Vues/09-fruit-aile.png) | 9,9 mm | Fruit témoin de l’ombellule vue en 08, avec son pédicelle. |
| [10 · Souche et racines](Vues/10-collet-racines.png) | 23,8 cm | Jonction tige-souche et extension figurée des racines. |

## Placement et données à confirmer

**Placement EVORIA.** Installer au collet dans un sol humide de clairière ou de mégaphorbiée. Exclure l’immersion continue en art. Pour le portrait suisse, indices Landolt **H 4w+, L 3, R 3, T 3** et étage collinéen à subalpin. [Info Flora, écologie](https://www.infoflora.ch/fr/flore/angelica-sylvestris.html#ecologie)

**À relever sur un témoin local.** Provenance, taille et maturité des stades, chronologie locale, forme et extension de la souche, mesures de sol et de température. La durée d’immersion tolérée et le seuil de vitesse du courant restent à documenter.
