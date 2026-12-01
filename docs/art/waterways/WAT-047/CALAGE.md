# WAT-047 — Calage avant modélisation

Banc métrique de cascade sur seuil. Le repère Unity a X transversal, Y vertical et +Z vers l’aval. Le pivot fixe est l’axe du port amont à la cote de référence Y = 0 m. Blender traduit les axes en (X, Z aval, Y vertical). Les deux positions de raccord sont à Z = 0 m et Z = 1,80 m. La lèvre est à Z = 0,40 m, sur un seuil à Y = −0,0645 m.

| Grandeur | Nominal | Étiage |
| --- | ---: | ---: |
| Débit stationnaire (m³/s) | 0,060 | 0,018 |
| Largeur mouillée aux ports (m) | 0,60 | 0,46 |
| Cotes d’eau IN et OUT (m) | +0,115 / −0,500 | +0,060 / −0,525 |
| Cotes de lit IN et OUT (m) | −0,085 / −0,700 | −0,085 / −0,700 |
| Cote et largeur active à la lèvre (m) | 0,000 / 0,600 | −0,030 / 0,430 |
| Vitesse horizontale à la lèvre (m/s) | 1,55 | 1,22 |
| Chute libre (m) | 0,500 | 0,495 |

La ligne d’eau perd 0,115 m, ou 0,090 m à l’étiage, sur les 0,40 m d’approche. La vitesse augmente selon l’interpolation linéaire de son carré, avec une perte de charge positive dans le banc. La lame suit une parabole sous 9,81 m/s². Son épaisseur perpendiculaire au courant vaut Q/(largeur × vitesse). L’impact de référence est le passage de la face supérieure moyenne à la cote du bassin. L’écume réagit après 45 ms. Cet intervalle est un réglage d’effet à vérifier sur la chronologie. L’exutoire OUT est la coupe Z = 1,80 m. Il remet le débit au voisin aval du banc en régime permanent. L’emprise mouillée est la somme des trapèzes des six sections du bassin. Le saut entre lèvre et intersection de référence est réservé à la lame, avec interdiction de raccorder un segment horizontal.

Critères fixés avant production. Les écarts maximaux au raccord sont 5 mm de position et de cote d’eau, 10 mm de fond et de largeur, 0,005 m² de section, 0,002 m³/s de débit, 0,04 m/s de vitesse et 2° d’orientation. La trajectoire admet 12 mm, son épaisseur 4 mm et la chronologie une image à 30 i/s (34 ms). Vérifier les deux régimes. Étudier l’intervalle 0,25–0,75 m par calcul de sensibilité, avec essais visuels sur les deux chutes nominales ci-dessus. La taille du bassin d’essai vient de ses sections, à une échelle inférieure à la plage indicative WAT-062.

Le seuil, l’approche et le bassin voisins sont des éprouvettes originales de la production WAT-047. Les fiches GEO-143, WAT-014 et WAT-062 sont au statut Planned. Leurs contrats guident les interfaces de laboratoire. L’intégration aux trois futurs assets reste à éprouver. Aucun débit de terrain ni régime de fragmentation n’est déduit des photographies.

[Données SI](../../../../ArtSource/Waterways/WAT-047/WAT-047.hydraulics.json) · [Guide des chutes](../../../../.agents/skills/evoria-advanced-waterways-engineering/references/modeling/waterfalls.md)
