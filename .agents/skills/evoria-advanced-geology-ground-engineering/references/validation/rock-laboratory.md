# Rock & Ground Laboratory

Utiliser les essais de laboratoire et la qualification Unity pour une validation en environnement demandée. La source Blender courante suit les [vérifications essentielles](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#vérifications-essentielles).

Préparer une scène d’essai indépendante du jeu lors des futures productions. Réutiliser les conventions de caméra et de preuves du projet et le protocole de TreeLaboratory quand compatibles. Le studio blanc reste une scène ou collection séparée. Le laboratoire de géologie constitue une procédure et une grille de scénarios à matérialiser avec les assets demandés.

| Poste | Montage d’essai |
|---|---|
| Matières et géométrie | Échantillons côte à côte, tailles réputées égales contrôlées, lumière diffuse et rasante, repère de coupe, roche claire et sombre. |
| Sous-bois et pente | Parcelle à deux pentes, litière, rocher raccordé, racines et taxons choisis, positions de caméra près du sol et niveau des yeux. |
| Sentier et sol | Terre et gravier groupé, bords fondus, surfaces de marche, coupe d’horizons et talus. |
| Berge et immersion | Fond peu profond, source ou chute selon cas, niveau bas et haut, positions plongeantes/rasantes, traces, zone saturée et zone abritée. |
| Modules | Paroi, dalle, extrémités, scène de jonction et passage possible sous/au-dessus si réel. |
| Performance | Bloc et galets isolés, population réglable par taille, patch de gravier et parcelle mixte 30 × 30 m. |

Utiliser les réglages réellement lus dans le projet et les états de scène distincts. Caméra du projet comme base (hauteur documentée de 1,65 m et FOV horizontal de 90° pour Fondation), repère de 1 m, test proche 10–30 cm si accessible, vue à hauteur des yeux, mi-distance, panorama. Les distances sont des points de revue. Les seuils de LOD résultent de taille à l’écran et observations. Conserver caméra ou trajet en coordonnées, profil HDRP, exposition, lumière, état d’eau/météo et version des sources.

Pour chaque cas, consigner entrées, étapes, résultat attendu, défauts, preuve et statut. Choisir les scénarios utiles au type de fiche dans [RG-01 à RG-44](scenarios.md). Réutiliser les [contrats](../environment/contracts.md) et distinguer un fournisseur branché d’une entrée de test injectée. Exécuter les contrôles retenus dans les outils requis et relever les versions réellement utilisées. Capturer les réponses du projet et du Player selon le cas. Utiliser le [rapport reproductible](../../assets/validation-report.template.md).

Pour une revue uniquement documentaire, relever les preuves déjà présentes et garder les scénarios dépendant des futurs assets dans l’état « À exécuter ». Présenter séparément les résultats des contrôles de catalogue et de document. [Benchmarks](../unity/performance.md) · [Protocole visuel et géologique](visual-geological-audit.md)
