# Ancrage et appuis des assets naturels

Cette référence complète la [méthode NAT‑12](methods.md) pour la création d’un asset, sa pose et la reprise d’une parcelle. La ressource fournit son anatomie et ses appuis. Le terrain fournit le support porteur. NAT‑12 décide si la pose est admissible. [Contrat de requête SOIL](../../evoria-advanced-soil-earth-engineering/references/vegetation-contact-and-transitions.md#ordre-et-requête)

## Repère d’implantation

Choisir un niveau anatomique ou mécanique documenté en mètres locaux. Pour une plante, viser l’émergence des stipes ou des tiges. Pour un arbre, prendre le collet et ses racines structurantes. Pour une pièce posée, relever ses appuis sous le volume. Conserver les pivots de manipulation, d’animation et d’organe. Réutiliser l’Empty d’attache existant ou exprimer `GROUND_ANCHOR` dans les données de pose. Employer un parent ou une collection d’instance si le fichier maître doit garder son repère.

| Donnée | Représentation |
|---|---|
| Repère et verticalité | `evoria_ground_anchor_kind`, `evoria_ground_anchor_local_m` en XYZ du placement et `evoria_ground_axis_local` si l’axe diffère de la verticale locale usuelle. |
| Empreinte | Points d’appui ou coupe orientée, référencés aux données du modèle. Consigner le contour, le sens et les dimensions en mètres. Utiliser les points répartis d’une touffe, l’axe segmenté d’une racine ou la sous-face d’une pierre selon le cas. |
| Rôles d’organe | Distinguer volume enterré, transition basale ou portée et parties à dégager. Réutiliser les objets, groupes, attributs ou matériaux qui identifient ces rôles. |
| Pose mesurée | Enregistrer `evoria_ground_surface_id`, la révision du support, la cote monde `evoria_ground_support_z_m` et les tolérances métriques du profil. Garder la transformée, l’ID et la variante dans les données NAT‑12 existantes. |
| Lots instanciés | Employer les porteurs et attributs de contact existants, dont `soil_anchor_z_m`, `evaluated_ground_z_m` et `anchor_burial_m` lorsqu’ils sont présents. Garder la géométrie des prototypes et contrôler leurs appuis suivant l’index, la rotation et l’échelle de chaque instance. |

Un écart positif entre la cote d’un organe et celle du support signifie qu’il est au-dessus. Relever séparément le dégagement des organes aériens, la couverture de ceux qui sont enterrés, l’écart sous les appuis et les collisions avec les obstacles. Choisir les tolérances selon le diamètre, la morphologie, l’échantillonnage et la station. Les marges millimétriques d’une tige et le surplomb admissible d’un empattement répondent à des critères distincts.

## Ajustement par famille

| Famille | Pose et contrôle |
|---|---|
| Fougère terrestre | Isoler la motte ou le rhizome et les premiers anneaux de stipes. Vérifier la cote du repère de la collection *et* celle de son objet instancié. Enfouir le volume de présentation et les radicelles dans la variante de scène. Caler séparément les stipes et le dégagement des frondes. Conserver les écailles et les parties d’un rhizome exposées naturellement quand le taxon et le support le justifient. |
| Herbe, fleur, ortie, couvre-sol | Vérifier les pieds, puis les feuilles basses et les tiges rampantes sur leur emprise réelle. Sur une touffe ou une colonie, contrôler plusieurs tiges. Adapter une attache ou une variante locale si le déplacement global ferait entrer un autre organe dans le sol. Garder le port de l’espèce selon la gravité. |
| Arbre ou souche | Suivre les racines depuis le collet jusqu’aux extrémités. Sonder la sous-face et le sommet selon les sections. Conserver un affleurement assis ou une érosion écologiquement plausible. Ramener sous le terrain les extrémités suspendues et traiter les pénétrations visibles. Contrôler les supports décoratifs et les bordures du domaine à part. [Appuis et racines des arbres](../../evoria-advanced-tree-ecosystem-engineering/references/terrain-root-integration.md#contrôle-des-racines-en-contexte) |
| Pierre | Examiner plusieurs points de la sous-face, les appuis latéraux et l’enfouissement visible. Corriger la cote ou l’orientation seulement si la forme manque d’appuis réels ou si les intersections se lisent mal. |
| Bois mort, brindille, feuille | Vérifier les deux extrémités et les autres appuis structurants du bois. Autoriser les pointes et les feuilles recourbées, les empilements et les contacts entre pièces lorsqu’ils soutiennent la pose. Distinguer la litière libre d’un horizon organique compact déclaré porteur. |
| Végétation aquatique | Employer le substrat ou l’hôte et le niveau d’eau correspondant à l’organe. Pour un nénuphar, vérifier séparément ses attaches et le niveau flottant. Une feuille submergée suit l’eau et le fond de sa station. [Contrat flore et habitat](../../evoria-advanced-forest-flora-engineering/references/placement.md) |

Chez la fougère mâle, le rhizome court et dressé et les bases écailleuses éclairent le dessin du collet. Sur la parcelle 12 × 12 m, la variante enterrée garde ces organes et conserve la géométrie des frondes, leur matériau et le mouvement source. [Flore de Nouvelle-Zélande](https://www.nzflora.info/factsheet/taxon/Dryopteris-filix-mas.html)

## Résolution et contrôles

1. Relever le centre et des points distribués sur l’empreinte transformée. Échantillonner le flanc aval sur pente et les deux bords d’une pièce allongée. Utiliser des requêtes dédiées pour les obstacles, le fond ou l’hôte. S’appuyer sur le support géométrique évalué décrit par SOIL. Un relief uniquement optique, le feuillage, l’eau et les accessoires de revue restent hors de la requête du sol.
2. Distinguer le défaut de pose du problème de modèle. Contrôler le repère anatomique en isolant le modèle, puis vérifier sa transformation et ses contacts dans la station. Si les deux mesures sont incompatibles, corriger la transition dans une variante locale versionnée. Réutiliser frondes, bois, matériaux, attaches et animations. Garder la source approuvée disponible dans le registre.
3. Essayer de manière déterministe le calage en hauteur, l’orientation admise et le déplacement borné dans la station, puis une variante approuvée. Contrôler la pose entière après chaque correction. Écarter le candidat si le support manque, si un volume technique reste visible, si un organe aérien coupe le substrat, si une racine pend, si les appuis sont instables ou si un obstacle bloque la pose. Retourner le motif selon l’[interface NAT‑12](interfaces.md). Une station admissible doit fournir une pose vérifiable.
4. Comparer avant et après à caméra, éclairage, exposition, frame et qualité identiques. Examiner à hauteur humaine et de près, côté aval sur pente. Contrôler un témoin de chaque famille, les différentes stations et les cas limites. Masquer temporairement l’herbe pour lire les appuis, puis rétablir le couvert. Pour un organe animé, contrôler aussi une autre phase. Consigner directement dans la scène les propriétés de pose utiles et signaler les contrôles qui restent à faire.
