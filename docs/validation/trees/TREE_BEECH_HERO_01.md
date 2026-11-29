# Revue de TREE_BEECH_HERO_01

29 novembre 2026 · *Fagus sylvatica* · état `Visual Review`. Source Blender 5.2.1 LTS et Player Windows x64 Unity 6000.6.2f1, HDRP 17.6.0, Ultra, Direct3D 12 à 2560 × 1440. Le Player identifie une RTX 5070 Ti Laptop GPU avec 11 944 Mio, un Intel Core Ultra 7 255HX et 32 168 Mio de mémoire système. [Fiche botanique](../../art/trees/TREE_BEECH_HERO_01.md) · [Catalogue](../../art/trees/catalog.json) · [Reproduction](../../art/trees/BEECH_PIPELINE.md)

## Source Blender et anatomie

| Contrôle | Observation |
|---|---|
| Réouverture | 37 images empaquetées, quatre scènes, 22 assets botaniques marqués et cinq stations de racines modulaires. |
| Sculpture | 1 719 632 triangles évalués en viewport. Subdivision et déplacement restent éditables. |
| Préparation de cavité | Le rayon frontal atteint le bois interne à 0,624 m derrière la face nominale du module. Le module appartient à la bibliothèque source. |
| Réexport | Deux FBX reconstruits depuis le fichier livré. SHA-256 identique pour les deux audits de géométrie. Aucun triangle dégénéré sous le seuil de 10⁻¹² m². |
| Pièces | Huit limbes, huit pousses alternes, bourgeons, fleurs mâles et femelles, cupule ouverte, cupule fermée et faîne. |

Les outils génériques du chêne ont fourni la représentation des axes, les balayages de tubes, les outils de projection, l’encodage PBR, le sol de revue et le lancement du Player. Le profil des axes, les lames ovales, le calepinage des pousses, la surface argentée et l’armature du hêtre ont été construits pour cet individu. La projection locale dans les bifurcations, le coût du LOD de proximité et l’absence d’animation active dans le précédent prefab ont guidé la revue des raccords, des volumes de visibilité et du mouvement. Les 62 fichiers et métadonnées hérités dans le dossier Unity des arbres ont conservé leurs SHA-256.

La revue est passée par un blockout sans texture, une première couronne trop étagée, puis un écorçage et une canopée affinés. Des charpentières intermédiaires ont réduit les grands vides et les rameaux bas ont reçu des départs en hauteur et des variations de densité. Les agrégats éloignés ont été réduits en simplifiant leur surface plutôt qu’en supprimant les premières feuilles proches. Le grain de la surface a été recalé après l’inspection à 20 cm.

