# Pipeline Blender et export des arbres

## Bloquer et paramétrer

La version relevée sur le poste est Blender 5.2.1 LTS. Recontrôle la machine et les nœuds utilisés dans le fichier source. Travaille avec le mètre comme référence d’échelle. Garde origine au collet ou au repère documenté et axe vertical cohérent à l’export. Conserve un objet témoin de 1 m dans une scène de validation lorsque la convention d’export change. [Curve to Mesh, manuel Blender 5.2](https://docs.blender.org/manual/en/5.2/modeling/geometry_nodes/curve/operations/curve_to_mesh.html)

1. Prépare courbes d’axes et profils transversaux. Dans Geometry Nodes, transforme les courbes en sections réglées par rayon et tilt. Ajoute branches, racines et attaches avec des identifiants persistants. Les feuilles, rameaux et microhabitats réutilisent des instances.
2. Utilise une union ou remesh local pour collet, jonctions ou cavités, puis sculpture organique et retopologie si la forme le demande. Conserve la source éditable, les guides, les retouches et une version d’export. Contrôle les zones fortement réduites par le remesh.
3. Construis UV tronc/branches avec couture et direction de fibre, atlas de feuilles, texels/m et dégagement entre îlots pour le bake. Vérifie cage, normales et tangentes, matériau haute et basse résolution et pertes dans les jonctions.
4. Réalise les instances nécessaires dans une copie d’export et confirme la propagation des attributs. Documente couleurs de sommet, UV additionnels, normal maps, index d’axe et pivots de vent utilisés. Pour une source organique, la fusion de maillage peut perdre ces données si leur transfert est omis.

## Exporter et qualifier dans Unity

Applique les transformations voulues et inspecte origines et échelle. Exporte un FBX de référence et compare géométrie, orientation, matériaux, UV et bounds dans Unity. Note réglages d’export/import, versions Blender et Unity et axes d’export. Prépare les `LODGroup` dans Unity ou par convention vérifiée. Vérifie collisions simplifiées, profils d’import des textures et réglages de normales. Pour glTF ou d’autres échanges, vérifie l’importeur et les besoins du projet avant de le choisir. [FBX documenté par Blender 5.2](https://docs.blender.org/manual/en/5.2/files/import_export/fbx_legacy.html) · [Pipeline Blender Evoria](../../evoria-blender-pipeline/SKILL.md)

Prépare les surfaces, captures et fichiers sources avec licences et attribution. Garde le maillage stable à la réimportation, avec ses GUID et réglages. Compare le rendu au contre-jour et à 10 cm avant d’accepter les bakes. [Registre](../../../../docs/ASSET_REGISTER.md) · [Écorces](bark-materials.md) · [Vent](tree-wind-simulation.md)
