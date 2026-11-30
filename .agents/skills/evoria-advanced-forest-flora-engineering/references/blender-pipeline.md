# Production Blender

## Rendu studio du sujet

1. Cadrer le taxon demandé seul. Prévoir une vue entière en trois quarts avec une marge autour de la silhouette, puis les angles et macros nécessaires à l’identification. Conserver un fond blanc continu et opaque avec une lumière diffuse. Un plan blanc mat peut recevoir une ombre de contact douce.
2. Garder la base visible et les organes d’ancrage du sujet. Écarter du montage studio les accessoires, sols naturels, litières, rochers, plans d’eau et plantes voisines. Placer le fond blanc, les caméras et les lumières dans une collection distincte de la collection d’export. En cas de reprise, isoler la géométrie du sujet avant de cadrer le nouveau rendu.
3. Examiner l’image rendue en entier, puis les détails. Vérifier le fond blanc, l’isolement du sujet et la lisibilité de l’attache. Corriger le cadrage ou le montage et refaire la vue si un élément étranger apparaît.

Reprendre le cadrage et l’éclairage doux de la couronne de la fougère mâle. [Rendu de référence](../../../../docs/art/vegetation/media/FLORA_MALE_FERN_BLOCKOUT_01_Crown.png)

## Source métrique et graphe d’organes

Relever la version et ouvrir une source isolée pour le blockout. Utiliser les unités Metric à échelle 1, Z haut et un pivot au point d’ancrage (collet, rhizome repéré, attache locale d’hôte ou plan pour flottante libre). Conserver les courbes et réglages artistiques dans une collection source. Les collections d’export gardent le même repère. Dans une vue technique dédiée, utiliser un repère métrique et un objet de test asymétrique pour vérifier les axes.

Les données d’un générateur portent `stable_id`, variante, seed, stade, nom/source des cotes, volume d’emprise et un graphe `parent → organe`. Un nœud du graphe stocke type, repère d’insertion, longueur et profil, angle/torsion, stade, zone de matériau et ancrage d’animation. Employer des unités explicites et garder les coefficients artistiques hors des mesures scientifiques. Une seed par organe stable ou par sous-arbre permet d’ajouter un module sans modifier toute la couronne. Éviter `hash()` Python pour une seed interprocessus. Dériver les sous-seeds avec un hachage stable de l’ID, de la seed de variante et de l’identifiant du parent.

### Exemple de montage d’une fronde réutilisable

1. Construire la courbe maîtresse du rachis et lui donner une longueur en mètres. Échantillonner par longueur d’arc. Utiliser `Resample Curve` puis `Curve to Points` dans un montage Geometry Nodes. Masquer la zone de stipe nu et définir un profil de largeur le long de la spline.
2. Sur deux branches du graphe, décaler les points par rapport à la tangente, calculer orientation à partir de la tangente et d’un repère stable, puis employer `Instance on Points` avec une penne gauche/droite. Conserver ordre, côté, longueur relative, inclinaison et ID d’organe. Éviter un repère qui se retourne à une tangente verticale. Une fronde entière emploie une seule lame le long du rachis.
3. Monter la penne par la même méthode à un niveau inférieur, ou la sculpter puis l’instancier si elle nécessite des asymétries fines. Ajouter si nécessaire les attributs de poids à la base, de variation d’axe secondaire, de rigidité et de phase. Utiliser nom, type et domaine fixés avant la conversion. Préserver les coutures et exporter dans un format et canal que Unity lit effectivement.
4. Garder la version paramétrique. Sur une copie d’export, matérialiser les courbes/instances seulement où le format l’exige et inspecter la propagation des attributs. Convertir ensuite dans un mesh déformable mesurable. Contrôler le nombre d’instances et la mémoire avant de réaliser un grand peuplement.

