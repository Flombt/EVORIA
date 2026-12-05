---
name: evoria-procedural-generation
description: >-
  Concevoir ou corriger un générateur déterministe de terrain, masques ou placements naturels d’Evoria, avec règles locales et retouches artistiques préservées.
---

# Génération procédurale d’environnements

Pour les modèles Blender réutilisables, sélectionner les sources approuvées dans le [registre des assets](../../../docs/ASSET_REGISTER.md#bibliothèque-blender-prête). Filtrer les [révisions exclues](../../../docs/ASSET_REGISTER.md#révisions-exclues-du-placement-procédural) avant de résoudre le chemin dans `ASSETS_3D_READY/`. Employer les identifiants et les profils de pose de la révision approuvée.

Pour un réseau d’eau, appliquer la sélection et les contraintes de gabarit et de pose du [catalogue approuvé WAT](../evoria-advanced-waterways-engineering/references/modular/assembly.md).

Pour un parcours naturel, consommer le [contrat TRL](../evoria-advanced-natural-trails-engineering/references/modular/assembly-contract.md). Sélectionner des profils et sources approuvés, partager les masques de passage avec NAT-12 et conserver une seule surface et un seul propriétaire par pose à la frontière des tuiles.

Les [profils de communauté](../evoria-biome-architecture/SKILL.md) portent la palette et les contraintes de station. Le [placement écologique](../evoria-ecological-placement-intelligence/SKILL.md) définit l’admissibilité locale, les emprises et les diagnostics consommés par le générateur.

Pour le modèle ou le module naturel, appliquer le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) aux repères de placement, variantes et données d’état. Pour une composition ou une montée en densité, appliquer le [budget cumulé, les LOD et le contrat de chunks](../evoria-advanced-visual-performance-engineering/references/assemblage-et-hdrp.md). Les étapes ci-dessous répondent à une demande de développement ou de réglage du générateur.

1. Sépare les entrées mesurables (hauteur, pente, humidité, ombre, proximité de l’eau) des interventions peintes (exclusions, densité locale, points imposés). Échantillonne dans un espace commun en mètres et versionne les règles avec la seed si des scènes dépendent de la sortie.
2. Utilise le bruit Perlin ou Simplex pour les gradients et l’agrégation, le Voronoi lorsque des zones distinctes conviennent, et un échantillonnage Poisson Disk lorsque la distance minimale entre individus compte. Pèse ensuite les espèces par affinité locale et réserve de la variabilité à la taille, l’orientation et l’assemblage.
3. Détermine le résultat dans un ordre stable. Donne des identifiants durables aux sorties et réserve l’écrasement aux instances détenues par le générateur. Teste la cohérence des marges lorsqu’une tuile peut être générée indépendamment.
4. Calibre les règles sur une parcelle représentative avant de monter en densité. Inspecte un aperçu des masques et des candidats refusés en cas de bandes, de vides ou de répétitions. Mesure le coût de génération, la quantité d’instances et le coût de rendu des résultats.

## Exemple et validation

Pour la lisière, réserve le chemin et les zones en eau, favorise les fougères humides à l’ombre, place les fleurs par groupes dans la prairie et contraints les rochers par la pente et la géologie. Régénère deux fois puis vérifie les positions, la séparation et la conservation d’une clairière peinte. [Implémenter et tester un placement déterministe](references/deterministic-placement.md)

Associe `evoria-terrain-worldbuilding` pour les cartes, `evoria-editor-tooling` pour l’aperçu et `evoria-vegetation-engineering` pour les espèces et le rendu. [API de bruit Perlin Unity](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/mathf/perlinnoise)
