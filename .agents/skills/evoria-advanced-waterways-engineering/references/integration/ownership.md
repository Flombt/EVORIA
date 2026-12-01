# Responsabilités et interfaces

Attribuer à chaque mesure un fournisseur, des unités, un référentiel, un temps et un statut. Un fournisseur absent retourne une absence explicite. Pour un essai, injecter un fournisseur marqué `Laboratory` et versionner l’entrée. Le profil de rendu consomme l’état du domaine et conserve la même topologie lorsqu’on change l’heure ou la météo.

| Fournisseur | Donnée ou responsabilité | Usage WAT |
| --- | --- | --- |
| [Fluides avancés](../../../evoria-advanced-fluid-engineering/SKILL.md) | Densité, viscosité, tension, phases, transport, solveurs et couplage | Choisir le modèle et les conditions aux limites, documenter sa validité. |
| [Eau des paysages](../../../evoria-water-simulation/SKILL.md) | Placement, évaluation et réglage d’eau dans une scène existante | Appliquer une surface ou un prefab disponible sans rédiger de nouveau contrat. |
| Voies d’eau | Taxonomie WAT, ports, sections, pose, réseau, débit et niveau, profil d’eau local, critères de raccord | Fiches, contrats, animation, validation en chaîne et interface de requête. |
| [Terrain](../../../evoria-terrain-worldbuilding/SKILL.md) et [procédural](../../../evoria-procedural-generation/SKILL.md) | Relief et mutations autorisées, placement et orchestrateur de la carte | Fournir relief, datum, contraintes, hydrologie approuvée et zones verrouillées. |
| [Géologie](../../../evoria-advanced-geology-ground-engineering/SKILL.md) | Lithologies, galets, graviers, sable, sol, racines minéralisées le cas échéant, contacts et éligibilité | Reprendre les matériaux et solides autorisés. Publier niveau, mouillage et conditions de dépôt. |
| [Flore](../../../evoria-advanced-forest-flora-engineering/SKILL.md) et [arbres](../../../evoria-advanced-tree-ecosystem-engineering/SKILL.md) | Anatomie, matériaux, saisonnalité, attaches, modèles et colliers racinaires | Mettre à disposition immersion, niveau, courant, vagues, vent exposé et ancrages compatibles. |
| [Atmosphère avancée](../../../evoria-advanced-atmosphere-weather-engineering/SKILL.md) et [météo d’environnement](../../../evoria-weather-environment/SKILL.md) | Pluie, vent, température, pression météo, états neige, temps environnemental | Consommer les champs datés et convertir une seule fois les apports efficaces. Les phases relèvent des fluides. |
| [Éclairage](../../../evoria-advanced-lighting-engineering/SKILL.md) | Soleil, lune, ciel, exposition, ombres et transport lumineux | Publier des propriétés optiques et moduler les effets selon lumière et géométrie réelles. |
| [Immersion](../../../evoria-advanced-first-person-immersion/SKILL.md) et [caméra](../../../evoria-cinematic-camera/SKILL.md) | Perception, exposition caméra, locomotion et transitions sensorielles | Lire la requête d’immersion et les volumes. |
| [Audio](../../../evoria-environmental-audio/SKILL.md) et [faune](../../../evoria-wildlife-animation/SKILL.md) | Événements et mixage, comportement et animations des organismes | Publier zones d’impact, vitesse, profondeur, température et limites du milieu. |
| [HDRP](../../../evoria-hdrp-rendering/SKILL.md), [HLSL](../../../evoria-hlsl-graphics/SKILL.md), [ShaderLab](../../../evoria-shaderlab-materials/SKILL.md), [VFX](../../../evoria-vfx-graph/SKILL.md), [compute](../../../evoria-gpu-compute/SKILL.md) et [C#](../../../evoria-csharp-engineering/SKILL.md) | Implémentation spécialisée et diagnostic | Prouver la version et le coût du composant avant de retenir un backend. |
| [Blender](../../../evoria-blender-pipeline/SKILL.md), [performance](../../../evoria-performance-engineering/SKILL.md), [audit](../../../evoria-visual-quality-audit/SKILL.md) et [tests](../../../evoria-testing-debugging/SKILL.md) | Sources DCC, preuve d’import, coût et protocole de contrôle | Qualifier source Blender, caches et vue 3D. Documenter une intégration Unity si elle est demandée. |

## Publication des données

- Hydrologie publie l’ID du corps d’eau, l’instant, le niveau moyen au datum du projet, le débit signé et la section avec méthode et limites. Le backend de surface ajoute hauteur déplacée, normale et validité selon sa propre résolution.
- Météo fournit les forçages. Attribuer une seule fois chaque entrée de pluie ou fonte à un bassin contributif, en séparant le transfert en débit de l’effet immédiat des gouttes.
- Les plantes enracinées se déforment depuis leurs attaches. Les plantes libres suivent le courant avec leurs paramètres d’écologie. L’audio lit intensité et exposition par zone et reçoit la pluie générale du fournisseur météo.
- Enregistrer la provenance de l’état (`Measured`, `Calibrated`, `Illustrative` ou `Laboratory`), la date, la durée de validité et le niveau de confiance. Pour les représentations visuelles seuls les observables effectivement simulés peuvent être publiés comme mesures.

Le [standard commun](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md) définit les couches et les exports de jeu. Le [standard WAT V2](../production/physics-first.md) définit la production Blender. Pour les données minimales d’un module, ouvrir le [contrat des ports](../modular/ports-and-profiles.md).
