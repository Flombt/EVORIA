---
name: evoria-lighting-atmosphere
description: >-
  Régler rapidement la mise en lumière d’un plan fixe existant d’Evoria, pour une vue de référence de la Fondation ou de The First Valley.
---

# Mise en lumière d’un plan fixe

Pour éclairer ou auditer un asset naturel, appliquer les protections de matière et de présentation du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

Ouvre le [skill d’éclairage avancé](../evoria-advanced-lighting-engineering/SKILL.md) pour les standards, profils, capacités HDRP et diagnostics de transport lumineux. Pour un instant de référence dans une scène existante, suis la procédure courte ci-dessous.

1. Fige le point de vue, une exposition de comparaison et le scénario lumineux. Fixe direction du soleil, intensité et unités physiques, température de couleur et taille apparente. Établis la balance avec le ciel physique ou un HDRI documenté. Contrôle la lumière directe et la couverture des ombres avant les rebonds ou les rayons volumétriques.
2. Garde un matériau neutre pour comparer les zones d’ombre, les valeurs de la prairie et les hautes lumières. Vérifie la contribution du ciel, puis les sondes de réflexion et l’indirect diffus selon les besoins. Compare le rebond de la lisière et du sous-bois avec APV ou SSGI disponibles, en gardant les matériaux et l’exposition constants.
3. Fais évoluer l’atmosphère par hauteur et distance en préservant la proximité lisible et les silhouettes distinctes au loin. Pour des rayons sous la canopée, vérifie la géométrie qui arrête le soleil, la direction et la densité de la brume. Calibre l’effet par temps sec avant de l’intensifier sous un scénario météo.
4. Prends la fin d’après-midi comme base de The First Valley. À la demande, isole dans des variantes l’angle rasant et la température de l’aube, les ombres courtes du midi, la dominante diffuse du ciel couvert et la lumière décroissante du crépuscule. Chaque variante peut être évaluée indépendamment d’un cycle de journée.

## Exemple et validation

Traverse deux fois la lisière dans les deux sens. Compare les captures fixes sous-bois, clairière et belvédère. Si le sous-bois bouche alors que la prairie est exposée correctement, contrôle le rebond, les valeurs d’albédo et les ombres avant d’ajuster l’adaptation. Note le réglage du soleil, des sondes, de la brume et de l’exposition ainsi que le coût des nouvelles passes.

Associe `evoria-hdrp-rendering` pour l’activation des options de rendu et `evoria-post-processing` pour l’exposition et le tonemapping. [Manuel d’éclairage HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)
