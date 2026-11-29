# Choix de représentation des nuages

| Besoin | Point de départ |
|---|---|
| Voiles et formes hautes avec faible parallaxe | Cloud Layer HDRP. Le profil visuel peut servir une carte de couverture distante. |
| Couverture proche à épaisseur perceptible | Volumetric Clouds HDRP. Paramètre base et épaisseur, forme/érosion, cartes de contrôle et mode de qualité. |
| Forme singulière et bornée, comme une enclume scénique | Volume local ou extension si le contrôle natif donne une silhouette insuffisante. Compare les ombres, la passe et la cadence au natif. |

Dans HDRP 17.6, le vent horizontal de Volumetric Clouds s’exprime en km/h. Multiplie les m/s d’autorité par 3,6 avant adaptation. Lis le profil de vent à l’altitude de la couche. Ajuste l’orientation après vérification de la convention HDRP dans la scène. Pour représenter deux couches de vitesse distincte, vérifie les contrôles de Cloud Layer et la couche réellement rendue dans la configuration retenue. [Unity, Volumetric Clouds](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/volumetric-clouds-volume-override-reference.html), [Cloud Layer](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/cloud-layer-volume-override-reference.html)

Règle densité optique et forme à contre-jour, puis ombre interne et lumière diffuse. Étalonne la diffusion avant et l’approximation de diffusion multiple sur une silhouette éclairée et une partie à l’ombre. La propriété Temporal Accumulation Factor change le compromis bruit/traînées. Compare pivot rapide, retour caméra et passage de relief. Inspecte les nuages de nuit, l’occultation de la Lune et la [carte d’ombre](cloud-shadow-rendering.md) au sol.
