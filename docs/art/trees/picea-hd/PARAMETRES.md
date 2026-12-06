# Réglages de l’épicéa dans Blender

Dans la scène `Picea abies HD · Authoring`, sélectionner `Anchor_Ground · Z up` dans l’Outliner et ouvrir **Propriétés de l’objet → Propriétés personnalisées**. Les mêmes réglages accompagnent la collection d’asset si elle est ajoutée dans un autre fichier Blender.

## Couronne

| Réglage | Maître | Effet |
|---|---:|---|
| Densité des aiguilles | 1 | Proportion des sites feuillés sur les axes établis et de l’année. Le bois porteur reste visible. |
| Rameaux secondaires | 1 | Nombre de modules latéraux supplémentaires. Les aiguilles, coussinets et prolongements de chaque module suivent sa présence. Les axes porteurs et les rameaux apicaux sont conservés. |
| Épaisseur des masses | 1 | Amplitude des angles des modules autour de leurs points d’insertion. La variation de réglage conserve le calibre des aiguilles de chaque module. |
| Graine de génération | 429137 | Modifie la rotation locale autour de l’axe des modules et préserve le point d’attache. Le script de production dispose aussi d’une graine de reconstruction qui régit les géométries et les sites. |
| Variations chromatiques | 1 | Intensité des variations procédurales de pigment au sein de chaque cohorte. |
| Rugosité des aiguilles | 0,43 | Rugosité de départ de la cuticule. Les jeunes tissus donnent une réponse un peu plus diffuse. |
| Microrelief de l’écorce | 1 | Intensité des pores, des fibres et du déplacement matériel fin. |
| Écailles soulevées | activé | Visibilité des lèvres supplémentaires formées en géométrie. |

## Printemps et été

**Proportion printanière** vaut **0,80** dans le maître. Descendre à **0** pour un état d’été, ou monter progressivement pour faire apparaître davantage de pointes tendres. Geometry Nodes choisit une palette de printemps ou d’été pour chaque module, d’après son emplacement et le rang de vigueur. Toute la cohorte terminale change ensemble. Les anciennes aiguilles conservent leurs nuances. Les deux états partagent la géométrie et les longueurs de l’année en cours. Les aiguilles printanières de l’année restent plus fines et dirigées davantage vers l’extrémité que les aiguilles établies.

**Longueur des jeunes pousses** vaut **0,64**. Réduire cette valeur pour rapprocher les aiguilles récentes du bout de l’axe âgé. Augmenter vers 1 pour allonger la nouvelle portion du rameau. La clé de forme allonge le jeune axe depuis son point d’insertion et déplace ses aiguilles avec leurs coussinets. Pour passer de pousses courtes et fraîches à un début d’été fourni, commencer avec une proportion printanière élevée et une longueur basse, puis baisser la part de vert tendre en allongeant les pousses. Les valeurs sont des commandes d’auteur, sans calendrier de croissance.

La [fiche technique](RAPPORT_TECHNIQUE.md) décrit les collections, les attributs de distribution et les matières. Le [contrôle qualité](../../../validation/trees/EVORIA_Picea_Abies_HD.md) indique ce qui a été rejoué après réouverture.
