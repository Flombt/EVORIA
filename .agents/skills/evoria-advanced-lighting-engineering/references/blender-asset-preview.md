# Éclairage d’aperçu des assets Blender

Appliquer le [standard Model First](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) à toute création ou reprise d’asset. Inclure l’aperçu dans le `.blend` livré, puis contrôler la géométrie, les matériaux et les animations dans la vue 3D.

## Préparer l’ouverture

Choisir `PREVIEW_VEGETATION` pour un végétal ou un arbre, `PREVIEW_ROCKS` pour une roche, `PREVIEW_SOIL` pour un sol ou un substrat visible, `PREVIEW_FLUIDS` pour un fluide, `PREVIEW_WATERFALL` pour une cascade, `PREVIEW_MACRO` pour un petit sujet ou un détail et `PREVIEW_STANDARD` pour le cas général. Préférer un profil explicite si le sujet se prête à plusieurs lectures.

Lancer [blender_asset_preview.py](../scripts/blender_asset_preview.py) avec Blender. Le script calibre un éclairage neutre à trois sources surfaciques et un HDRI. Il mesure les limites du sujet évalué et adapte angles, tailles apparentes, puissance et exposition. La puissance des sources normalisées suit le carré de la distance quand le gabarit change. Pour une direction de pose particulière, fournir un axe aval ou frontal.

~~~powershell
blender --background --disable-autoexec "ArtSource/Asset_Travail.blend" --python-exit-code 1 --python ".agents/skills/evoria-advanced-lighting-engineering/scripts/blender_asset_preview.py" -- --output "ArtSource/Asset.blend" --profile AUTO
~~~

