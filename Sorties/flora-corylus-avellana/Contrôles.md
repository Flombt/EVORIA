# Noisetier commun

*Corylus avellana* L. · Betulaceae · **flora-corylus-avellana** · Révision 01 · 30 novembre 2026

[Planche botanique A3](Planche_Noisetier_commun.pdf) · [Source Blender](FLORA_CORYLUS_AVELLANA_BLOCKOUT_01.blend) · [Fiche du catalogue](../../../EVORIA%20-%20Pack%20Flore/.agents/skills/evoria-advanced-forest-flora-engineering/references/species/04-shrubs/flora-corylus-avellana.md)

## Traits vérifiés

- **Identité et port.** GBIF confirme le nom accepté, le rang espèce et la famille. Le portrait de Flora Helvetica décrit un arbuste atteignant 5 m, à écorce lisse gris roussâtre et ponctuée de lenticelles, en taillis ou lisière dans le contexte suisse. Hicks documente l’émission de rejets basaux depuis la souche. [GBIF 2875979](https://api.gbif.org/v1/species/2875979) · [Info Flora / Flora Helvetica 2018](https://www.infoflora.ch/fr/flore/corylus-avellana.html) · [Damien Hicks, *Journal of Ecology*, 2022](https://doi.org/10.1111/1365-2745.14008)
- **Floraison avant les feuilles.** L’espèce est monoïque. Le portrait suisse indique février à avril pour la floraison et décrit des chatons mâles pendants de **4 à 10 cm**, par groupes de **2 à 4**. La synthèse britannique décrit un pédoncule de **5 à 12 mm** et une inflorescence femelle en bourgeon de **5 à 7 × 3 à 5 mm**, d’où émergent les stigmates rouges. [Info Flora](https://www.infoflora.ch/fr/flore/corylus-avellana.html) · [Hicks, section I et fig. 1](https://doi.org/10.1111/1365-2745.14008)
- **Feuillage adulte.** Le limbe est large, souvent cordé, à pointe marquée et à double denture. Le relevé morphologique publié donne **5 à 12 cm de long sur 4 à 12 cm de large** et une nervation pennée à 7 à 8 paires, parfois 9. [Info Flora](https://www.infoflora.ch/fr/flore/corylus-avellana.html) · [Hicks, section I](https://doi.org/10.1111/1365-2745.14008)
- **Fructification.** La noisette ovoïde à péricarpe ligneux mesure typiquement **15 à 20 mm** selon la synthèse britannique. L’involucre feuillé est incisé au bord et le fruit brunit en mûrissant. La photo de la planche a été prise en août au Grandsberg. La fig. 1 de Hicks montre un autre témoin fructifère, photographié en septembre dans le Cumbria. [Info Flora](https://www.infoflora.ch/fr/flore/corylus-avellana.html) · [Hicks, fig. 1](https://doi.org/10.1111/1365-2745.14008) · [Photo du Grandsberg](https://commons.wikimedia.org/wiki/File:Haselnuss-Frucht.JPG)

## Choix de modélisation

La cépée centrale fait **2,98 m hors sol**, avec une emprise X × Y de **3,50 × 2,97 m** en feuilles. Les sept axes partent d’un collet commun. Leurs diamètres à la base vont de **14,5 à 65,5 mm**. Deux axes âgés, deux axes intermédiaires et trois rejets fins donnent des ports et des diamètres différents. Ces classes, les cotes de la cépée et le volume souterrain de la coupe sont des choix de construction. Les deux cépées compagnes utilisent la même architecture avec une rotation et un facteur d’échelle propres de 0,73 et 0,81.

Le bois est commun aux trois états. La scène **01** charge le feuillage adulte en lisière. La scène **02** montre les fleurs sur le bois nu. La scène **08** charge les feuilles et les groupes de fruits en maturation. Chaque noisette partage son attache avec deux surfaces d’involucre éditables. Les écailles et anthères en géométrie sont chargées dans la macro florale. Le déploiement asymétrique et les vides entre les bouquets de feuilles gardent des fenêtres dans le volume.

## Réouverture et contrôles Blender

La source livrée a été rouverte dans un processus distinct sous **Blender 5.2.1 LTS**. Les huit PNG viennent de cette source à l’image 1, sous Cycles avec débruitage et 36 à 48 échantillons maximum. Le rendu a utilisé la RTX 5070 Ti Laptop sous OptiX. La graine de l’étude est `493027`. La géométrie, les matériaux et les caméras sont stockés dans la source. L’image de nervation est incorporée.

### Échelle et ancrage

- Les huit scènes sont en métrique à l’échelle 1. L’axe Z est vertical. Le pivot `COLLET · origine de la cépée` se situe à l’émergence sur le sol en `(0, 0, 0)`. Les trois pivots de lisière correspondent à la surface du terrain à moins de 0,001 mm lors du test géométrique.
- Les **sept points de départ** sont à l’intérieur du volume de collet lors du test vertical. La coupe 07 montre leur raccord commun. Les sept mires orthographiques ont été contrôlées en projection. Les traits +X et +Y de la vue 06 suivent la projection des axes du monde.

### Stigmates et suspension

- Le groupe témoin et le bourgeon femelle sont insérés sur le même rameau, à **52,0 mm** l’un de l’autre. La vue 03 montre les stigmates au sommet du bourgeon et les trois pédoncules au-dessus des corps pendants. Le diagnostic floral garde au moins **7,9 %** de marge au bord pour les géométries contrôlées.
- Sur la cépée au bois nu, **72 chatons** descendent de **4,4 à 8,6 cm** depuis leurs pivots de suspension. Les **27 groupes** comportent de 2 à 4 chatons et les pédoncules mesurent **7,0 à 11,7 mm** le long de leurs courbes. Les jonctions du corps au pédoncule et les insertions des 27 groupes et des 14 bourgeons ont été mesurées sur la pose rouverte.

### Feuilles et fruits

- Les **670 limbes** de la cépée en feuilles mesurent **5,7 à 12,0 cm** de long et **4,5 à 11,4 cm** de large en projection dans leurs repères locaux. Les 670 pétioles rejoignent des nœuds de rameau. La vue 04 vérifie les deux faces, la nervation et la denture avec les trois limbes entiers.
- La scène fructifère porte **9 groupes** et **21 noisettes**, chacune longue de **16,3 à 19,6 mm** suivant le fruit. Chaque noisette est reliée à son axe court et possède deux maillages d’involucre distincts. La macro 05 montre trois attaches, les ouvertures des involucres et le péricarpe exposé.

### Passages visuels

- En vue du dessus, **77 %** des 2 116 rayons de contrôle de la fenêtre centrale atteignent le sol sans rencontrer la cépée. Le plus grand intervalle libre encadré par deux impacts dans cette grille fait **1,62 m** en projection. La grille couvre 27 à 73 % de la largeur et 26 à 74 % de la hauteur de l’image.
- Dans la vue de lisière, **17 rayons sur 20** traversent le passage jusqu’au plan de contrôle à Y = 4,55 m. Les points visés sont compris entre 0,60 et 1,70 m de hauteur. Les mesures décrivent les cadrages du blockout.

### Édition de la source

Le déplacement d’environ **43,6 mm** de la fourche `A03.N04` entraîne le rameau témoin et son chaton testé avec un écart inférieur à **0,001 mm**. La courbe de l’axe se déforme au nœud. À l’image 10, l’axe local du rameau oscille de **0,27°** et le pivot de suspension mesuré de **2,45°**. L’essai de translation a été remis à la pose initiale. Les images sont calculées à cette pose.

Pour éditer la cépée, sélectionner le pivot `COLLET` dans la collection d’architecture commune. Les objets `fourche` pilotent la courbe et les sous-branches. Les limbes partagent cinq maillages. Les courbes de pétioles, les maillages de fruits et les enveloppes restent sélectionnables. Le texte Blender `EVORIA · Lire le blockout` repère les scènes et les éléments d’édition.

## Vues rendues

| Vue | Champ horizontal ou focale | Contrôle |
| --- | ---: | --- |
| [01 · Lisière en feuilles](Vues/01-lisiere.png) | 43 mm | Trois petites cépées posées sur le sol et passage vers le fond du bois. |
| [02 · Bois nu en floraison](Vues/02-bois-nu.png) | 4,47 m | Divergence des rejets, ramifications, silhouette fleurie et mire de 1 m. |
| [03 · Chatons et stigmates](Vues/03-floraison.png) | 211 mm | Stigmates près du groupe de chatons et pédoncules suspendus. Mire de 20 mm. |
| [04 · Recto et revers](Vues/04-feuilles.png) | 326 mm | Rameau, pétiole, limbes dentés et nervation. Mire de 20 mm. |
| [05 · Fructification](Vues/05-fruits.png) | 82 mm | Groupe de trois noisettes entre leurs involucres incisés. Mire de 10 mm. |
| [06 · Cépée en plan](Vues/06-cepee-dessus.png) | 4,54 m | Couronne discontinue, vides entre les bouquets, mire de 1 m et repère XY. |
| [07 · Collet en coupe](Vues/07-collet.png) | 1,23 m | Coupe de lecture de l’ancrage et des émergences. Mire de 10 cm. |
| [08 · Cépée fructifère](Vues/08-cepee-fructifere.png) | 4,47 m | Vue homologue de 02 au stade feuillé et fructifère. Mire de 1 m. |

## Crédits de la planche

Notices vérifiées le **30 novembre 2026**. Les photographies sont reproduites proportionnellement. La mire graduée du bourgeon est conservée dans son image d’origine. Les rendus annotés sont issus du modèle EVORIA livré.

| Référence photographique | Stade, provenance et échelle | Notice et licence |
| --- | --- | --- |
| Giovanni Caudullo, 2 février 2016 | Inflorescences avant les feuilles. Localité à préciser. Photo sans mire. | [Fichier original](https://commons.wikimedia.org/wiki/File:Corylus_avellana_male_and_female_inflorescences.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Stefan.lefnaer, 25 février 2017 | Bourgeon femelle en fleurs à Niederhollabrunn, Basse-Autriche, vers 350 m d’altitude. Mire originale de **10 mm**. | [Fichier original](https://commons.wikimedia.org/wiki/File:Corylus_avellana_sl4.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| Krzysztof Golik, 24 septembre 2018 | Feuilles adultes à Belcastel, Aveyron. Photo sans mire. | [Fichier original](https://commons.wikimedia.org/wiki/File:Leaves_of_Corylus_avellana.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| Rosa-Maria Rinkl, 9 août 2015 | Groupe de fruits verts au Grandsberg. Photo sans mire. | [Fichier original](https://commons.wikimedia.org/wiki/File:Haselnuss-Frucht.JPG) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |

## Données à confirmer

La provenance d’un témoin local, la chronologie de floraison et de maturation, la distribution des tailles de rejets et l’étendue du collet et des racines restent à relever. La couleur de l’écorce par âge et la densité du feuillage sont des réglages de l’étude. Les indices suisses Landolt H 3w, L 3, R 3 et T 3 documentent le portrait régional. Les plages de pH, d’humidité du sol et de température du support EVORIA dépendent de mesures de station. [Info Flora, écologie et indices Landolt](https://www.infoflora.ch/fr/flore/corylus-avellana.html#ecologie)
