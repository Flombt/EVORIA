# Rapport technique · EVORIA Larix decidua HD

**Modèle maître Blender 5.2.1 LTS · MODEL_ONLY.** Individu adulte en été, dérivé des axes de `TREE_LARCH_HERO_01` avec la graine `412029`. Les plans d’observation incluent la stature entière, le collet, le fût et les organes. [Modèle Blender](<../../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Larix_Decidua_HD.blend>) · [Fiche de référence](ANALYSE_REFERENCES.md)

## Assemblage et retouches

| Élément | Source, représentation et réglage |
|---|---|
| Repère | Unité métrique. Attache `Anchor_Ground · Z up` au point `(0, 0, 0)`. Fût nominal de 29 m, diamètre nominal de 0,75 m à 1,30 m. Les extrémités des axes d’ancrage s’enfoncent sous le plan de plantation. |
| Fût et racines | Profils effilés et courbés du générateur EVORIA, unis au collet par remesh local à 8 mm. Une même enveloppe porte 69 insertions principales et 492 insertions secondaires. Les prolongements minces suivent les guides du même axe. |
| Plaques et creux | Le groupe Geometry Nodes `EVORIA · Bark relief in metres` lit deux champs signés en mètres. Fissures axiales intermittentes, petits joints, bosses, crêtes et cuvettes de cicatrice font varier la géométrie évaluée. Les lèvres décollées sont des volumes fins rattachés au fût. |
| Fissures, patine et humidité | `EVORIA · Larix bark layers` combine âge, profondeur des fissures, bois exposé, grain axial et patine. L’entrée `Moisture` agit par la rétention des creux sur la couleur et la rugosité. Le bump porte les fibres fines. Un nœud de déplacement de matière complète la géométrie avec une échelle de 1,9 mm. |
| Aiguilles et bois jeune | Geometry Nodes instancie 13 452 pousses depuis huit prototypes. Chacun porte des aiguilles à section aplatie, des brachyblastes et des aiguilles insérées une à une sur le bois long. L’orientation, l’échelle et le prototype se règlent depuis les supports de points. |
| Cônes et défauts | 102 cônes mûrs attachés par un pédoncule, rameaux dormants, deux vieux moignons et trois anciennes cicatrices en cuvette et bourrelet. Les 72 lèvres géométriques échantillonnent la couleur et les fibres au point où elles s’attachent. |

La collection marquée comme asset `EVORIA_Larix_Decidua_HD` porte l’arbre et son pivot. Dans `Larix HD · Authoring`, `Source guides and sockets` donne accès aux courbes et points repères. `Source spray modules` contient les gabarits qui alimentent les instances. Les modificateurs restent éditables. La coque unie est un maillage et sa reconstruction prend le profil `larch_hero.json` en entrée. Les collections de revue et le plan de référence du sol appartiennent à `EVORIA_PREVIEW`. Les quatre matériaux de l’arbre sont des graphes de nœuds procéduraux.

## Aperçu et reprise

Le fichier s’ouvre sur le modèle d’été dans `EVORIA_PREVIEW`, profil `PREVIEW_VEGETATION`. Les marqueurs 1 et 11 montrent la silhouette par deux orientations. Les marqueurs 21, 31 et 41 rapprochent le collet et l’écorce. Les marqueurs 51, 61 et 71 ciblent les raccords et le feuillage. À l’image 31, les couches `Bark · Grazing left` et `Bark · Grazing right` partagent le cadrage et l’exposition. Les guides sont masqués à l’ouverture pour garder la lecture de l’arbre.

La source est statique. Elle expose l’identité, la graine, les attaches et le repère de placement. La matière représente le stade été, à humidité locale faible par défaut. Les profondeurs et amplitudes sont des choix d’auteur vérifiables en mètres. Les mesures de la géométrie évaluée sont consignées dans le contrôle qualité.

Reproduire dans un espace de travail depuis la racine d’EVORIA avec Blender 5.2.1.

```powershell
rtk proxy D:/Applications/Blender/blender.exe --background --factory-startup --offline-mode --disable-autoexec --python-exit-code 1 --python Tools/Blender/Trees/produce_larch_hd.py -- --output .evoria-work/larix-hd-test01/Larix_HD_Work.blend
```

[Script de production](../../../../Tools/Blender/Trees/produce_larch_hd.py) · [Contrôle qualité](../../../validation/trees/EVORIA_Larix_Decidua_HD.md) · [Capitalisation](CAPITALISATION.md)