| Option | Usage |
|---|---|
| `--ready-category CATEGORY` | Résout la destination de la [bibliothèque centrale](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#bibliothèque-centrale-des-modèles-3d) pour une nouvelle source autonome prête. `--ready-name FICHIER.blend` précise le nom canonique. |
| `--scene "Nom"` et `--collection "Nom"` | Identifier le sujet si la source contient plusieurs ensembles. La géométrie évaluée de la collection sert au cadrage. Les dépendances restent dans le fichier. |
| `--profile` | Choisir le profil qui correspond à l’observable. `AUTO` se sert du profil explicite `evoria_preview_profile`, des noms, de la taille et de la transmission décelable. |
| `--forward X Y` et `--frame N` | Préciser une direction horizontale et l’image utile à l’ouverture. Garder la plage d’animation d’origine. |
| `--soil-collection` | Désigner le sous-ensemble de sol nu d’un sujet mixte. Les trois couches de sol masquent le couvert. |
| `--soil-focus` et `--soil-eye-height` | Point choisi XYZ en mètres et hauteur au-dessus du support de 0,05 à 0,20 m. À défaut le profil cherche un appui proche du centre et se place à 0,12 m. |
| `--ground` | Ajouter un plan blanc mat de revue si l’ombre de contact est utile. Pour WAT V2, garder les supports hydrauliques de la source. |
| `--background N` et `--reflection-strength N` | Régler séparément le gris neutre visible en linéaire et la contribution de l’environnement HDR. Les deux valeurs sont accessibles dans les nœuds du monde. |
| `--hdri fichier.exr` | Emballer un autre environnement HDR/EXR neutre et autorisé. Le défaut provient du studio CC0 fourni avec Blender. |
| `--exposure EV` | Fixer l’EV du contrôle si le matériau est très clair ou sombre. Garder l’EV constant entre deux angles de comparaison. |
| `--viewport-profile` | Choisir le [mode de performance](#modes-de-performance-du-viewport) à l’ouverture. |
| `--quality detail` | Employer davantage d’échantillons et une résolution de rayons d’écran plus fine pour une revue ponctuelle. Le profil de production utilise le réglage interactif. |

### Profils

| Profil | Ce que les sources doivent faire lire |
|---|---|
| `PREVIEW_STANDARD` | Volume, contacts, silhouette et détails de surface sous lumière diffuse et remplissage doux. |
| `PREVIEW_VEGETATION` | Écorce et ramifications en lumière oblique. Nervures, attaches et transmission du feuillage en contre-jour. |
| `PREVIEW_ROCKS` | Fissures, grains, cavités et variations de rugosité à la lumière rasante. |
| `PREVIEW_SOIL` | Microsurface du sol nu en diffus, latéral et rasant. Caméras macro et à hauteur humaine. |
| `PREVIEW_FLUIDS` | Reflets angulaires, transmission, profondeur, interfaces et mouvement. |
| `PREVIEW_WATERFALL` | Grande source latérale allongée et contre-jour pour suivre la lame, ses filets, les gouttelettes et l’écume. |
| `PREVIEW_MACRO` | Lumière enveloppante et distance de coupe adaptée aux petits sujets et aux détails. |

Les réglages restent dans le script. Pour une texture ou un groupe de nœuds complexe, contrôler le résultat apparent à l’ouverture. Ajuster le rig, le HDRI ou l’EV de la scène de revue si nécessaire. Laisser à l’asset son albédo, sa rugosité, son absorption et son émission propres.

## Modes de performance du viewport

Le profil `PREVIEW_*` détermine la lumière, le cadrage et les vues d’inspection. Le mode de performance détermine la charge et la lecture à l’ouverture. Choisir le mode avec `--viewport-profile`. Le configurateur mémorise le choix d’ouverture dans `evoria_viewport_profile` sur la scène d’aperçu.

| Mode | À l’ouverture et pendant le travail |
|---|---|
| `WORK_FAST` | Affichage Solide facultatif pour une inspection technique choisie dans Blender. Garder la géométrie et les animations de référence. |
| `QUALITY_PREVIEW` | Ouvre par défaut en Aperçu matériau avec les lampes et le monde d’`EVORIA_PREVIEW`. Pour juger la référence, rétablir couverture, subdivisions, normales et animation utiles. Conserver la lumière, l’exposition et le moteur pertinents pour la comparaison. |
| `HERO_INSPECTION` | Ouvre en Aperçu matériau avec les réglages `detail` et Simplify désactivé sur l’aperçu. Pour un ensemble lourd, indiquer à `--collection` le sujet local et ses supports utiles. Réserver la macro et la qualité source à cette zone ou à l’asset isolé. |

Dans `EVORIA_PREVIEW`, **Z → Solide**, **Z → Aperçu matériau** et **Z → Rendu** changent le mode d’affichage. Enregistrer la livraison en Aperçu matériau avec la géométrie complète, la densité et l’animation de référence. Pour la macro, sélectionner la couche de vue locale ou exclure les collections éloignées de l’évaluation, puis régler l’échantillonnage de la vue si nécessaire. Pour un sol sous couvert, choisir `Sol · Rasant` et `Soil · Macro`, passer en Aperçu matériau et revenir à `Ensemble · Latéral` pour les appuis et le mouvement. L’option `--viewport-profile HERO_INSPECTION` applique automatiquement le réglage `detail` lors de la préparation. [Vues du sol](#inspection-des-sols)

La Vue locale sert au cadrage. Mesurer la mémoire avant et après isolation lorsque la libération de ressources compte. Une réduction du coût du modèle s’établit par un essai à qualité et charge comparables. Sur un ensemble lourd, préparer l’unité sûre avant de lancer le configurateur, qui lit la géométrie évaluée pour cadrer le sujet. Garder l’ouverture sur la vue de référence. Si la marge est insuffisante pour vérifier le fichier complet, contrôler un cadrage ou un coupon sûr sans modifier la livraison et préciser la limite observée.

Pour un besoin de Cycles, choisir le périphérique GPU effectivement disponible sur le poste, par exemple OptiX sur RTX lorsque le cas s’y prête. Vérifier la marge mémoire avant activation. Borner l’échantillonnage interactif, utiliser l’adaptatif et ajuster rebonds ou débruitage après contrôle du relief, de la transmission et des reflets. Examiner le sol fin si le débruitage lisse les grains. Vérifier dans le RNA le support de Simplify, dont les limites de textures ou de volumes selon moteur et version, et réserver ces réglages à l’aperçu. Pour un assemblage, conserver un seul éclairage global cohérent et exclure les rigs de studio importés du rendu de l’environnement. [Simplify Blender 5.2](https://docs.blender.org/manual/nl/5.2/render/cycles/render_settings/simplify.html) · [Échantillonnage Cycles 5.2](https://docs.blender.org/manual/id/5.2/render/cycles/render_settings/sampling.html) · [GPU Cycles 5.2](https://docs.blender.org/manual/id/5.2/render/cycles/gpu_rendering.html)

## Inspection du bois et de l’écorce

Pour un arbre, partir de `PREVIEW_VEGETATION`. Dans `EVORIA_PREVIEW`, garder la couche de vue neutre à l’ouverture. Ajouter dans `EVORIA_PREVIEW_LIGHTING` des sous-collections pour deux sources rasantes opposées. Configurer deux couches de vue qui n’activent qu’une rasante à la fois avec le même remplissage, le même environnement et la même exposition. Le menu des couches de vue donne accès aux trois éclairages. Contrôler à la réouverture une pose proche du fût, du collet et d’une charpentière. [Standard du tronc et distances](../../evoria-advanced-tree-ecosystem-engineering/references/workflows/trunk-bark-standard.md#préparer-le-contrôle-dans-la-vue-3d)

## Inspection des sols

Appliquer `PREVIEW_SOIL` au sol ou au substrat naturel livré. Pour une parcelle avec couvert, spécifier la collection de l’ensemble et la collection de terre, clastes et débris du substrat. Utiliser des noms observés dans la source. Par exemple, pour une copie de travail autorisée.

```powershell
blender --background --disable-autoexec "ArtSource/Parcelle_Travail.blend" --python-exit-code 1 --python ".agents/skills/evoria-advanced-lighting-engineering/scripts/blender_asset_preview.py" -- --output "ArtSource/Parcelle_Apercu.blend" --profile PREVIEW_SOIL --collection "Parcelle" --soil-collection "Sol physique" --soil-eye-height 0.12
```

La collection de revue reste dédiée à l’aperçu. Le sol nu dispose des couches `Sol · Diffus`, `Sol · Latéral` et `Sol · Rasant`. Chaque couche active une incidence principale avec le même monde et la même exposition. Le sujet mixte s’ouvre sur `Ensemble · Latéral` avec le couvert. Le rétablir pour vérifier les contacts à hauteur humaine. Dans un sujet de terre isolé, l’ouverture montre le profil de sol sans plan de studio. Pour passer à l’autre pose, sélectionner `Soil · Macro` ou `Soil · Human height` comme caméra active de l’aperçu, puis ouvrir la vue de caméra avec Pavé numérique 0. Fixer un point représentatif avec `--soil-focus` si la zone recherchée est éloignée du centre ou proche d’un bord.

Contrôler le sol à échelle d’observation avec Eevee ou en solide. Utiliser la qualité `detail` lorsqu’une vue trop filtrée efface les grains. Garder les couleurs, l’intensité du relief et les ombres évaluables en tournant la lumière. Réserver la prévisualisation à Blender. [Vérifications du sol V2](../../evoria-advanced-soil-earth-engineering/references/quality-and-performance.md#inspection-dans-blender)

## Scènes, reprise et export

- Le fichier s’ouvre sur **EVORIA_PREVIEW**, une scène liée aux objets, maillages, matériaux et animations de la source. L’Aperçu matériau avec les lampes et le monde de la scène actifs est le réglage de `QUALITY_PREVIEW`. Pour une autre ouverture, choisir le [mode de performance](#modes-de-performance-du-viewport). Le HDRI emballé, l’exposition AgX et les réglages Eevee restent dans le fichier. Cycles reste accessible pour une inspection dans la vue 3D.
- La collection **EVORIA_PREVIEW_LIGHTING** contient les lampes et le plan optionnel. Désactiver la collection dans la couche de vue pour isoler l’effet des lampes. Le sélecteur de scène ramène à la source pour retrouver son monde et ses propres réglages. Repérer un ancien accessoire de studio par la propriété `evoria_presentation_only` ou isoler la collection du sujet.
- Le script exige un chemin de sortie encore libre dans un dossier existant. Indiquer `--output` pour un chemin de travail explicite. Pour une nouvelle source autonome prête, utiliser `--ready-category`. Pour une reprise du même chemin autorisée, écrire d’abord une sortie provisoire dans le même dossier, vérifier la réouverture et les chemins relatifs, puis mettre la version vérifiée à la destination. Si un cache ou une ressource relative est indispensable, conserver sa résolution depuis la destination. Préserver la version d’origine selon le workflow existant et livrer la seule source finale.
- Pour un export Unity demandé, passer sur la scène source et sélectionner la liste positive des objets de jeu. Exclure les objets marqués `evoria_presentation_only`, leurs descendants et leurs dépendances de studio. Vérifier la liste dans la scène d’auteur puis dans l’asset importé. Conserver les .blend de revue hors de `Assets/`. [Standard commun](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#aperçu-blender-et-export-de-jeu)

## Contrôler dans Blender

1. Rouvrir la sortie et vérifier le cadre à l’image initiale. Observer de face, de trois quarts, de profil et en contre-jour. Faire une inspection rapprochée si le relief, la transmission ou l’épaisseur est en jeu. Utiliser aussi le mode Solide pour observer la géométrie.
2. Sur un asset animé, lire une plage représentative en mode interactif. Vérifier la visibilité des détails transitoires, l’absence d’ombres bouchées et de hautes lumières écrêtées, et relever la cadence et la taille de la vue si elles limitent la lecture. Ajuster les réglages de la scène d’aperçu. Toute limite de la réfraction écran reste spécifique à Eevee. [Raytracing Eevee](https://docs.blender.org/manual/en/5.0/render/eevee/render_settings/raytracing.html)
3. Contrôler séparément le fond et l’environnement réfléchi. Examiner l’asset depuis plusieurs angles et comparer avec la source désactivée. Livrer l’aperçu dans le .blend. Réserver les rendus fichier, images de présentation, miniatures et vidéos aux demandes qui les prévoient. [Monde Eevee](https://docs.blender.org/manual/en/5.0/render/eevee/world_settings.html)
