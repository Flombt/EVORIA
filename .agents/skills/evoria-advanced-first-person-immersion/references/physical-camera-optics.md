# Optique physique, mise au point et effets de lentille

## Paramètres optiques du mode photographique

Une caméra physique Unity relie capteur, focale, `Lens Shift` et `Gate Fit` à la projection. Pour un axe où la largeur utile est `d` et la longueur focale `f`, le champ idéal vaut `2 atan(d/(2 f))` sous projection symétrique. Choisis des unités identiques. La focale en mm et la distance de mise au point en m désignent des grandeurs différentes. L’ouverture `N = f/D` règle le diamètre utile du diaphragme et la profondeur de champ apparente. Si l’exposition utilise la caméra physique, l’ISO, l’ouverture et le temps d’obturation contribuent à la réponse. Vérifie ce lien dans l’override actif, et vérifie séparément le paramètre de flou de mouvement HDRP. [Physique de la caméra Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/cameras/physical) · [Exposure HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/reference-override-exposure.html)

### Profondeur de champ et flou de mouvement

- HDRP fournit les modes de mise au point `Off`, `Physical Camera` et `Manual Ranges`. Pour les plans photo, donne la distance de mise au point au propriétaire choisi, caméra ou Volume. Une mise au point automatique peut échantillonner plusieurs rayons dans une petite région, filtrer les couches et retenir une cible après un délai. Des colliders absents ou simplifiés, les plantes cutout et les VFX donnent des résultats différents de la profondeur rendue. Prévois mode manuel, verrouillage et temps de transition. Vérifie bords fins, objets proches et transparences. [Depth of Field HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Post-Processing-Depth-of-Field.html)
- Compare Motion Blur désactivé pour Human Vision et une variante cinématique. HDRP peut limiter séparément la composante de rotation ou de translation des vecteurs de mouvement caméra. Vérifie le cas d’un objet attaché à la caméra, la végétation animée, le bord de flou, le TAA et l’upscaler utilisé. Avec un pivot très rapide, conserve la lecture de la scène en limitant ou supprimant cette contribution. Une capture fixe se juge avec un historique convergé. [Motion Blur HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Post-Processing-Motion-Blur.html)

## Effets et contraintes

| Effet | Application |
|---|---|
| Lens Flare, reflets internes, contre-jour | Sources identifiables, occlusion, atténuation dans les lueurs et contrôle des apparitions à la limite du cadre. |
| Bloom et poussière de lentille | Reproduire une réponse de source brillante ou un masque photographique local. Calibrer avant et après tonemapping selon la passe. |
| Vignettage, distorsion géométrique et aberration chromatique | Réglages indépendants et modérés. Tester les contours proches des bords, l’ultrawide et les interfaces. |
| Gouttes, buée et traînées | État optique temporaire, renouvellement spatial et disparition progressive. Utiliser une intensité minimale ou nulle en exploration. [Gouttes optiques](lens-droplets.md) |
| Diffraction et bokeh | Formes de diaphragme et répartition du flou autour d’une source. Employer une représentation artistique maîtrisée si la diffraction visible est demandée. |

Verrouille exposition et éclairage au départ, puis compare un même plan et un travelling avec chaque effet désactivé et actif. Consigne profondeur de mise au point, focale, capteur, aspect, qualité et artefacts temporels. Évalue l’agrément selon l’usage et les préférences du joueur. [Mode photo](photo-mode.md) · [Intégration HDRP](hdrp-integration.md)
