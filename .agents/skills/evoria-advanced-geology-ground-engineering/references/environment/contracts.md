# Interfaces entre géologie et systèmes EVORIA

## Points d’appui observés

La copie inspectée contient `L_PrototypeValley`, `TreeLaboratory`, `ExplorationCamera` et ses réglages, des builders éditeur d’arbres et des ressources HDRP. Les Skills terrain, atmosphère et fluides documentent les propriétaires et signaux. Leurs contrats ci-dessous sont une interface de production à rapprocher du code de la révision utilisée. Les champs météo/fluide/son de surface et leurs liaisons géologiques restent à confirmer en scène. [Architecture](../../../../../docs/ARCHITECTURE.md) · [Flore et interfaces](../../../evoria-advanced-forest-flora-engineering/references/project-integration.md)

| Propriétaire | La géologie lit | La géologie publie ou associe |
|---|---|---|
| [Terrain](../../../evoria-terrain-worldbuilding/SKILL.md) | Hauteur m et normale monde, pente, type de surface, épaisseur de sol m, proximité de l’eau, emprises et exclusions disponibles | Matière parent, emprise et axes, ancrages, profondeur m, paramètres de scatter, masques de raccord, surfaces de modules |
| [Fluides avancés](../../../evoria-advanced-fluid-engineering/SKILL.md) et [eau](../../../evoria-water-simulation/SKILL.md) | Niveau local m, profondeur m, direction et vitesse m/s, zones de dépôt, état submergé et validité, horodatage s | Obstacles, profil de chenal et points d’entrée/sortie en m, rugosité visuelle, matériau et masque de contact |
| [Atmosphère avancée](../../../evoria-advanced-atmosphere-weather-engineering/SKILL.md) et [météo](../../../evoria-weather-environment/SKILL.md) | Humidité et wetness bornées si fournies, pluie et neige avec unités du fournisseur, température °C, abri et vent m/s, horloge commune | Facteurs de rétention et exposition par matière, masques d’interface, capacités de réponse visuelle |
| [Arbres](../../../evoria-advanced-tree-ecosystem-engineering/SKILL.md) et [flore](../../../evoria-advanced-forest-flora-engineering/SKILL.md) | Géométrie des racines et attaches, couvert, instances et taxons choisis | Zones d’appui, exclusions de roche pleine, poches de sol, pentes, exposition locale et nature du substrat |
| [HDRP](../../../evoria-hdrp-rendering/SKILL.md) et [éclairage avancé](../../../evoria-advanced-lighting-engineering/SKILL.md) | Lumière, exposition, Volume, pipeline actif, options de shaders et d’eau, capacités par cible | Cartes PBR, variantes de qualité et paramètres de matériau et de structure |
| [Caméra](../../../evoria-cinematic-camera/SKILL.md) et [immersion](../../../evoria-advanced-first-person-immersion/SKILL.md) | Hauteur, FOV, position, capsule, seuils de marches/pentes et trajectoires | Proxies jouables et mesures d’obstacles, vues de validation aux distances utiles |
| [Audio](../../../evoria-environmental-audio/SKILL.md) | Convention de détection de sol et de mélange si disponible | Tags conceptuels roche sèche/mouillée, gravier, sable, terre, litière, boue, mappés aux tags réels |
| [Performance](../../../evoria-performance-engineering/SKILL.md) | Cible, qualité, budget, temps de trame et scénario comparatif | Tailles de meshs, texture, groupes de culling, métriques et LOD du matériau et de la scène |

## Validité et cadence

Échantillonner au point de contact et dans le même espace monde en mètres. Utiliser le même datum pour eau, terrain, rochers et sommets. Documenter la convention de vecteurs, les unités, la date de mesure, la version de fournisseur, la cadence et l’intervalle de validité. Exposer un instantané lecture seule pour consommateurs et signaler un champ absent. Un niveau d’eau invalide n’est pas une eau à altitude zéro. Une intensité normalisée n’est pas une quantité de pluie en mm/h.

Lire la dernière valeur valide au branchement ou à la réactivation. Grouper la mise à jour des paramètres globaux. Limiter les variantes locales aux zones observables. Le matériau n’écrit pas les stocks du fournisseur. Contacter C#/éditeur, ShaderLab, HLSL ou compute selon le contrat réellement requis et seulement sur API résolue. [C#](../../../evoria-csharp-engineering/SKILL.md) · [HLSL](../../../evoria-hlsl-graphics/SKILL.md) · [Compute](../../../evoria-gpu-compute/SKILL.md)

## Valeurs de test

Quand un fournisseur manque, isoler une interface d’essai et injecter des valeurs déclarées `laboratory`, avec emplacement, séquence et durée. Exemple — deux niveaux d’eau mesurés dans le même repère et un instant sec/humide, contrôlés par les scénarios RG-25 et RG-26. Fallback stable sec sans niveau d’eau quand la propriété est absente, à discuter pour chaque scène. Consigner ce qui a été réellement branché. Réserver les responsabilités de solveur, vent, saison et météo au système propriétaire. [Profil](../../assets/map-profile.template.json) · [États](water-weather-and-erosion.md)
