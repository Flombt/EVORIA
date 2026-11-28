# Standards visuels des fluides d’Evoria

## Calibrer sur des vues identifiables

Utilise des références naturelles comparables en échelle, saison, lumière, substrat et angle. Note leur provenance pour l’équipe. Pour les observations Unity, fixe caméra, FOV, hauteur, cadence, exposition, tonemapping, résolution et anti-aliasing. Sur la première vallée, garde une vue à 1,65 m depuis la rive, une vue rasante qui montre le reflet, une vue haute qui montre les courants, puis la marche vers le bassin. Ajoute un profil de cascade et une vue à contre-jour quand l’effet est visible. Les gros plans de gouttes ou d’interface sont des vues de laboratoire, avec leur échelle indiquée. [Direction artistique Evoria](../../../../docs/ART_DIRECTION.md) · [Pipeline graphique](../../../../docs/GRAPHICS_PIPELINE.md)

| Dimension | À observer | Critère de réussite |
|---|---|---|
| Échelle et gravité | Largeur, vitesse des traceurs, dimensions des crêtes, taille des gouttes et silhouette | Les repères du terrain donnent une échelle régulière. Les mouvements changent avec le débit, la taille et le matériau. |
| Transparence et teinte | Fond, épaisseur, réfraction, diffusion, contraste et Fresnel | Le fond est lisible dans les faibles profondeurs claires. Les zones épaisses et troubles ont une réponse liée au trajet. |
| Interface et matière | Rive, bords de flaque, film et croûte | Le contact suit le relief et la géométrie. On distingue humide, submergé, solide et liquide selon le phénomène. |
| Mouvement | Courant, rides, tourbillons, jet, écume et brume | Les zones sources et le transport restent lisibles. Le mouvement évolue graduellement sous vent, pluie et variation de niveau. |
| Réflexion et lumière | Sortie de champ, contre-jour, ombres, caustiques et émission | Le repli garde un reflet ou un signal cohérent au pivot. L’illumination est cohérente sur les récepteurs et avec l’exposition. |
| Stabilité temporelle | Panoramique, approche, recul, LOD, accroupissement si disponible, passage de ligne d’eau | Le raccord et la phase tiennent en mouvement. Scintillement, popping et traînées restent sous le seuil visuel convenu. |
| Intégration | Végétation, humidité, sédiments, météo, audio et volume des effets | Les variations partagent une cause perceptible. Le lieu garde ses matériaux, variations et contrastes. |

Pour une chute, exige une lame qui part du rebord et se fragmente, de l’épaisseur visuelle et un foyer d’impact local. Pour un marais, varie turbidité et couverture. Pour la lave, observe température apparente, viscosité, croûte et fissures. Pour un océan, vérifie des vagues qui se transforment et un ressac relié au rivage. Pour une huile ou résine, compare épaisseur et forme sous une lumière qui révèle son interface.

## Prendre une décision à partir des preuves

Fige la lumière et l’exposition pour comparer deux matériaux. Pour un changement complet de météo, capture aussi l’état avant, le pic et le retour au calme avec horodatage. Enregistre une courte séquence native à vitesse réelle et au ralenti si le défaut est lié à un transitoire. Pour chaque défaut, consigne la position, l’instant, la qualité, le déclencheur et une capture qui permet de le reproduire. Vérifie dans le Player une fois le résultat intégré et dans le profil de repli prévu. Exige à la fois les preuves visuelles et les mesures de coût pertinentes pour le scénario. [Rapport d’essai](../assets/templates/fluid-validation-report.md) · [Cas de validation](validation-benchmarks.md)