Dans un producteur `bpy`, utiliser l’API des datablocks pour l’assemblage, gérer le contexte des opérateurs et passer paramètres par arguments après `--` pour une exécution de fond. Pour mesurer des modificateurs, lire l’objet évalué via le depsgraph, libérer les maillages temporaires avec `to_mesh_clear()`, et tenir compte des instances du graphe en repère monde. Conserver les retouches manuelles dans une collection dédiée. Une régénération produit une nouvelle variante ou un export isolé jusqu’à validation. Réutiliser les scripts Blender existants pour les conventions d’export testées. [Repère Blender sur les instances](https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/instances/realize_instances.html) · [Repère API du depsgraph](https://docs.blender.org/api/4.5/bpy.types.Depsgraph.html)

## Sculpter, réduire et cuire les détails

- **Silhouette.** Vérifier hauteurs, largeurs, angles, clairière interne, axe cassé et vue à hauteur d’œil sur la forme neutre. Réserver la sculpture haute définition aux organes qui gagnent des ombres, comme un collet, une console de Fomes, une feuille gaufrée ou un épillet macro.
- **Retopologie.** Orienter le flux des arêtes sur le pli, le rachis, le limbe et les jonctions qui se déforment. Maintenir une boucle autour de l’attache pour éviter cisaillement et normales inversées. Les extrémités très fines gagnent des triangles lorsqu’elles changent la silhouette. Simplifier les faces coplanaires, utiliser un bake de relief pour les détails sous-pixel. Garder des coins de fixation au LOD et des faces cohérentes sous flexion.
- **UV.** Suivre l’axe du pétiole/limbe, laisser une densité suffisante pour les bordures alpha. Déplier recto/verso quand la couleur ou les organes diffèrent (sores, pores, revers cireux). Mettre les îlots de la même famille ou matière en atlas, avec dilatation testée jusqu’au mip de disparition. Préserver la continuité de la carte et le repère des tangentes. Réserver UV2 au besoin vérifié de l’éclairage ou au canal documenté. Conserver les cartes de source hors réglages destructifs.
- **Bake.** Préparer des groupes high/low homologues et régler la cage avec aperçu des rayons aux bords minces ou sous le chapeau. Séparer bake normal tangent, AO locale, relief/hauteur et courbure utiles. Comparer les passes en isolant les organes, modifier la cage si le recto est projeté au verso ou si deux feuilles se contaminent. Garder les couleurs de base sans ombre solaire. Tester le même espace tangent et la même triangulation à l’export.
- **Niveaux.** LOD0 retient le profil proche, LOD1 supprime des organes mineurs et compense la densité des subdivisions, LOD2 assemble des touffes/patchs ou ajoute un imposteur si sa transition fonctionne à hauteur d’œil. Simplifier dans l’ordre fréquence de détail, profondeur interne, organes de silhouette, avec mesures séparées par taxon. Le relief du sol ou matériau de tapis reprend la densité lointaine d’une mousse.

## Contrôle à l’export

Sur une copie réduite, contrôler les faces dégénérées, les normales et UV, les racines de déformation, l’étendue du mesh, les intersections aux attaches et le pivot. Réaliser les instances nécessaires avant audit. Vérifier l’aller-retour d’un FBX d’essai puis contrôler avec `ModelImporter` échelle, tangentes, couleurs de sommets et limite de bounds après déformation. Les fichiers Unity et `.meta` restent liés. Les exports partagent matériaux, atlas et slots selon l’[intégration](unity-delivery.md). L’audit de mesh signale les propriétés de la source évaluée. Répéter dans Unity pour les propriétés du fichier réimporté.

```powershell
& "D:/Applications/Blender/blender.exe" --background "D:/path/plant.blend" --python-exit-code 1 --python .agents/skills/evoria-advanced-forest-flora-engineering/scripts/audit_blender.py -- --collection FLORA_EXPORT --expected-height-m 0.7 --height-tolerance-m 0.05 --wind-color FloraWind
```

L’exemple illustre le nom de collection, la hauteur et le canal à remplacer par ceux de l’asset. L’audit de forme et de photoréalisme reste visuel. Pour un essai en contexte demandé, utiliser le [laboratoire](laboratory-scenarios.md) et documenter l’exposition, le soleil rasant ou le mouvement selon le cas.
