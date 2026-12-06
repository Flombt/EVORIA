# Loup gris de Yellowstone

Le maître [WOLF_GRAY_YELLOWSTONE_01.blend](../../../ASSETS_3D_READY/Wildlife/WOLF_GRAY_YELLOWSTONE_01.blend) correspond à la deuxième version livrée. Il contient le modèle, le rig, la marche, les yeux, la fourrure, deux caméras et les contrôles dans `LIRE_MOI`. La [première version](archive/WOLF_GRAY_YELLOWSTONE_01_V1.blend) est conservée dans l’archive. Le Blender de production est **5.3.0**. Statut Unity de ce maître : intégration à réaliser selon le besoin du projet.

Le maillage statique et les textures de départ proviennent de Mint, sous CC0 1.0. Les deux versions remodèlent la silhouette et ajoutent rig, marche, matières, fourrure et scène de présentation. Le modèle a été étudié à partir de références zoologiques et photographiques. Le catalogue conserve les liens vers leurs fiches et licences. [Fiche Mint](https://mint.gg/free-3d-models/gray-wolf) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) · [Dossier scientifique et visuel](../../../.agents/skills/loup-realiste-blender/references/sources.md)

## Livrables

| Ressource | Contenu |
| --- | --- |
| [Kit Claude](loup-realiste-blender.zip) et [texte à transmettre](TRANSMETTRE-A-CLAUDE.md) | Skill original et procédure pour lancer la création. |
| [Skill éditable](../../../.agents/skills/loup-realiste-blender/SKILL.md) et [catalogue](../../../.agents/skills/loup-realiste-blender/references/catalogue-photos.csv) | Anatomie, cotes crâniennes, recherche, retopologie, locomotion et contrôle. Le catalogue contient 506 fiches. |
| [Prompt multi-espèces](../../../docs/art/wildlife/PROMPT_ANIMAL_3D.md) | Consigne autonome à adapter à l’animal et au périmètre. |
| [Rendu final](../../../Sorties/wildlife-gray-wolf/wolf-gray-yellowstone-render.png) | PNG Cycles en 1 920 × 1 228 px, image 26 de la marche. |
| [Production](production/) | GLB de base, scripts des deux versions et contrôles. |

## Lire le modèle et reproduire le rendu

Récupère les binaires avec Git LFS et ouvre le maître dans Blender. La vue 3D démarre en mode Solide texturé avec un échantillonnage léger du pelage. `Espace` lance la marche. Le rendu final évalue la fourrure de référence. Le contrôle enregistré a mesuré 60 images/s dans l’aperçu à 1 100 × 760 px sur la machine de production. La séquence fait 301 images à 60 images/s et avance de 2,44 m. [Contrôle de la vue 3D](production/validation/viewport-v2.json) · [Contrôles du rig et du revêtement](production/validation/verifications-v2.json)

Depuis la racine du dépôt, ces commandes utilisent le Blender installé et un dossier de travail indépendant. Le script de vérification utilise les contacts générés pendant la construction quand ils sont présents, ou ceux de la livraison pour vérifier le maître publié.

```bash
export EVORIA_WOLF_WORK_DIR="$(mktemp -d)"
wolf_sources="ArtSource/Wildlife/GrayWolf/production"
wolf_model="ASSETS_3D_READY/Wildlife/WOLF_GRAY_YELLOWSTONE_01.blend"

blender --background --factory-startup --offline-mode --disable-autoexec \
  --python-exit-code 1 --python "$wolf_sources/build_v2.py"

blender --background --factory-startup --offline-mode --disable-autoexec \
  "$wolf_model" --python-exit-code 1 --python "$wolf_sources/verify_v2.py"

blender --background --factory-startup --offline-mode --disable-autoexec \
  "$wolf_model" --python-exit-code 1 --python "$wolf_sources/rendu_image_finale.py"
```

Le script `build.py` reconstruit la version 1. Les scripts `document_final.py` et `document_v2.py` ajoutent les notes de validation à une copie de travail chargée dans Blender. `viewport_v2.py` lance un court test de lecture graphique et ferme l’instance qui exécute le test. Lance-le dans une nouvelle instance avec une copie du modèle.
