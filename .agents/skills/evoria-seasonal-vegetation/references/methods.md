# Fenêtres biologiques et états des organes

## Définir la fenêtre du taxon et sa portée

Lire [phénologie et climat](../../evoria-advanced-atmosphere-weather-engineering/references/vegetation-phenology.md) puis la [fiche anatomique](../../evoria-advanced-forest-flora-engineering/references/anatomy-phenology.md) ou celle de l’arbre. Renseigner taxon, population, région, altitude et station, provenance, phénophase, précision de date et fenêtre observée. Identifier début, développement et fin. Conserver un état inconnu si la référence manque. Décider si le modèle utilise des fenêtres saisonnières d’art ou une condition dépendant de photopériode, températures cumulées et eau d’après données suffisantes. Le cumul de chaleur et la dormance exigent leurs conditions de départ et d’arrêt. Un changement de latitude, de climat et d’altitude demande une autre qualification de la fenêtre.

Distinguer dormance, débourrement, croissance, floraison, fructification, sénescence et chute. Un arbre persistant gère des cohortes d’aiguilles, le mélèze change de couverture, un feuillu marcescent peut garder certaines feuilles mortes. Pour herbacées, établir le cycle annuel ou pérenne attesté. Pour champignons, donner fenêtre de fructification et substrat, avec condition hydrique si vérifiée. Le port hydraté d’une mousse reste une réponse à l’eau et le stade reproductif suit sa fiche.

## Réutiliser les organes et piloter l’état

Utiliser la source de l’arbre ou de la flore. Par exemple, [le merisier](../../../../docs/art/trees/TREE_WILD_CHERRY_HERO_01.md) porte déjà profils de floraison, fruits, automne et hiver, et [le mélèze](../../../../docs/art/trees/TREE_LARCH_HERO_01.md) conserve ses cônes tout en perdant ses aiguilles. Définir présence, densité ou cohorte et forme de chaque organe. Réserver les masques de pigments et d’épaisseur aux changements de matière. S’il y a courbure, dépliement ou retrait, employer une variante éditable guidée par la morphologie. Séparer l’animation brève de chute et l’état persistant. Réutiliser les pivots, attaches et repères entre variantes.

Dériver un petit étagement déterministe par individu et cohorte à partir des identifiants stables, dans les limites documentées. Garder les recouvrements attendus entre fenêtres, y compris au passage d’année si nécessaire. Pour une transition continue, calculer fraction de progression dans l’intervalle après décalage. Échelonner la sélection ou la visibilité des organes par sous-groupes stables. Conserver le même espace et la même phase entre LOD. Le vent peut animer un organe devenu détachable. Une pluie brève modifie le mouillage en gardant la progression biologique du témoin.

## Contrôler le cycle

Utiliser `PREVIEW_VEGETATION` ou `PREVIEW_MACRO`. Comparer deux ou trois états ciblés en gardant cadrage, échelle et lumière. Vérifier feuilles, fleurs et fruits sur le même calendrier, transition feuillu/persistant/mélèze, litière liée à la canopée et différences d’individus. Rejouer une date après avance, pause et retour. Si le profil dépend de l’histoire climatique, employer le même historique canonique ou les mêmes cumuls versionnés. Vérifier la réactivation d’un sujet et le changement de LOD sans saut de stade.
