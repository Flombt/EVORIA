# Immersion, ligne d’eau et retour à l’air

## Mesurer deux seuils à partir du système de fluides

La surface, le courant, la profondeur et les propriétés optiques proviennent du système de fluides. Échantillonne le volume et la cote au point du moteur et à l’œil de la pose finale. Une profondeur aux appuis pilote marche dans l’eau ou état de flottabilité. Une distance signée de l’œil à la surface pilote la perception. Avec `d = y_œil - y_eau`, passe à immergé sous `-ε_entree` et de nouveau à l’air au-dessus de `+ε_sortie`, avec un maintien court si nécessaire. Rends persistante l’identité du volume entre deux échantillons valides. Si la source manque ou se décharge, bascule vers l’état de repli prévu et achève les sorties de Volume et de mixage. [Contrats des fluides](../../evoria-advanced-fluid-engineering/references/fluid-interactions.md)

| État | Perception et moteur |
|---|---|
| Sec et proximité | Réflexions et son spatial à la rive. Le profil de navigation conserve les limites du parcours. |
| Eau peu profonde | Modifie bruit de pas, amplitude de projections et vitesse locale si prévue. Les yeux gardent une vue aérienne. |
| Immersion partielle | La ligne d’eau peut occuper l’image. Échantillonne le masque réel par pixel pour la composition. L’audio et les états globaux utilisent l’hystérésis. |
| Immersion complète | Extinction dépendante du trajet, turbidité, lumière diffusée, particules et caustiques compatibles avec le milieu. |
| Sortie | Retire l’optique sous-marine et la contribution audio au rythme configuré. Une lentille photographique peut retenir des gouttes et traînées temporaires. |

## Choisir le rendu et les extensions

Commence par Underwater de HDRP Water si le type et la géométrie conviennent. Configure `Volume Bounds` pour une eau finie ou `Volume Depth` au large et vérifie Volume, brouillard, transparences et disponibilité du buffer. Pour une ligne à cheval sur l’écran, utilise masque de surface et profondeur d’entrée le long du rayon. L’hystérésis des états de mixage ne déplace pas la ligne d’eau. Compare eau claire de montagne et eau trouble en consignant absorption, diffusion et trajet. Des effets de sortie se fondent selon leur source et sont réinitialisés à la prochaine traversée. [Underwater HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/water-underwater-view.html) · [Optique des fluides](../../evoria-advanced-fluid-engineering/references/underwater-rendering.md)

Pour une extension de nage, le moteur décide entre déplacement de surface, immersion, remontée et propulsion 3D. Combine demande de vitesse, poussée ou cible de flottaison, traînée en vitesse relative et courant. Garde le comportement différent de la marche et les commandes stables. Exerce cette locomotion lorsqu’un jalon prévoit des parcours aquatiques. Les états de perception se testent aussi avec une caméra d’inspection sans engager ces mécaniques.

Fais osciller une surface autour de l’œil et rejoue au moins cinq entrées et sorties. Observe le masque par pixel, le compteur de transitions, le son, les gouttes et l’exposition. Si l’image native clignote alors que le mixage reste stable, inspecte ligne d’eau, volume et historique HDRP au franchissement. L’hystérésis du mixage s’applique à l’écoute. Le masque visible se vérifie dans le rendu. Teste disparition du volume, téléportation et changement de profil à l’interface. [Audio spatial](spatial-audio.md) · [Lentille](lens-droplets.md) · [Camera Laboratory](validation-benchmarks.md)
