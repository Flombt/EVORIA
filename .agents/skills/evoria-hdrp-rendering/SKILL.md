---
name: evoria-hdrp-rendering
description: >-
  Configurer ou diagnostiquer le pipeline HDRP d’Evoria, ses assets, Frame Settings, Volumes, passes, profils de qualité et fonctionnalités par plateforme.
---

# Rendu Unity HDRP

Pour qualifier la réponse des assets naturels aux sources de la scène, appliquer la matrice de vérification du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Identifie le Render Pipeline Asset actif via Graphics et Quality, les Global Settings du projet, puis les Frame Settings par type de caméra et les éventuels overrides. Contrôle la caméra, le masque de Volumes et le profil qui fournit chaque effet. Une option disponible dans l’interface doit aussi être prise en charge à tous les niveaux pertinents.
2. Pars de la scène de référence en rastérisation. Évalue de façon isolée les sondes et SSR pour la réflexion, APV et SSGI pour le diffus indirect, puis l’occlusion ambiante, les ombres de contact et les decals pour leurs contributions propres. Compare la brume au volume de base et mesure résolution, distance et reprojection. Inspecte les passes réelles si un effet semble inactif.
3. Donne à High et Ultra une configuration jouable comparée sur les mêmes vues. Utilise Ultra comme repère visuel et Cinematic pour les captures qui ont besoin d’un coût supérieur. Documente pour chaque qualité la résolution, les distances, les passes et les replis. Vérifie le rendu avec le ray tracing désactivé. Évalue DXR et Path Tracing séparément sur les plateformes et conditions que la version installée prend en charge.
4. Justifie l’activation d’un effet par une vue qui montre sa contribution et une mesure dans le Player. Répète la comparaison pendant une marche ou un panoramique pour les effets temporels. [Profils, replis et protocole](../../../docs/GRAPHICS_PIPELINE.md)

## Exemple et validation

Pour un reflet incomplet au bassin, fixe cadrage et lumière, inspecte les passes d’eau et de réflexion et compare les sondes seules à l’ajout de SSR. Fais sortir une rive du champ pour caractériser la couverture screen-space. Accepte le profil lorsque le rendu tient dans les vues prévues, le repli reste cohérent et le delta GPU est consigné pour le build et l’API utilisés.

Associe `evoria-lighting-atmosphere` pour la conception lumineuse, `evoria-post-processing` pour le signal final et `evoria-performance-engineering` pour le coût. [Manuel de HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)
