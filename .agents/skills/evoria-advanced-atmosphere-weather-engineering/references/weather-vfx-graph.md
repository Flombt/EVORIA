# Particules météo dans Visual Effect Graph

| Entrée partagée | Utilisation |
|---|---|
| Position monde, enveloppe et seed | Emission régionale ou proche ancrée, variation déterministe au niveau de l’événement |
| Vent par couche et rafales | Dérive, rotation et transport, réglés par taille et masse visuelles |
| Taux au sol, phase et support | Impacts, neige soulevée, gouttes de canopée ou éclaboussures par type de matériau |
| Abri, immersion et confort | Atténuation de l’émission proche et réglage des effets visibles sans modifier la zone lointaine |

Utilise graphes réutilisables par famille pour pluie, neige, poussière, embruns et débris. Une source peut publier des propriétés exposées ou événements. Dimensionne par capacité, durée de vie, volume de spawn et rendu effectif. Calibre les collisions d’abord avec un plan ou un champ de hauteur. Les collisions profondeur caméra et le culling ont des limites hors vue. Pour un transfert d’eau, utilise le taux du système propriétaire. Les événements de particules représentent des impacts.

Distingue limites de simulation et bounds de culling. Prévois les volumes pendant le déplacement de caméra, l’origine monde locale et la façon dont l’effet se remet à fonctionner après culling. Profile pixels transparents et surimpression avant d’augmenter le taux GPU. Sur deux poses dont une abritée, vérifie la pluie visible à distance et l’impact à la sortie. Rejoue neige lente, pluie oblique, rafale et éclaboussures sous tuiles obliques. [Unity VFX Graph 17.6, bounds](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.6/manual/visual-effect-bounds.html), [VFX Evoria](../../evoria-vfx-graph/SKILL.md)
