---
name: evoria-advanced-first-person-immersion
description: >-
  Concevoir, régler ou valider la perception à la première personne d’Evoria sous Unity 6 HDRP. Utiliser pour la locomotion humaine, la composition des mouvements de tête, le confort configurable, les transitions météo ou sous-marines et les profils optiques ou cinématiques avancés.
---

# Immersion à la première personne

Pour les matériaux et états observés dans le parcours, utiliser les conditions de comparaison du [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

Pour une correction ciblée d’`ExplorationCamera`, un défaut de curseur, les collisions existantes, une inspection libre ou la sauvegarde d’un point de vue, commence par [Caméra subjective et prises de vue](../evoria-cinematic-camera/SKILL.md). Utilise ce guide pour concevoir une évolution de locomotion, composer des couches de mouvement ou relier le regard et la perception à plusieurs systèmes du paysage.

## Construire et vérifier une intervention

1. Lis le [jalon actif](../../../docs/ROADMAP.md) et relève la configuration effective. La Fondation utilise un corps invisible, les yeux à 1,65 m et un FOV horizontal de 90°. Le Player garde le contrôle direct du regard. [Rig existant et architecture cible](references/camera-architecture.md)
2. Identifie le signal et son propriétaire. Le moteur fournit vitesse réelle, contact et position. L’entrée fournit le regard. Météo, fluides, végétation et audio publient leurs états ou événements. Un seul compositeur produit la pose à partir d’une base neuve, applique les limites de confort et résout la marge aux obstacles. [Contrats environnementaux](references/environmental-camera-events.md)
3. Vérifie d’abord le parcours avec le profil Comfort et le réglage d’exposition de référence. Ajoute les couches une à une et conserve un réglage indépendant pour chacune. Human Vision guide l’exploration. Cinematic Lens est sélectionné pour des usages photographiques ou des plans dirigés. [Profils et préférences](references/camera-accessibility.md) · [Confort](references/motion-sickness-prevention.md)
4. Retrouve les versions dans `ProjectVersion.txt` et `packages-lock.json` avant de choisir une API. Si un Volume, le système Water ou un effet HDRP couvre le besoin, compare-le avant une passe personnalisée. Mesure sur la cible au ratio, à la cadence et au profil attendus. [HDRP](references/hdrp-integration.md) · [Performances](references/camera-performance.md)
5. Rejoue l’entrée, le trajet et les transitions sur une scène identifiée. Compare les traces et regarde le mouvement dans Unity ou le Player avant une conclusion visuelle. Note les preuves et l’API ou le matériel encore à tester. [Camera Laboratory](references/validation-benchmarks.md) · [Diagnostic](references/debugging-tools.md)

Après validation du socle, privilégie marche et course, accélération et freinage, contact sur relief, bob et sway discrets, secousses événementielles, exposition, pluie, brouillard, accessibilité et inspection libre. Les biomes futurs déclenchent les extensions de nage, météo extrême, végétation et optique. Le [plan d’évolution](references/camera-architecture.md) garde ces étapes compatibles avec le [périmètre de la Fondation](../../../docs/ROADMAP.md).

## Choisir les références utiles

| Intervention | Références |
|---|---|
| Découper le rig, régler la marche, la course ou la posture | [Architecture](references/camera-architecture.md), [contrôleur](references/first-person-controller.md), [locomotion humaine](references/human-locomotion.md) |
| Diagnostiquer contact, pente, marche, plafond ou clipping | [Terrain et matières](references/terrain-adaptation.md), [collisions du corps et des yeux](references/collision-management.md) |
| Caler des mouvements secondaires sur les pas et la physique | [Head bob](references/head-bobbing.md), [sway](references/camera-sway.md), [shake](references/camera-shake.md), [ressorts et amortissement](references/inertia-spring-damping.md), [respiration](references/breathing-simulation.md) |
| Gérer souris, manette, remappage, focus ou confort | [Entrées](references/input-system.md), [accessibilité](references/camera-accessibility.md), [prévention de l’inconfort](references/motion-sickness-prevention.md) |
| Régler FOV, exposition, mise au point ou lentille | [FOV](references/dynamic-field-of-view.md), [vision humaine](references/human-vision.md), [optique physique](references/physical-camera-optics.md), [gouttes optiques](references/lens-droplets.md) |
| Contextualiser une météo depuis les yeux du joueur | [Pluie et abris](references/rain-immersion.md), [neige, blizzard et grêle](references/snow-blizzard.md), [brouillards](references/fog-atmosphere.md), [vent et orages](references/wind-storms.md), [poussières et pollen](references/dust-sand-particles.md), [chaleur et mirages](references/thermal-effects.md) |
| Franchir une berge ou un volume d’eau | [États d’immersion et vision sous-marine](references/underwater-vision.md), [optique de sortie](references/lens-droplets.md) |
| Relier la caméra à un autre système | [Végétation](references/vegetation-interactions.md), [événements et état partagé](references/environmental-camera-events.md), [pas](references/footstep-system.md), [audio spatial](references/spatial-audio.md) |
| Préparer un cadrage, une capture ou une trajectoire dirigée | [Mode photo](references/photo-mode.md), [cinématique et vidéo](references/cinematic-camera.md) |
| Examiner le chemin de rendu ou établir une preuve | [Intégration HDRP](references/hdrp-integration.md), [performances](references/camera-performance.md), [outils](references/debugging-tools.md), [32 scénarios d’essai](references/validation-benchmarks.md) |

Renseigne la [fiche de conception](assets/templates/camera-design-review.md) et le [rapport d’essai](assets/templates/camera-validation-report.md). Les exemples [C# de projection et d’amortissement](assets/examples/CameraMotionMath.cs) et [HLSL de distorsion bornée](assets/examples/CameraLensDistortion.hlsl) s’adaptent au rig et à la passe réels. Le [comparateur de traces](scripts/compare_camera_traces.py) contrôle deux relectures à des repères communs.
