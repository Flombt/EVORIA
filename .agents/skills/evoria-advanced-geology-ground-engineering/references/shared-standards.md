# Application du standard commun aux ressources géologiques

Le [standard commun EVORIA](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md) porte les règles transversales. Les [guides Blender](../../evoria-blender-pipeline/SKILL.md), [assets photoréalistes](../../evoria-photorealistic-assets/SKILL.md) et [matériaux](../../evoria-shaderlab-materials/SKILL.md) restent propriétaires de leurs méthodes générales.

Appliquer les cinq frontières du standard commun. Relier la source lithologique, les axes et les ancrages au profil. Garder les propriétés mesurées (comme la porosité) dans le profil physique. Lier la réponse au mouillage, aux dépôts et à la colonisation aux fournisseurs et masques déclarés. Valider chaque frontière par coupe, carte, variation d’état ou mesure Unity utile.

Pour une source procédurale, tenir un profil versionné, une seed et une collection de retouches séparée. Tester une régénération sur un export provisoire. Préserver la surface validée et son GUID à la réimportation. Pour une coupe, nommer les volumes et exporter uniquement les pièces structurelles nécessaires. Pour une matière de sol, une éprouvette de rendu peut rester interne au Blender. [Chaîne Blender](modeling/blender-pipeline.md) · [Intégration](unity/delivery.md)

La [revue géologique en vue 3D](validation/white-stage.md) précise les angles, les échelles et les détails à examiner pour les roches, sols et modules. Pour un essai de contact au terrain, relever les observations dans la scène de l’essai.

L’inventaire d’origine conserve les données du cahier des charges. Le catalogue suit l’avancement des références et le registre EVORIA garde la provenance des assets effectivement livrés. [Catalogue](unity/catalog-contract.md) · [Registre](../../../../docs/ASSET_REGISTER.md)
