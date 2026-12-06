---
name: loup-realiste-blender
description: Crée dans Blender un loup gris adulte photoréaliste avec anatomie mesurée, pelage dense sur tout le corps, rig quadrupède, locomotion naturelle et poils animés. Utiliser pour produire, vérifier ou reprendre le fichier .blend du loup à partir de références zoologiques.
---

# Loup gris réaliste dans Blender

## Cible et périmètre

Sur demande de préparation seule, livre les références et le cahier de production. Lance la création du loup et du `.blend` uniquement sur demande de production. Les contrôles visuels de production peuvent se faire dans la vue 3D. Un rendu d’image ou de vidéo se fait sur demande explicite.

Par défaut, modèle un mâle adulte *Canis lupus* de Yellowstone, de morphotype gris agouti, avec un pelage d’hiver et une hauteur au garrot de 0,81 m. Fixe un seul individu ou un petit groupe d’images compatibles comme cible visuelle et consigne le choix. Traite la saison, la provenance, l’âge et le sexe comme des variables liées aux mesures et à la silhouette. Adapte les valeurs si l’utilisateur désigne un autre sujet.

En production, livre `loup-gris-yellowstone.blend`, éditable et prêt à lire dans Blender. La version de référence est Blender 4.5 LTS, avec la révision exacte indiquée à la livraison. Utilise le Blender disponible si ses outils couvrent le besoin et vérifie les API correspondant à cette version. Ouvre réellement le fichier avec Blender pour le valider. Si Blender ou un contrôle visuel est inaccessible, indique précisément la vérification manquante et livre uniquement ce qui a effectivement été produit.

## Références à charger par étape

- [Index photographique et références vidéo/3D](references/sources.md) pour monter la sélection de travail. [Catalogue photo CSV](references/catalogue-photos.csv) pour retrouver les fiches et explorer les angles manquants.
- [Anatomie et pelage](references/anatomie-pelage.md) pour relever les proportions du sujet, placer les articulations, construire la tête et les pattes, puis définir la carte du poil et ses couleurs.
- [Mesures crâniennes de Yellowstone](references/mesures-crane-yellowstone.md) pour contrôler les proportions de la structure osseuse sous le visage avec des données de spécimens.
- [Construction du modèle 3D](references/modele-3d.md) pour les comparaisons par caméra, le volume nu, la retopologie et les postures de contrôle avant le toilettage.
- [Rig et locomotion](references/rig-locomotion.md) pour construire le rig, annoter les appuis et produire les actions.
- [Blender, simulation et livraison](references/blender-livraison.md) pour l’attache des poils, la dynamique, la portabilité et les critères de validation.

## Ordre de production

1. Tire du catalogue une sélection courte qui couvre le plein pied de profil et de trois quarts, la tête, les pattes, la queue et plusieurs zones du pelage. Complète avec des vues frontales et arrière exploitables, une vue haute si disponible et des séquences de terrain. Enregistre pour chaque source ce qu’elle permet de vérifier. Une vue en perspective ou partiellement masquée sert à comparer des formes visibles sans en tirer d’échelle absolue. Un modèle commercial ou un scan de musée apporte un repère de technique ou d’anatomie documentée selon sa nature.
2. Construis un guide squelettique et le corps nu à l’échelle. Pose les repères 3D et confronte les cotes, les volumes et la pose à plusieurs sources. Contrôle le crâne et la mâchoire avant de détailler le visage. Retopologise et éprouve la déformation du maillage dans les poses de contrôle avant de stabiliser la surface et les UV. Compare ensuite la silhouette nue et la silhouette avec un pelage d’essai avant de densifier les guides.
3. Crée un rig manipulable et des actions réutilisables. Vérifie les appuis et les transferts de charge à partir des vidéos avant d’affiner la dynamique des poils. Garde des animations pour la tête, le cou, les oreilles, la mâchoire, les yeux, la queue et les quatre pattes en plus du tronc.
4. Construis le sous-poil et les poils de garde en courbes, avec des guides, des longueurs et des densités par zone, une pigmentation cohérente et un mouvement secondaire réactif. Vérifie la couverture de toutes les zones pileuses, jusqu’aux pattes, aux oreilles et à la queue. Les muqueuses, la truffe et les coussinets gardent leur apparence naturelle.
5. Valide les actions et la dynamique à vitesse normale puis image par image. Ferme et rouvre une copie dans un autre dossier pour contrôler les ressources, les caches et la lecture. Inclus dans le `.blend` un bloc texte `LIRE_MOI` avec la version, les actions, la procédure de lecture, les dépendances éventuelles, les sources retenues et les résultats des contrôles.

## Validation finale

La livraison est complète quand le corps a des proportions documentées, que les actions montrent la locomotion et les mouvements secondaires, que les poils restent ancrés et réagissent au mouvement, et que le fichier se rouvre avec les matériaux et les données attendus. Applique les contrôles détaillés des références et consigne les écarts observés. Enregistre le `.blend` avec une pose de départ lisible et un réglage de densité adapté à la vue 3D.
