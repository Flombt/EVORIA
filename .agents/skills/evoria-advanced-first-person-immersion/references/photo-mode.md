# Mode photo et caméra libre

## Séparer session de capture et exploration

À l’activation, mémorise état du rig, map d’entrée, pose, curseur, paramètres de caméra, Volume Mask et écouteur. Selon le besoin, crée une vue contrôlée par le mode photo ou donne une propriété exclusive à la caméra existante. Garde le corps du joueur dans une position valide. À la sortie, restaure les états en ordre déterminé. Recalcule une pose sûre si le lieu d’origine ou la scène a disparu. Pour l’inspection développeur, un vol libre simple peut être suffisant. Pour une photo, propose distance et limites de mouvement adaptées au cadre et à la carte.

| Contrôle | Paramètres et sauvegarde |
|---|---|
| Pose | Déplacement libre, lacet, tangage et roulis optionnel, transformations monde et cible |
| Projection | Capteur, focale, `Gate Fit`, champ dérivé, aspect du cadre et résolution cible |
| Mise au point et ouverture | Distance en mètres, f-number, verrouillage, autofocus optionnel et qualité de profondeur de champ |
| Exposition et optique | Mode HDRP actif, EV/compensation ou paramètres de caméra physique, lentille et filtres indépendants |
| Cadrage et interface | Grille configurable, rapport, masquage de l’interface, pose nommée et capture vérifiée |

Sauvegarde scène, version du profil, position, orientation (quaternion ou convention Euler), paramètres h/v du FOV ou optique physique, heure de scénario, météo, exposition et réglages du Player qui influencent le rendu. Conserve un chemin de restauration des versions et des réglages utilisateur. [Optique](physical-camera-optics.md) · [Format des vues Evoria](../../../../docs/GRAPHICS_PIPELINE.md#vues-et-parcours-de-référence)

## Geler, rendre et restituer

1. Choisis ce qui peut être gelé. Les producteurs qui s’appuient sur temps de jeu, temps non mis à l’échelle, horloges GPU et état météo peuvent évoluer différemment. Demande une politique de capture aux producteurs nécessaires. Un changement de `timeScale` seul ne fige pas tous les consommateurs. Si le temps est modifié, sauvegarde et rétablis la valeur et le rôle d’horloge du mode.
2. Pour une capture haute résolution, utilise `ScreenCapture.CaptureScreenshot` ou un outil compatible avec le cadrage et l’artefact souhaité. Garde le rig, les masques et l’interface dans l’état de capture jusqu’à la lecture de la dernière image voulue. Pour `CaptureScreenshotIntoRenderTexture`, attends la fin du rendu avant la copie, par exemple avec `WaitForEndOfFrame`. Si la lecture est asynchrone, garde la texture allouée jusqu’à l’achèvement. Vérifie ratio, résolution, couleur, interface et sortie de fichier. Un changement de qualité ou de taille peut réinitialiser l’historique de rendu. Mesure stabilité et convergence avant de retenir la prise. [CaptureScreenshot Unity 6.6](https://docs.unity3d.com/6000.6/Documentation/ScriptReference/ScreenCapture.CaptureScreenshot.html) · [Capture en texture Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/screencapture/capturescreenshotintorendertexture)
3. Pour Path Tracing, traite le chemin comme option photographique. Vérifie le support matériel, API, fonctionnalités HDRP, compatibilité de la scène et nombre d’échantillons. Aucune disponibilité sous Metal n’est déduite d’un succès DXR. Utilise la voie rastérisée de référence pour l’exploration et un repli photo si la capture n’est pas prise en charge. [Limitations Path Tracing HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/path-tracing-limitations.html)
4. Répète entrée, masquage, capture, retour à l’exploration et perte de focus. Vérifie aucun écrivain concurrent, retour des entrées et de l’écouteur et disponibilité des effets après retour. Pour un preset, recharge la pose dans une nouvelle session et compare le cadre sur le même ratio.

[Profils](camera-accessibility.md) · [Caméra dirigée](cinematic-camera.md) · [Tests](validation-benchmarks.md)
