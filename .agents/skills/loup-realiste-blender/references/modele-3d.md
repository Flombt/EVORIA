# Construction et validation du modèle 3D

## Mettre les références à l’échelle

Dans la scène métrique, fixe un repère de travail et documente-le. Convention proposée pour un nouveau fichier : animal tourné vers `+Y`, verticale `+Z`, plan sagittal `X = 0`, sol `Z = 0`. Donne aux objets de construction et au rig une échelle cohérente avant le skinning et l’attache des poils. Place les [repères anatomiques](anatomie-pelage.md#relevé-du-sujet) dans une collection affichable. Garde des vues orthographiques utiles de profil, de face, d’arrière et de dessus, ainsi que les caméras de comparaison nécessaires aux clichés choisis.

Crée un guide osseux simplifié à l’échelle. Représente séparément crâne, mandibule, axe cervical et rachis, thorax, pelvis, scapulas et axes des os des membres. Les pivots se placent aux centres articulaires. Le contour apparent du coude, du jarret et du poil se vérifie sur la peau. Pour l’épaule, la scapula dispose d’un mouvement propre sur la cage. Pour la mâchoire, établis l’axe à partir des fosses mandibulaires et vérifie l’occlusion sur la référence du crâne. Utilise un squelette de musée comme guide de structure et le sujet vivant pour le contour, le port et les tissus souples. [Squelette numérique de *Canis lupus*](https://www.eva.mpg.de/evolution/downloads/download-3d-skeletons-data/) · [Mesures des crânes de Yellowstone](mesures-crane-yellowstone.md)

Pour chaque superposition, commence par faire coïncider le plan du sol, l’orientation du tronc et les contacts visibles. Ajuste ensuite la perspective et la pose du modèle sur cette vue. Quand la focale ou la distance sont inconnues, consigne le réglage choisi et confirme les volumes avec une seconde vue. Travaille par écarts localisés en gardant une échelle commune. Un écart qui disparaît quand la caméra est ajustée relève de la projection. Un écart visible depuis plusieurs poses et angles appelle une correction du volume. Note les caractéristiques dont le contour ne peut être confirmé parce que le pelage ou le cadrage les masque.

## Sculpter sous le pelage

Commence par le bassin, le thorax et la tête en volumes simples. Organise le haut des membres autour de la scapula et du bassin. Construis ensuite la nuque, les flancs, le ventre, la croupe et l’axe de la queue. Vérifie de dessus la progression des largeurs du museau au crâne, aux épaules, au thorax, au ventre et au bassin. Contrôle de profil la continuité de la nuque, du garrot et du dos, puis le rythme sternum–ventre–aine. Révise de face le volume du poitrail, la largeur du museau et la proximité des appuis. Cherche les masses qui changent en pose avant d’ajouter des détails fins.

Sculpte la peau par-dessus ces masses avec des transitions souples aux zones mobiles. L’aisselle et l’aine gagnent un pli en compression et s’ouvrent progressivement en extension. La partie distale des membres garde des plans de tendons et d’os discrets. Calibre la finesse du carpe et du jarret sur le profil et sur la vue de face. Construis le volume de la queue autour d’un axe qui s’affine, puis ajoute l’épaisseur observée du pelage. Compare en vue 3D la peau seule et une version avec quelques guides de longueur pour vérifier combien de la silhouette vient des poils. [Carte du pelage](anatomie-pelage.md#carte-de-toilettage-et-de-densité)

| Zone de proximité | Géométrie à construire | Épreuve avant texturage |
|---|---|---|
| Yeux | Globes correctement assis dans leur orbite, cornée, paupières avec un bord en volume et commissures suivies par la peau | Vue de face puis de profil, rotation du regard et clignement complet. Le bord des paupières épouse la surface du globe. |
| Truffe et lèvres | Truffe en volume avec ailes, narines et cavité visible, lèvres avec épaisseur locale, raccord aux coussinets des vibrisses | Museau fermé puis entrouvert. Vérifie les volumes en lumière rasante et la liberté des commissures à l’ouverture. |
| Oreilles | Conque, revers et bord continu autour d’une base qui s’enfonce dans la masse du crâne | Une oreille orientée indépendamment vers l’avant puis vers le côté. Vérifie le profil de la conque et la flexion de sa base. |
| Cavité buccale | Dentition, gencives, palais, langue, joues intérieures et raccord des lèvres | Contrôle d’occlusion en fermeture, puis vues latérale et de face à plusieurs ouvertures. Repère les traversées dents–lèvres et dents–gencives. |
| Pattes | Doigts individualisés, griffes, coussinets dédiés et espace interdigital, raccordés à une surface qui se plie | En appui, observe l’écartement, le contact du coussinet principal et l’effet de la charge. En suspension, vérifie le roulement et les articulations des doigts. |

## Préparer le maillage qui sera animé

Retopologise la peau pour qu’elle suive la silhouette et la déformation. Prévois des boucles autour des yeux et de la bouche, des anneaux de support sur les articulations et un flux continu autour de l’omoplate, de l’aisselle et de l’aine. Oriente assez de géométrie dans le sens de la flexion au coude, au grasset, au jarret et à la racine de la queue. Éloigne les pôles à forte valence des zones qui se plient ou qui prennent la lumière en gros plan. Augmente la densité là où elle améliore une silhouette, la fermeture d’une paupière ou le maintien d’un volume. Un maillage de sculpture peut servir de référence de détail et le maillage déformable porte le rig. [Remaillage dans Blender 4.5](https://docs.blender.org/manual/en/4.5/modeling/meshes/retopology.html)

Dans la peau évaluée, contrôle les normales, les doublons, les faces dégénérées, les auto-intersections et les bords involontairement ouverts. Documente les ouvertures voulues et les interfaces entre pièces. Garde les dents avec leur arcade et la paroi interne de la bouche avec la déformation appropriée au crâne ou à la mandibule. Essaye une subdivision de contrôle et vérifie la silhouette avec et sans cette subdivision. Répartis les poids autour des articulations et inspecte une première série de poses. Si nécessaire, utilise des formes correctives ou un lissage correctif local et compare chaque solution en appui et en flexion. Préserve l’échelle et les dimensions des segments hors des déformations intentionnelles. [Modificateur Armature](https://docs.blender.org/manual/en/4.5/modeling/modifiers/deform/armature.html) · [Lissage correctif](https://docs.blender.org/manual/en/4.5/modeling/modifiers/deform/corrective_smooth.html)

Finalise la topologie, l’UV et les paramètres de lissage de subdivision avant l’attache générale du pelage. Si l’UV de texture doit utiliser plusieurs tuiles ou refléter des îlots, maintiens une carte UV d’attache dédiée avec des coordonnées uniques et un placement testé par le nœud d’attache. Contrôle une couture en gros plan sur une pose extrême. Si la surface d’attache change ensuite, reconstruis ou vérifie les racines depuis des poses déjà validées. [Gestion des courbes et des caches](blender-livraison.md#attache-couverture-et-matière) · [Outils UV de Blender](https://docs.blender.org/manual/en/4.5/modeling/meshes/editing/uv.html)

## Contrôle avant la fourrure complète

| Pose | Ce qui doit être vérifiable dans la vue 3D |
|---|---|
| Station neutre | Garrot mesuré jusqu’à la peau aux repères anatomiques, appuis symétriques si la pose l’est, silhouette cohérente de profil, de face et de dessus. Le contour du pelage se contrôle à part. |
| Antérieur tendu et antérieur chargé | Déplacement visible de la scapula, continuité du poitrail et de l’aisselle, conservation du volume du coude et des plans du carpe. |
| Rassemblement et extension des postérieurs | Volume de la cuisse, flexion du grasset et du jarret, séparation des pieds et maintien d’une ligne lisible de la croupe au bas de la patte. |
| Tête baissée et tête tournée | Compression du cou et de la peau des joues, base des oreilles lisible, continuité de la transition crâne–cou. |
| Gueule ouverte, regard de côté et clignement | Alignement des éléments rigides avec leur structure de support, yeux et paupières solidaires, commissures libres. |
| Queue tournée près d’une cuisse, oreille orientée | Raccord continu au corps, maintien de l’épaisseur locale, écart reproductible aux surfaces proches avant la mise en place des collisions de poils. |

Conserve les repères et les vues de contrôle dans le `.blend`. Dans `LIRE_MOI`, ajoute un tableau des cotes avec les valeurs cibles, les valeurs mesurées, les sources et les écarts. Indique pour chaque posture la vue d’inspection et la correction faite ou le problème encore observable. Poursuis le toilettage complet quand l’anatomie nue, la silhouette et la déformation passent ces contrôles.
