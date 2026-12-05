---
name: evoria-wildlife-animation
description: >-
  Préparer ou régler la faune animée d’Evoria pour les rigs, clips, Blend Trees, trajectoires, contacts au sol et réactions simples dans son habitat.
---

# Faune et animation animale

Pour un animal ou un insecte, suivre le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, travailler anatomie, échelle, rig, matériaux et clips éditables dans le `.blend`. Préparer l’[aperçu Blender](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) et inspecter dans la timeline les appuis, articulations et transitions utiles.

## Animation dans Unity sur demande

1. Choisis une espèce et un habitat lisibles depuis le parcours. Vérifie l’échelle, les clips et les droits d’utilisation. Pour une morphologie animale, examine le rig Generic, sa racine et la correspondance entre os et mesh. Ajoute Animation Rigging seulement si un contact ou une contrainte mesurable le justifie et que la version est compatible.
2. Avec Animator et Blend Trees, assemble repos, observation et locomotion, puis les réactions courtes utiles à l’espèce. Associe les allures à des vitesses mesurées. Choisis qui pilote la translation et l’orientation entre root motion et code de locomotion. Vérifie les transitions sur les phases où les pattes touchent le terrain.
3. Pour un cerf ou un lapin, compare la longueur de foulée à la vitesse et contrôle la pente, les rotations, l’appui et le mouvement de tête. Pour un oiseau ou un papillon, teste un changement de vitesse et de cap avec silhouette lisible. Pour des insectes ou poissons, limite le détail aux distances où l’espèce ou le mouvement sont perceptibles.
4. Place les trajectoires avec des contraintes simples de terrain, d’abri et de distance d’observation. Réduis la cadence des mises à jour éloignées selon le budget et vérifie le retour en visibilité. Les autres comportements se conçoivent au jalon de faune correspondant.

## Exemple et validation

Teste un cerf en lisière qui observe puis traverse une pente. Observe le profil pendant la lecture et compare le mouvement du corps aux points d’appui. Un pied qui glisse sur un sol régulier demande d’abord une comparaison vitesse–cycle, une pose qui saute demande l’inspection des coupes, couches et transitions. Pour un essai Unity demandé, vérifie les journaux Animator et le coût des instances si pertinent.

Associe `evoria-photorealistic-assets` pour le rig et le mesh, `evoria-terrain-worldbuilding` pour les appuis et `evoria-performance-engineering` pour la densité. [Blend Trees Unity](https://docs.unity.com/en-us/engine/6000.6/manual/animation-section/animation-mecanim/animation-animator-controller/animation-state-machines/animation-blend-trees)
