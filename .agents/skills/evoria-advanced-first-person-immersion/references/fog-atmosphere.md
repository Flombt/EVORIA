# Brouillard volumétrique et profondeur perçue

## Installer le phénomène dans le paysage

Dans HDRP, un Volume global peut fournir les réglages de brouillard de la scène. Un `Local Volumetric Fog` spatialise une densité dans un volume borné. Échantillonne les profils actifs sur la caméra, puis place les volumes locaux selon le relief, la lumière et les sources. Un Volume d’override et un objet de brouillard local remplissent des rôles distincts. Vérifie le masque de couches, la distance, les Frame Settings et les transitions effectives. [Volumétrie HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/local-volumetric-fog-volume-reference.html)

| Milieu | Disposition utile |
|---|---|
| Matin froid et fond de vallée | Couche basse avec gradient vertical et poches sur les creux, visible de près et au belvédère |
| Brouillard forestier | Densité et éclairage modulés selon couvert. Les rayons apparaissent depuis les zones lumineuses avec diffusion et ombres compatibles. |
| Brouillard côtier et dense | Portée cohérente avec mer et relief, transition progressive au passage de la zone. Conserver silhouettes et repères nécessaires à la navigation. |
| Brouillard associé à la pluie | Extinction et lumière diffuse avec rideaux de précipitation. Les gouttes proches restent des événements distincts. |
| Brume de cascade | Source locale et dynamique près de l’impact, advectée par le vent et en continuité avec les embruns. |
| Nuage traversé en altitude | Volume de densité défini avec zone d’entrée et sortie, éclairage et repli adaptés au biome. |

Pour un milieu homogène, une transmission approximative au trajet `d` vaut `exp(-σ_t d)` avec extinction en m⁻¹. Dans le cas d’un libre parcours moyen `ℓ`, `σ_t = 1/ℓ`. L’image comporte aussi lumière diffusée et couleur incidente. Pour un débordement ou rayons, règle fonction de phase, résolution volumétrique et participation des ombres dans les capacités de HDRP. Évalue les zones où volumes locaux se recouvrent. [Optique des milieux Evoria](../../evoria-advanced-fluid-engineering/references/fluid-optics.md)

## Vérifier en entrant et sortant

1. Borne chaque volume au support qui correspond à la source. Calibre masques de densité et fondu des bords dans l’espace. Utilise un fondu temporel si l’état météo change progressivement. Garde une zone d’observation où un obstacle proche demeure lisible.
2. Compare éclairage rasant et lumière diffuse, vue hors zone et traversée des frontières. Contrôle reprojection, traînées, damiers de froxels et découpe aux volumes en mouvement. Sépare exposition, densité et diffusion pendant le diagnostic.
3. Mesure près de la cascade, sur l’horizon et dans une zone sans volume actif. Compare réduction de distance, de résolution et des couches superposées. Le profil de confort peut réduire les effets de premier plan tandis que le brouillard spatial continue de donner la profondeur et la cohérence du lieu.

[Éclairage et atmosphère Evoria](../../evoria-lighting-atmosphere/SKILL.md) · [Intégration HDRP](hdrp-integration.md) · [Analyse des performances](camera-performance.md)
