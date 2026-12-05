---
name: evoria-advanced-fluid-engineering
description: >-
  Concevoir, diagnostiquer ou valider la simulation et le rendu physique des fluides d’Evoria dans Unity 6 HDRP. Utiliser pour choisir un solveur, modéliser un écoulement ou des échanges entre milieux, ou régler l’optique de l’eau, des liquides visqueux, de la lave, des changements de phase et des gaz visibles.
---

# Ingénierie avancée des fluides

Pour créer ou corriger un modèle fluide, appliquer le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). Intégrer le mouvement, les repères et les paramètres physiques dans le `.blend`. Les interfaces avec les roches, sols et végétaux reprennent les données que chaque surface consomme.

Utilise [Eau des paysages](../evoria-water-simulation/SKILL.md) pour le placement et les réglages courants des bassins, ruisseaux, cascades et berges. Ouvre [Cours d’eau et hydrologie modulaire](../evoria-advanced-waterways-engineering/SKILL.md) pour les modules WAT, l’animation et les données de réseau, de niveaux et de raccordement. La compétence fluides porte les lois, propriétés, solveurs partagés et échanges entre phases.

## Choisir la représentation

1. Identifie le jalon, le milieu, l’échelle en mètres, les positions de la caméra, les forces dominantes et les interactions à reproduire. Choisis un observable discriminant comme l’évolution du niveau, la silhouette d’un jet, la visibilité du fond ou le délai de séchage. Si le travail touche Unity, relève les versions dans `ProjectVersion.txt` et `packages-lock.json`.
2. Essaie le dispositif le plus simple qui reproduit l’observable. Utilise les systèmes HDRP natifs quand ils répondent au besoin. Adopte une surface et un champ de courant pour un écoulement prédéfini, un heightfield pour les rides et un réseau de réservoirs pour les variations de stock et de débit global. Choisis une grille d’eau peu profonde si la répartition spatiale des niveaux et les chemins d’écoulement doivent réagir. Réserve les solveurs 3D aux volumes, obstacles ou interactions qui en tirent un bénéfice observable. [Comparaison des méthodes](references/fluid-dynamics.md)
3. Distingue le profil du fluide, l’état simulé et le rendu. Publie les champs et événements effectivement consommés avec unités, repère, cadence et comportement hors zone. Un orage fournit des conditions aux modules hydrologiques et visuels. Ses effets différés se lisent dans les états publiés par chaque producteur. [Profils](references/fluid-properties.md) · [Architecture et échanges](references/fluid-interactions.md)
4. Choisis le rendu selon l’interface et l’épaisseur visibles. Fixe la géométrie et l’éclairage, puis règle absorption, diffusion, indice, réflexion et détails de surface. Si le moteur cible est dans le périmètre, vérifie les variantes et le repli sur son API graphique. Avant de livrer une source Blender, appliquer l’[aperçu commun](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) avec `PREVIEW_FLUIDS` ou `PREVIEW_WATERFALL`. [Optique](references/fluid-optics.md) · [Intégration HDRP](references/hdrp-integration.md)
5. Compare une référence et le résultat dans les mêmes conditions. Vérifie les invariants que la méthode garantit et observe la vue rapprochée, la rive rasante et le parcours en mouvement. Consigne dans la source les mesures locales utiles. Pour une validation en environnement demandée, sélectionne les relevés Unity et les mesures Player qui répondent au cas. [Critères visuels](references/visual-quality-standards.md) · [Laboratoire et preuves](references/validation-benchmarks.md) · [Coûts](references/fluid-performance.md)

Au jalon Fondation, applique le périmètre de la [feuille de route](../../../docs/ROADMAP.md). Pour la première vallée, traite dans l’ordre les niveaux et l’optique du ruisseau et du bassin, la cascade et ses impacts, puis la pluie, l’humidité, les flaques, la brume et les gouttes sur la végétation. Mobilise les méthodes océaniques, thermiques, multiphasiques et visqueuses à mesure que les biomes en ont besoin.

Pour une mise en œuvre Blender, suivre la ligne **Cours d’eau, cascade, fluide** du [coordinateur professionnel](../evoria-blender-professional-toolkit/SKILL.md#selon-le-sujet). Choisir les exemples de solveur et d’optique en fonction du phénomène et de la géométrie mesurable.

## Charger les références selon l’intervention

| Question | Références à ouvrir |
|---|---|
| Quels paramètres et quelles lois pour ce milieu ? | [Propriétés, profils et familles](references/fluid-properties.md), [régimes et critères de sélection](references/fluid-dynamics.md) |
| Comment stabiliser une grille ou un changement de niveau ? | [Navier–Stokes, advection, projection, pas de temps](references/navier-stokes.md), [eau peu profonde et berges](references/river-hydrodynamics.md) |
| Quel solveur pour une surface libre ou une matière déformable ? | [SPH, PBF, FLIP, APIC et MPM](references/sph-pbf-flip-mpm.md), [compute et reconstruction](references/gpu-fluid-simulation.md) |
| Comment relier le relief à l’eau visible ? | [Rivières, lacs et marais](references/river-hydrodynamics.md), [cascades](references/waterfall-simulation.md), [océans et littoraux](references/ocean-rendering.md) |
| Comment faire réagir terrain et végétation à la pluie ? | [Précipitations](references/rain-precipitation.md), [flaques et humidité](references/puddles-wetness.md), [drainage et cycle hydrologique](references/hydrological-cycle.md), [végétation](references/vegetation-interactions.md) |
| Comment représenter une résine, un film, un gel ou de la boue ? | [Liquides visqueux](references/viscous-fluids.md), [rhéologie non newtonienne](references/non-newtonian-fluids.md), [capillarité](references/capillary-effects.md) |
| Comment représenter un changement thermique ou de phase ? | [Transferts thermiques et matières fondues](references/thermal-fluid-dynamics.md), [gel, fusion, évaporation et ébullition](references/phase-transitions.md) |
| Comment relier la surface, la lumière et la caméra ? | [Optique, reflets, films et caustiques](references/fluid-optics.md), [sous-marin](references/underwater-rendering.md), [écume, bulles et embruns](references/foam-bubbles-spray.md) |
| Comment faire circuler données et effets entre milieux ? | [Flottabilité, faune, collisions et mélanges](references/fluid-interactions.md), [érosion et dépôts](references/erosion-sedimentation.md), [vent et gaz](references/gaseous-fluids.md), [audio des fluides](references/fluid-audio.md) |
| Comment passer du prototype au Player ? | [HDRP](references/hdrp-integration.md), [performances](references/fluid-performance.md), [outils et diagnostic](references/fluid-debugging.md), [qualité visuelle](references/visual-quality-standards.md), [validation](references/validation-benchmarks.md) |

Pour une étude ou un rapport explicitement demandé, utilise la [fiche de conception](assets/templates/fluid-design-review.md) pour justifier le choix de méthode et le [rapport d’essai](assets/templates/fluid-validation-report.md) pour archiver les preuves. Le [profil d’eau](assets/templates/fluid-profile.json) fournit un exemple contrôlable par le [validateur de profil](scripts/validate_fluid_profile.py). Utilise le [contrôle de bilan de masse](scripts/check_mass_balance.py) sur un export de solveur quantitatif selon le [protocole du laboratoire](references/validation-benchmarks.md).
