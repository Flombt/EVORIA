# Calibration lumineuse des assets naturels

Pour une livraison Blender, appliquer le [standard d’aperçu interactif](blender-asset-preview.md). Ce protocole complète les essais de calibration.

Appliquer le [standard commun de production des assets naturels](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md), puis sélectionner les mesures de ce protocole pour une calibration ou un audit de lumière demandé. La flore et la géologie précisent les vues adaptées à leurs ressources. Les références WAT contrôlent leur réponse lumineuse dans la [vue 3D Blender](../../evoria-advanced-waterways-engineering/references/validation/viewport.md). [Flore](../../evoria-advanced-forest-flora-engineering/SKILL.md) · [Studio géologique](../../evoria-advanced-geology-ground-engineering/references/validation/white-stage.md)

## Données de modèle et matériau

Utiliser les cartes et encodages du standard commun. Pour isoler le contraste du collet, contrôler l’AO locale, l’occlusion écran, la GI et les ombres de contact en les faisant varier séparément. Pour les sources photographiques, comparer les zones reprojetées avec une prise diffuse ou polarisée et relever ce qui reste visible quand la source bouge.

Comparer exposition, spéculaire et transmission sous un même cadrage. Dans le budget de scène, comptabiliser les sources locales réellement émises et contrôler leur contribution par une passe dédiée.

## Studio de présentation LGT-035

Pars du [configurateur d’aperçu Blender](blender-asset-preview.md). Pour un essai d’ombre de contact, ajouter un support de calibration si nécessaire et relever le remplissage et l’exposition. Isole le sujet à l’échelle dans sa vue catalogue, y compris les structures d’ancrage inhérentes. Les échantillons de matériau et Terrain Layers sont évalués sur éprouvettes. Sélectionne une exposition fixe et une balance de blanc contrôlée. Préserve les contours des sujets pâles en réglant exposition, taille et rapport des sources, cadrage ou séparation du plateau.

Si l’essai exige une mire, dispose dans le laboratoire de calibration des surfaces mesurées ou définies, un plan de normales, une échelle d’un mètre, une sphère grise matte, une sphère chrome et une charte de couleurs si disponible. Pour une sphère grise définie à 18 % de réflectance diffuse linéaire, note lumière, diffuse, transformation et sortie attendue. Un patch à 18 % doit d’abord correspondre à la donnée linéaire avant éclairage. Une cible Lambertienne sur plan donne `L = ρ E / π` sous un éclairement total E et hors interactions supplémentaires. Le signal écran dépend de l’exposition et de la transformation.

## Lumière rasante et contre-jour LGT-036

Pour l’écorce, préparer les deux incidences opposées sur la même surface. Comparer mouvement de l’ombre des fissures et des lèvres, déplacement des reflets avec le regard et continuité de la pigmentation seule. Refaire sec et humide au même éclairage. La preuve courante du tronc est consignée dans la vue 3D selon le [standard des arbres](../../evoria-advanced-tree-ecosystem-engineering/references/workflows/trunk-bark-standard.md#calibrer-lumière-et-états-locaux). Les sorties image du protocole concernent un livrable de capture demandé.

- Fixe la pose et déplace la lampe d’une direction oblique à une direction rasante. Compare normales, relief, échelle des grains, ferrures/accessoires éventuels et silhouette. Pour une feuille, comparer face, dos puis source derrière un obstacle. Garde les paramètres de l’asset identiques entre prises.
- Observe les vues utiles au défaut dans la vue 3D. Ajoute macro, wireframe, clay ou cartes isolées selon l’observable. Une passe clay révèle la géométrie et les normales sans variation de pigmentation.
- Sauvegarde la référence de caméra et d’éclairage dans la scène d’aperçu. Pour un export Unity demandé, exporte une liste positive de collections ou objets runtime et inspecte le fichier importé. Écarte plateau, caméra, lampes, HDRI de présentation, chartes, sphères et accessoires du contenu livré au Player. Garde l’ancrage, pivots, bones, LOD, déformations et unités propres au modèle. Vérifie la hiérarchie et la taille d’un cube étalon de 1 m.

## Comparer Blender et Unity

Utiliser ces étapes pour une comparaison entre moteurs explicitement demandée.

1. Relever versions, unité, spectre ou chromaticité de source, position, dimensions, géométrie, transformées, balance et cadrage. Comparer les normales et le signal d’une sphère grise et chrome avant le sujet.
2. Si une comparaison numérique doit être livrée, utiliser un EXR linéaire documenté. Ajouter une image SDR si la revue la demande. Geler l’exposition et comparer des données dans le même espace et au même stade. Si l’un des EXR est pré-exposé ou tonemappé, le relever et rétablir une comparaison valable. AgX/Filmic et le tone mapping Unity peuvent transformer le contraste et la coloration différemment.
3. Ouvrir les canaux PBR isolés. Éteindre étalonnage artistique, bloom et effets de lentille en audit. Comparer silhouette, masque d’ombre, spéculaire déplacé et contraste local dans les limites des moteurs. Garde une exposition fixe séparée de la valeur artistique du jeu.
4. Rejouer un trajet contextuel avec au moins une lumière diffuse et une rasante ou nocturne selon l’asset. Examiner le mouvement et les contacts dans le Player quand disponible. Les concepts et images générées guident la direction artistique. Les mesures demandent un protocole calibré.

Pour une ressource historique, consigner le défaut et créer une variante de travail ou une correction de cartes traçable après validation. Conserver l’original, les importeurs, les GUID et les dépendances tant qu’une migration ciblée n’est pas demandée. [Pipeline Blender](../../evoria-blender-pipeline/SKILL.md) · [Gestion des couleurs Blender](https://docs.blender.org/manual/nb/5.2/render/color_management/displays_views.html) · [T01–T06 et T63–T64](test-matrix.md)
