# Données, génération et intégration des arbres

## Organiser les données par responsabilité

| Informations | Profils possibles |
|---|---|
| Taxon, observations, biomes et variantes | `TreeSpeciesDefinition` et `TreeGrowthProfile` avec provenance et statut des traits |
| Forme | `TreeRootProfile`, `TreeTrunkProfile`, `TreeBranchProfile` et `TreeLeafProfile` |
| Surface et temporalité | `TreeBarkProfile`, `TreeMaterialSet`, `TreeSeasonProfile`, `TreeHealthProfile` |
| Restitution et supports | `TreeWindProfile`, `TreeMicrohabitatProfile` et `TreeLODProfile` |

Commence avec un asset de définition et des groupes sérialisés. Extrais des `ScriptableObject` réutilisables quand plusieurs arbres en ont besoin. Les mesures d’espèce et d’individu restent lisibles, les limites et unités sont dans l’inspecteur et l’état de session réside par instance. Utilise l’[atlas JSON](../assets/atlas/tree-species.json) comme échange hors du Player. Les profils Unity sont à créer avec l’éditeur ou l’API. [Atlas](dendrology-species-atlas.md)

```mermaid
flowchart TD
    Atlas["Espèce, trait et provenance"] --> Graph["Graphe de croissance et ancres"]
    Terrain["Terrain, sol et station"] --> Graph
    Graph --> Bake["Maillages, LOD et supports"]
    Bake --> Runtime["Instance et pose de l’arbre"]
    Weather["Météo et états des fluides"] --> Runtime
    Runtime --> Habitat["Attaches publiées à la faune et aux effets"]
```

Le terrain possède topographie et matériaux de station, la météo possède vent et précipitation, les fluides possèdent niveaux et stocks. L’arbre calcule sa morphologie, pose et matière à partir de ces états. La faune choisit occupation et mouvement. Les échanges portent unités, repère, identifiant, version et disponibilité. Pour une attache mobile, conserve pose locale et identifiant de l’axe. Organise l’ordre de mise à jour sans boucle directe. [Terrain](terrain-root-integration.md) · [Météo](tree-weather-interactions.md) · [Faune](tree-wildlife.md)

## Générer et comparer

1. Donne au générateur version, seed, identifiant d’espèce et d’individu, stade, données de site et retouches. Dérive des sous-graines stables par axe ou catégorie avec un hachage défini. Le nom affiché et l’ordre des objets peuvent changer.
2. Construis un volume d’enveloppe, un graphe hiérarchique et des racines. Expose hauteur, diamètre, courbure, largeur, densité, port et microhabitats dans les plages du profil. L’aperçu met en évidence limite d’espèce et choix artistique. Fige les caractéristiques discriminantes lorsque la seed change.
3. Transforme en maillages, matériaux et supports pour vent, collision et faune. Génère LOD et pivots avec une convention stable. Pour un Hero Tree, protège les ancres sculptées, cicatrices, cavités et silhouette d’un remplacement automatique.
4. Réexécute avec les mêmes paramètres et compare signature géométrique ou structure du graphe, puis modifie une composante de seed. Renseigne versions d’outils pour la reproductibilité. Montre additions et remplacements avant d’écrire sous `Assets/_Project/`.

[Croissance](tree-growth.md) · [Blender](blender-tree-pipeline.md) · [Tree Studio](tree-laboratory.md)