- Lumière naturelle. [Plein pied](beech/blender/natural/04-three-quarter.png) · [Face](beech/blender/natural/01-front.png) · [Profil](beech/blender/natural/02-profile.png) · [Dos](beech/blender/natural/03-rear.png) · [Contre-plongée](beech/blender/natural/05-canopy.png) · [Tronc](beech/blender/natural/06-stem.png)
- Lumière neutre. [Racines](beech/blender/neutral/07-root.png) · [Écorce à 20 cm](beech/blender/neutral/08-bark-macro.png) · [Huit feuilles](beech/blender/neutral/09-leaves.png) · [Reproduction](beech/blender/neutral/10-botany.png) · [Pousses en lumière naturelle](beech/blender/natural/11-shoots.png)
- Résolution. À 20 cm, ramener uniquement la Base Color de 4K à 2K change peu le grain perçu, car le relief dépend aussi de la normale et du détail. La Base Color 4K est conservée pour la source de référence. Ce cadrage ne justifie pas une carte 8K. [Comparatif à cadrage et éclairage fixes](beech/blender/bark-4k-2k.jpg)
- [Audit de la source](beech/SourceAudit.json) · [Audit des maillages exportés](beech/MeshAudit.json)
- [Planches photographiques et crédits](../../art/trees/beech-references/README.md) · [Régénération des courbes retouchées](../../art/trees/BEECH_PIPELINE.md#retoucher-et-réexporter)

## Bake du collet

Cycles a transféré un extrait de la sculpture sur 10 051 triangles du LOD0. La réouverture de l’étude a confirmé les quatre cartes linéaires empaquetées à 1 024 × 1 024 et le canal `BakeUV` actif. L’atlas couvre 26,0 % de sa surface. Le matériau du Player utilise le canal `SurfaceUV` et ses textures répétables. Le bake du chêne a également été relancé sur une cible de 512 pixels pour vérifier le comportement historique de la commande. [Étude et procédure](../../art/trees/BEECH_PIPELINE.md#bake-du-collet) · [Audit](beech/CollarBakeAudit.json)

## Ancrage sur plusieurs sols

Les huit extrémités des axes racinaires passent sous les surfaces de contrôle en terrain plan, sur pente irrégulière, près d’un relief rocheux et sous un humus rehaussé. Dans ce dernier cas, 107 échantillons restent apparents hors collet, contre 153 sur le plan. Le contrôle utilise les rayons des axes dans Blender. Les rayons de collision Unity concernent la station du laboratoire. [Profils et mesures](../../art/trees/BEECH_PIPELINE.md#ancrage-sur-quatre-surfaces)

## Comparaison dans TreeLaboratory

À gauche, le chêne vétéran de 22,615 m s’étale sur environ 27,5 × 26,1 m. À droite, le hêtre de 30,300 m occupe 22,38 × 20,21 m et garde un axe lisible vers une couronne plus haute. Les départs des charpentières du chêne sont plus lourds et ses feuilles sont lobées. Le hêtre porte des rameaux plus fins et alternes, des feuilles ovales et une écorce à plis superficiels. Au pied, le chêne montre une cavité et un relief marqué. Le hêtre montre un collet continu et des racines superficielles plus lisses sous des plages de colonisation. [Capture comparative HDRP](beech/unity/01-oak-and-beech.png)

## Import et contrôles dans le Player

| Niveau | Triangles du modèle | Renderers | Hauteur relative de transition |
|---|---:|---:|---:|
| LOD0 | 697 882 | 15 | 0,790 |
| LOD1 | 255 292 | 7 | 0,340 |
| LOD2 | 87 420 | 5 | 0,160 |
| LOD3 | 35 786 | 5 | 0,016 |

Le prefab possède 33 textures partagées, soit 68,0 Mio de mémoire approximative mesurée pour les objets texture dans l’éditeur. Le plus grand flux de sommets d’un mesh importé pèse environ 4,15 Mio. Les normales, tangentes, couleurs de vent, deux UV et poids de déformation sont présents dans les quatre LOD. Le volume global par défaut enregistre `DP_BeechLeaf`. Les microhabitats disposent de leur propre groupe avec six renderers et 42 293 triangles. Le pivot se trouve au collet sur le sol. Le collider compte 1 912 triangles. [Audit d’import](beech/import.txt)

- Distances au repère d’écorce. [20 cm](beech/unity/03-bark-20cm.png) · [50 cm sec](beech/unity/04-bark-50cm-dry.png) · [50 cm mouillé](beech/unity/05-bark-50cm-wet.png) · [2 m](beech/unity/06-stem-2m.png) · [10 m](beech/unity/07-beech-10m.png) · [Collet](beech/unity/08-root.png) · [Poses mesurées](beech/Views.csv)
- Éclairage et saisons. [Contre-jour](beech/unity/09-canopy-backlight.png) · [Aube](beech/unity/10-dawn.png) · [Couvert du laboratoire](beech/unity/11-overcast.png) · [Crépuscule](beech/unity/12-dusk.png) · [Lune](beech/unity/13-moonlight.png) · [Automne](beech/unity/19-autumn.png) · [Hiver](beech/unity/20-winter.png)
- Vérifications. Rayons du tronc, d’une racine apparente et du sol autour du pivot. Vent échantillonné sur l’ancrage, la tige, une charpentière, une pousse et le groupe distal des limbes. Recul continu à LOD automatique. [Collisions](beech/Collisions.txt) · [Déplacement des articulations](beech/Wind.csv) · [Chemin LOD](beech/LodPath.csv)

Le premier test de groupe a détecté une emprise LOD de 219,7 m. Les marges de mouvement étaient exprimées dans les unités des os importés. La reconstruction du prefab calcule cette marge en mètres et fixe le groupe à l’enveloppe du maillage au repos augmentée de cette marge. Le montage final reprend la pose de comparaison ainsi que le couple sec et mouillé sous le même profil d’éclairage.

## Revue artistique

Le feuillage se distingue du chêne par la forme des limbes et la répartition des rameaux, deux caractères lisibles dans les gros plans. Les cils des jeunes limbes, certaines attaches fines et les très petites structures florales sont simplifiés. De près, le collet conserve quelques étirements de projection et les parties exposées peuvent paraître claires au soleil du laboratoire. À distance, les branches basses restent graphiquement étagées dans certaines vues. Le ciel du preset couvert réutilise le ciel du laboratoire, avec une autre intensité et exposition. Le test de nuit remonte l’exposition de la caméra d’inspection à −3,8 EV100. Les masques de neige et de givre sont préparés dans la source. La déposition en temps réel et la qualification artistique du couvert restent ouvertes.

Les cinq autres morphologies du hêtre sont au statut `Planned`, en attente de la revue de ce sujet. [Catalogue](../../art/trees/catalog.json)
