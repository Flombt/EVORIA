# Éclairage d’aperçu des assets Blender

Appliquer ce standard avant d’enregistrer tout nouveau .blend d’asset EVORIA. Il se contrôle dans la vue 3D de Blender sur la géométrie, les matériaux et les animations de la source. Pour une reprise ciblée, partir du .blend existant et enregistrer une variante avec le même contenu de modèle.

## Préparer l’ouverture

Lancer [blender_asset_preview.py](../scripts/blender_asset_preview.py) avec Blender. Le script calibre un éclairage neutre à trois sources surfaciques et un HDRI. Il mesure les limites du sujet évalué et adapte angles, tailles apparentes, puissance et exposition. La puissance des sources normalisées suit le carré de la distance quand le gabarit change. Pour une direction de pose particulière, fournir un axe aval ou frontal.

~~~powershell
blender --background --disable-autoexec "ArtSource/Asset.blend" --python-exit-code 1 --python ".agents/skills/evoria-advanced-lighting-engineering/scripts/blender_asset_preview.py" -- --output "ArtSource/Asset_PREVIEW.blend" --profile AUTO
~~~

| Option | Usage |
|---|---|
| `--scene "Nom"` et `--collection "Nom"` | Identifier le sujet si la source contient plusieurs ensembles. La géométrie évaluée de la collection sert au cadrage. Les dépendances restent dans le fichier. |
| `--profile` | Choisir le profil qui correspond à l’observable. `AUTO` se sert du profil explicite `evoria_preview_profile`, des noms, de la taille et de la transmission décelable. |
| `--forward X Y` et `--frame N` | Préciser une direction horizontale et l’image utile à l’ouverture. Garder la plage d’animation d’origine. |
| `--ground` | Ajouter un plan blanc mat de revue si l’ombre de contact est utile. Pour WAT V2, garder les supports hydrauliques de la source. |
| `--background N` et `--reflection-strength N` | Régler séparément le gris neutre visible en linéaire et la contribution de l’environnement HDR. Les deux valeurs sont accessibles dans les nœuds du monde. |
| `--hdri fichier.exr` | Emballer un autre environnement HDR/EXR neutre et autorisé. Le défaut provient du studio CC0 fourni avec Blender. |
| `--exposure EV` | Fixer l’EV du contrôle si le matériau est très clair ou sombre. Garder l’EV constant entre deux angles de comparaison. |
| `--quality detail` | Employer davantage d’échantillons et une résolution de rayons d’écran plus fine pour une revue ponctuelle. Le profil de production utilise le réglage interactif. |

### Profils

| Profil | Ce que les sources doivent faire lire |
|---|---|
| `PREVIEW_STANDARD` | Volume, contacts, silhouette et détails de surface sous lumière diffuse et remplissage doux. |
| `PREVIEW_VEGETATION` | Écorce et ramifications en lumière oblique. Nervures, attaches et transmission du feuillage en contre-jour. |
| `PREVIEW_ROCKS` | Fissures, grains, cavités et variations de rugosité à la lumière rasante. |
| `PREVIEW_FLUIDS` | Reflets angulaires, transmission, profondeur, interfaces et mouvement. |
| `PREVIEW_WATERFALL` | Grande source latérale allongée et contre-jour pour suivre la lame, ses filets, les gouttelettes et l’écume. |
| `PREVIEW_MACRO` | Lumière enveloppante et distance de coupe adaptée aux petits sujets et aux détails. |

Les réglages restent dans le script. Pour une texture ou un groupe de nœuds complexe, contrôler le résultat apparent à l’ouverture. Ajuster le rig, le HDRI ou l’EV de la scène de revue si nécessaire. Laisser à l’asset son albédo, sa rugosité, son absorption et son émission propres.

## Scènes, reprise et export

- Le fichier s’ouvre sur **EVORIA_PREVIEW**, une scène liée aux objets, maillages, matériaux et animations de la source. Sa vue orbitale s’ouvre en Aperçu matériau avec les lampes et le monde de la scène actifs. Le HDRI emballé, l’exposition AgX et les réglages Eevee restent dans le fichier. Cycles reste accessible pour une inspection dans la vue 3D.
- La collection **EVORIA_PREVIEW_LIGHTING** contient les lampes et le plan optionnel. Désactiver la collection dans la couche de vue pour isoler l’effet des lampes. Le sélecteur de scène ramène à la source pour retrouver son monde et ses propres réglages. Repérer un ancien accessoire de studio par la propriété `evoria_presentation_only` ou isoler la collection du sujet.
- Le script crée un nouveau .blend. Il remplace seulement son propre aperçu dans la copie si on le relance sur un fichier déjà configuré. Garder le fichier source pour revenir à son ouverture précédente.
- Pour un export Unity demandé, passer sur la scène source et sélectionner la liste positive des objets de jeu. Exclure les objets marqués `evoria_presentation_only`, leurs descendants et leurs dépendances de studio. Vérifier la liste dans la scène d’auteur puis dans l’asset importé. Conserver les .blend de revue hors de `Assets/`. [Standard commun](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#aperçu-blender-et-export-de-jeu)

## Contrôler dans Blender

1. Rouvrir la sortie et vérifier le cadre à l’image initiale. Observer de face, de trois quarts, de profil et en contre-jour. Faire une inspection rapprochée si le relief, la transmission ou l’épaisseur est en jeu. Utiliser aussi le mode Solide pour observer la géométrie.
2. Sur un asset animé, lire une plage représentative en mode interactif. Vérifier la visibilité des détails transitoires, l’absence d’ombres bouchées et de hautes lumières écrêtées, et relever la cadence et la taille de la vue si elles limitent la lecture. Ajuster les réglages de la scène d’aperçu. Toute limite de la réfraction écran reste spécifique à Eevee. [Raytracing Eevee](https://docs.blender.org/manual/en/5.0/render/eevee/render_settings/raytracing.html)
3. Contrôler séparément le fond et l’environnement réfléchi. Examiner l’asset depuis plusieurs angles et comparer avec la source désactivée. Livrer l’aperçu dans le .blend. Une production d’asset ne déclenche aucun rendu fichier, image de présentation, miniature ou vidéo. [Monde Eevee](https://docs.blender.org/manual/en/5.0/render/eevee/world_settings.html)
