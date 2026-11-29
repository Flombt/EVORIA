# Registre des assets

| Ressource | Source et auteur | Conditions et récupération | Chemin |
|---|---|---|---|
| Scène, réglages et matériaux de la Fondation | Créés pour Evoria avec l’éditeur Unity | Contenu du projet livré dans le dépôt. Les droits de redistribution du projet relèvent de son propriétaire. | `Assets/_Project/Scenes/`, `Settings/`, `Environment/Materials/` |
| Cubes et colliders de la scène | Primitives natives Unity, Unity Technologies | Fournis par l’éditeur et référencés dans la scène. | `L_PrototypeValley.unity` |
| Ressources HDRP et shader `HDRP/Lit` | Unity Technologies, HDRP `17.6.0` | Le Package Manager résout le package avec Unity 6000.6.2f1. Les fichiers `LICENSE.md` et `Third Party Notices.md` du package décrivent ses conditions. | `Packages/com.unity.render-pipelines.high-definition` |
| Paramètres globaux et Volume par défaut HDRP | Générés par Unity à partir de HDRP `17.6.0` | Fichiers de configuration du projet, avec références aux ressources du package Unity. | `Assets/HDRPDefaultResources/` |
| Capture de la Fondation | Rendu de la caméra de la scène sous Unity HDRP | Preuve de validation du projet. Elle est versionnée avec la documentation. | `docs/images/prototype-valley.png` |
| Bannière GitHub d’Evoria | Kit média EVORIA fourni par le propriétaire du projet | Publication du JPEG pour la présentation du dépôt autorisée par le propriétaire. | [Bannière du README](media/EVORIA_GitHub_Banner_4x1.jpg) |

Les matériaux de test sont des teintes opaques éditables. Les meshes, textures, sons et animations externes seront ajoutés lors des jalons qui en ont besoin, après vérification de l’auteur, de la version, de la licence et du droit de placer le fichier source sur GitHub. Les assets soumis à une restriction de redistribution devront être référencés ici avec leur procédure d’acquisition et d’import.
