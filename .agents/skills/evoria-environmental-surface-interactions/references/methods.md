# Réponses de surface par support

## Lire le signal et préparer la réception

Partir du [mouillage partagé](../../evoria-advanced-atmosphere-weather-engineering/references/dynamic-wetness.md), du [modèle de condensation](../../evoria-advanced-atmosphere-weather-engineering/references/dew-condensation-frost.md) ou des [stocks de neige et glace](../../evoria-advanced-atmosphere-weather-engineering/references/snow-ice-accumulation.md) selon l’ID demandé. Renseigner abri de pluie, pente, normale, orientation, porosité, rétention, drainage, interception et chemin de gravité suivant le support. Les masques de fissures et dépressions indiquent où le film persiste. Un état local est reçu d’après la température de surface, les précipitations et flux réellement fournis. Le matériau peut remapper la donnée avec une courbe bornée adaptée à la matière. Conserver cette courbe comme paramètre de rendu.

Séparer stock dans le sol, film et volume d’eau libre. Une couche mouillée indique le chemin de passage ou la rétention. Les filets et flaques observables consomment un état de fluide et le gabarit du relief concerné. Sur une feuille, garder port et nervures. Sur roche et écorce, déplacer effet et relief selon fissures et familles de grains. Sur sol, distinguer saturation, assèchement et éventuel retrait de la matrice attesté par GEO. Réserver salissure et boue transportée aux apports documentés.

## Construire la réponse visuelle

Garder le PBR sec. Caler au témoin porosité apparente, changement de rugosité, atténuation locale des micro-normales et film selon matière. Une écorce crevassée, une roche dense et un limbe cireux utilisent des courbes distinctes. Les gouttes visibles durent et se placent selon la rétention et la condensation. Employer normal ou microrelief pour givre fin, couche de neige distincte et géométrie de dépôt si la silhouette change. Préserver la transmission des tissus là où ils restent exposés. Le verglas suit l’optique de glace. Les reflets restent calculés par la scène.

Dans Blender, exposer des contrôles d’essai indépendants du matériau maître et identifier les valeurs injectées. Réutiliser les groupes et masques du coordinateur et le configurateur d’aperçu. Employer `PREVIEW_MACRO` pour feuille ou givre, `PREVIEW_ROCKS` pour relief et dépôt ou `PREVIEW_FLUIDS` pour l’interface d’eau concernée. Comparer à lumière et exposition fixes puis faire varier la direction lumineuse pour contrôler reflets et teintes.

## Vérifier l’évolution et le budget

Comparer sec, humide et retour après pluie sur surfaces abritée et exposée. Vérifier la saturation distincte de l’eau libre. Rejouer gel–dégel, neige–fonte ou niveau de rive selon le besoin. La même entrée doit pouvoir reconstruire la réponse avec état initial et historique fournisseur identiques. Tester la réactivation d’un récepteur et les bords de zone. Échantillonner champs et paramètres groupés au pas nécessaire, puis réserver les gouttes ou particules individuelles aux secteurs visibles. Dimensionner le nombre de textures et couches réellement actives.

Employer le [guide GEO](../../evoria-advanced-geology-ground-engineering/references/environment/water-weather-and-erosion.md) pour les variantes de sol et l’[interface d’éclairage](../../evoria-advanced-lighting-engineering/references/integration.md) pour la réponse aux états. Qualifier les passes dans HDRP seulement pour une intégration demandée.
