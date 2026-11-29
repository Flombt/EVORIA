# Compétences Codex d’Evoria

Les compétences sont disponibles dans `.agents/skills/`. Chaque `SKILL.md` porte le nom, le déclencheur et le workflow de son domaine. Depuis un chat ouvert dans le dépôt, Codex peut sélectionner la compétence selon sa description. Pour l’invoquer directement, mentionner son nom, par exemple `$evoria-cinematic-camera`. [Découverte des compétences dans Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

À partir du livrable et du [jalon actif](ROADMAP.md), choisis une compétence principale et associe celles dont le domaine affecte la décision, l’intégration ou les vérifications. Les compétences associées ci-dessous sont des choix contextuels. Chaque compétence peut servir seule dans son périmètre, avec les [règles du dépôt](../AGENTS.md).

## Programmation et outils

| Compétence | Déclencheur et responsabilité | Compétences associées selon le besoin |
|---|---|---|
| [evoria-csharp-engineering](../.agents/skills/evoria-csharp-engineering/SKILL.md) | Composant runtime C#, cycle de vie, configuration sérialisée, événement ou allocation | `evoria-testing-debugging` pour le retest, `evoria-technical-architecture` pour une frontière de module |
| [evoria-hlsl-graphics](../.agents/skills/evoria-hlsl-graphics/SKILL.md) | Code HLSL, conversion d’espace, déformation de sommets ou défaut de passe | `evoria-shaderlab-materials` pour le graphe, `evoria-gpu-compute` pour un kernel |
| [evoria-shaderlab-materials](../.agents/skills/evoria-shaderlab-materials/SKILL.md) | Assemblage HDRP/Lit, variantes de matériaux, Mask Map, Shader Graph ou couches de surface | `evoria-photorealistic-assets` pour les cartes, `evoria-hlsl-graphics` pour une fonction |
| [evoria-gpu-compute](../.agents/skills/evoria-gpu-compute/SKILL.md) | Calcul GPU généraliste avec kernels, buffers, dispatch, transferts ou synchronisation | `evoria-performance-engineering` pour le gain mesuré, `evoria-procedural-generation` pour la référence CPU de placement |
| [evoria-python-automation](../.agents/skills/evoria-python-automation/SKILL.md) | Audit, rapport ou conversion de fichiers, traitement de masques et automatisation avec `bpy` | `evoria-blender-pipeline` pour les exports, `evoria-photorealistic-assets` pour les règles d’admission |
| [evoria-editor-tooling](../.agents/skills/evoria-editor-tooling/SKILL.md) | Inspecteur personnalisé, fenêtre d’outil, modification répétable de scène ou asset Unity | `evoria-procedural-generation` pour les règles de génération, `evoria-testing-debugging` pour la vérification |
| [evoria-config-build-tooling](../.agents/skills/evoria-config-build-tooling/SKILL.md) | Résolution de packages, Build Profile, script PowerShell/Bash ou GitHub Actions | `evoria-testing-debugging` pour la CLI, `evoria-github-versioning` pour la préparation du diff |

## Graphismes et environnement

| Compétence | Déclencheur et responsabilité | Compétences associées selon le besoin |
|---|---|---|
| [evoria-art-direction](../.agents/skills/evoria-art-direction/SKILL.md) | Charte visuelle, composition, références de biome, palette et échelles de lecture | `evoria-lighting-atmosphere` pour la lumière, `evoria-terrain-worldbuilding` et `evoria-vegetation-engineering` pour les formes |
| [evoria-hdrp-rendering](../.agents/skills/evoria-hdrp-rendering/SKILL.md) | Rendu actif, HDRP Asset, Frame Settings, profil, couverture des passes et plateformes | `evoria-post-processing` pour le signal final, `evoria-performance-engineering` pour le coût |
| [evoria-lighting-atmosphere](../.agents/skills/evoria-lighting-atmosphere/SKILL.md) | Soleil, ciel, rebond, ombres et diffusion dans le paysage | `evoria-hdrp-rendering` pour les options, `evoria-post-processing` pour l’exposition |
| [evoria-terrain-worldbuilding](../.agents/skills/evoria-terrain-worldbuilding/SKILL.md) | Topographie, heightmap, pentes, parcours, berges et masques environnementaux | `evoria-cinematic-camera` pour la marche, `evoria-water-simulation` pour le débit et le niveau |
| [evoria-procedural-generation](../.agents/skills/evoria-procedural-generation/SKILL.md) | Règles de distribution, seed, contraintes de voisinage, masques et retouches conservées | `evoria-terrain-worldbuilding` pour les entrées, `evoria-editor-tooling` pour l’aperçu et l’application |
| [evoria-vegetation-engineering](../.agents/skills/evoria-vegetation-engineering/SKILL.md) | Espèces, strates, matériaux de feuillage, réaction au vent, LOD et densité | `evoria-procedural-generation` pour le placement, `evoria-shaderlab-materials` et `evoria-hlsl-graphics` selon la déformation, `evoria-performance-engineering` pour le coût |
| [evoria-water-simulation](../.agents/skills/evoria-water-simulation/SKILL.md) | Placement et réglage des bassins, ruisseaux, berges et cascades | `evoria-terrain-worldbuilding`, `evoria-hlsl-graphics`, `evoria-vfx-graph` ou `evoria-environmental-audio` selon la section, `evoria-advanced-fluid-engineering` pour approfondir l’hydrodynamique ou l’optique |
| [evoria-advanced-fluid-engineering](../.agents/skills/evoria-advanced-fluid-engineering/SKILL.md) | Choix et validation d’une simulation ou d’un rendu physique pour l’eau, les liquides visqueux, les matières fondues, les changements de phase ou les gaz | `evoria-water-simulation` pour l’eau des paysages, `evoria-weather-environment` pour les états partagés, `evoria-gpu-compute` et `evoria-hdrp-rendering` si la réalisation les mobilise |
| [evoria-weather-environment](../.agents/skills/evoria-weather-environment/SKILL.md) | Vent commun, pluie, humidité, nuages et transition entre états environnementaux | Compétences des consommateurs modifiés, dont `evoria-vegetation-engineering`, `evoria-lighting-atmosphere`, `evoria-water-simulation` et `evoria-environmental-audio` |
| [evoria-vfx-graph](../.agents/skills/evoria-vfx-graph/SKILL.md) | Graphes de particules, impacts GPU, culling et budget d’un effet environnemental | `evoria-weather-environment` ou `evoria-water-simulation` pour le signal source, `evoria-performance-engineering` pour la mesure |
| [evoria-photorealistic-assets](../.agents/skills/evoria-photorealistic-assets/SKILL.md) | Sélection, licence, photogrammétrie, retopologie, textures et admission d’un asset | `evoria-blender-pipeline` pour la géométrie, `evoria-shaderlab-materials` pour l’import PBR et `evoria-github-versioning` pour les binaires |
| [evoria-blender-pipeline](../.agents/skills/evoria-blender-pipeline/SKILL.md) | Création ou préparation dans Blender, UV, baking, pivot et export vers Unity | `evoria-photorealistic-assets` pour l’admission, `evoria-python-automation` pour un export répété |
| [evoria-wildlife-animation](../.agents/skills/evoria-wildlife-animation/SKILL.md) | Rig, locomotion, contacts, transitions ou comportement visuel d’une espèce | `evoria-photorealistic-assets` pour la ressource, `evoria-terrain-worldbuilding` pour les appuis |
| [evoria-cinematic-camera](../.agents/skills/evoria-cinematic-camera/SKILL.md) | Caméra subjective, collisions, confort, caméra libre ou position de capture | `evoria-csharp-engineering` pour la logique, `evoria-testing-debugging` pour la régression |
| [evoria-environmental-audio](../.agents/skills/evoria-environmental-audio/SKILL.md) | Ambiance, spatialisation, zones de mixage, atténuation ou réverbération | `evoria-weather-environment` pour le temps, `evoria-water-simulation` pour les sources liées à l’eau |
| [evoria-post-processing](../.agents/skills/evoria-post-processing/SKILL.md) | Exposition, tonemapping, traitement de couleur, anti-aliasing ou effet de lentille | `evoria-lighting-atmosphere` pour vérifier l’éclairage, `evoria-hdrp-rendering` pour les options et overrides |

## Qualité et maintenance

| Compétence | Déclencheur et responsabilité | Compétences associées selon le besoin |
|---|---|---|
| [evoria-performance-engineering](../.agents/skills/evoria-performance-engineering/SKILL.md) | Mesure de Player, budget mémoire ou GPU, recherche et correction d’un goulot | `evoria-hdrp-rendering` pour les passes, `evoria-visual-quality-audit` pour la revue avant/après |
| [evoria-visual-quality-audit](../.agents/skills/evoria-visual-quality-audit/SKILL.md) | Revue du rendu, reproduction d’un artefact, classement et critères de retest | `evoria-cinematic-camera` pour les vues, compétence du système concerné pour une correction |
| [evoria-testing-debugging](../.agents/skills/evoria-testing-debugging/SKILL.md) | Reproduction de panne, tests Unity, diagnostic de scène ou Player | Domaine du défaut, `evoria-config-build-tooling` pour les packages et l’exécution CLI |
| [evoria-github-versioning](../.agents/skills/evoria-github-versioning/SKILL.md) | Préparation ou contrôle Git, GUID/.meta, LFS, conflits et intégration autorisée | `evoria-photorealistic-assets` pour les droits, `evoria-config-build-tooling` pour les workflows |
| [evoria-technical-architecture](../.agents/skills/evoria-technical-architecture/SKILL.md) | Répartition des responsabilités, contrats entre modules et migrations | `evoria-csharp-engineering` pour l’intégration, `evoria-documentation-management` pour les décisions |
| [evoria-documentation-management](../.agents/skills/evoria-documentation-management/SKILL.md) | Actualisation des guides, des décisions, des preuves ou de cet index | Compétence du domaine documenté pour vérifier les faits et les méthodes |

## Scénarios de sélection

| Demande | Compétence principale | Compétences associées et raison |
|---|---|---|
| Concevoir une forêt complète, composer les strates, générer le peuplement et atteindre une densité jouable | `evoria-vegetation-engineering` | `evoria-art-direction` pour la composition, `evoria-terrain-worldbuilding` pour les stations, `evoria-procedural-generation` pour les règles de placement, `evoria-shaderlab-materials` pour les feuilles, `evoria-lighting-atmosphere` pour la canopée et `evoria-performance-engineering` pour les budgets |
| Construire une cascade avec lame orientée en HLSL, brume d’impact et son localisé | `evoria-water-simulation` | `evoria-terrain-worldbuilding` pour la coupe, `evoria-hlsl-graphics` pour la surface, `evoria-vfx-graph` pour les impacts, `evoria-environmental-audio` pour le son et `evoria-performance-engineering` pour la charge près du pied |
| Représenter un front de lave qui ralentit et forme une croûte, puis vérifier la différence entre deux températures | `evoria-advanced-fluid-engineering` | `evoria-shaderlab-materials` pour croûte et émission, `evoria-hdrp-rendering` pour contrôler la contribution à l’éclairage |
| Optimiser Ultra quand la passe de réflexion devient coûteuse au bassin | `evoria-performance-engineering` | `evoria-hdrp-rendering` pour isoler les passes et `evoria-visual-quality-audit` pour comparer fidélité et stabilité |
| Fabriquer un matériau de roche moussue avec textures PBR et fonction personnalisée de mélange | `evoria-shaderlab-materials` | `evoria-hlsl-graphics` pour le mélange, `evoria-photorealistic-assets` pour les cartes et `evoria-art-direction` pour la cohérence avec le sous-bois |
| Corriger la libération du curseur lors d’une perte de focus | `evoria-cinematic-camera` | `evoria-csharp-engineering` pour le cycle de vie et `evoria-testing-debugging` pour les suites et le test du Player |
| Renommer un FBX existant et vérifier que le prefab garde sa référence | `evoria-github-versioning` | `evoria-editor-tooling` si l’opération implique un lot Unity, `evoria-testing-debugging` pour vérifier le prefab après réimport |

## Mettre à jour la bibliothèque

Fais évoluer une description quand le périmètre d’une compétence change et reporte la nouvelle condition dans cette page. Garde les workflows détaillés dans la compétence qui en a la charge et les conventions communes dans [AGENTS.md](../AGENTS.md). Après modification, vérifie le nom de dossier, les métadonnées YAML, les liens relatifs et la découverte dans Codex. Compare ensuite une demande qui doit activer la compétence et une demande voisine qui relève d’un autre domaine. [Format Agent Skills](https://agentskills.io/specification), [Contrôles du projet](VALIDATION.md#bibliothèque-de-compétences-codex)
