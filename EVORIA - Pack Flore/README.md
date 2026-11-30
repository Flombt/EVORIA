# EVORIA — Pack flore

Ce dossier regroupe tout le nécessaire pour préparer une planche botanique, créer un blockout Blender et contrôler une plante d’EVORIA. Il contient le skill complet, 152 fiches, 152 prompts par plante, quatre prompts complémentaires et deux études Blender éditables.

Les nouvelles études montrent **la plante seule sur fond blanc**, posée sur un **plan blanc mat** dans Blender. La caméra de trois quarts et l’éclairage studio sont prêts à l’ouverture du .blend. Le rendu PNG de présentation accompagne le modèle. Le cadrage de la fougère mâle sert de référence. [Rendu de la fougère](docs/art/vegetation/media/FLORA_MALE_FERN_BLOCKOUT_01_Crown.png)

## Générer une plante dans Codex

1. Copie le dossier entier sur ton ordinateur et ouvre sa racine dans Codex.
2. Choisis une plante dans le sommaire. Les sept catégories et la section « Gabarit de la fougère » aident à trouver le bon prompt. [Sommaire des prompts](docs/art/vegetation/PROMPTS_FLORE_EVORIA/README.md)
3. Colle le bloc de la plante dans un chat Codex. Le bloc appelle déjà `$evoria-advanced-forest-flora-engineering`. Tu peux ajouter le complément adapté pour la planche seule, le modèle photoréaliste, la reprise ou Unity. [Prompts complémentaires](docs/art/vegetation/PROMPTS_FLORE_EVORIA/README.md#prompts-complémentaires)

Si le nom du skill ne s’affiche pas dans Codex, ajoute cette ligne avant le prompt.

    Ouvre .agents/skills/evoria-advanced-forest-flora-engineering/SKILL.md et applique ce skill au prompt ci-dessous.

Range les nouvelles études dans un sous-dossier de `Sorties/` par plante. Pour partager une étude, regroupe sa planche, son `.blend` et ses vues de contrôle avec le nom ou l’identifiant indiqué dans le prompt.

## Ouvrir les modèles déjà produits

| Étude | Blender | Planche | Documentation |
| --- | --- | --- | --- |
| Fougère mâle | [Source .blend](ArtSource/Vegetation/Ferns/Dryopteris/filix-mas/FLORA_MALE_FERN_BLOCKOUT_01.blend) | [Planche PDF](docs/art/vegetation/FLORA_MALE_FERN_BLOCKOUT_01_Planche.pdf) | [Rendus, mesures, script et crédits](docs/art/vegetation/FLORA_MALE_FERN_BLOCKOUT_01.md) |
| Prêle des bois | [Source .blend](ArtSource/Vegetation/Horsetails/Equisetum/sylvaticum/FLORA_WOOD_HORSETAIL_BLOCKOUT_01.blend) | [Planche PDF](docs/art/vegetation/FLORA_WOOD_HORSETAIL_BLOCKOUT_01_Planche.pdf) | [Rendus, mesures, script et crédits](docs/art/vegetation/FLORA_WOOD_HORSETAIL_BLOCKOUT_01.md) |

Les deux blockouts ont été réalisés sous Blender 5.2.1 LTS. Les dossiers des études donnent les caméras de contrôle et les commandes de reproduction. Pour exécuter ces commandes depuis la racine du pack, utilise Blender dans le terminal ou remplace `blender` par le chemin de ton exécutable. Les cartes du sol nécessaires à la reconstruction de la prêle sont fournies avec son script.

## Explorer le skill ou intégrer une étude

- [Skill de flore forestière](.agents/skills/evoria-advanced-forest-flora-engineering/SKILL.md) et [index des 152 fiches](.agents/skills/evoria-advanced-forest-flora-engineering/references/catalog-index.md).
- [Rapport de validation du skill](docs/validation/FOREST_FLORA_SKILL.md).
- Pour préparer un prefab ou tester un rendu HDRP, ouvre une copie du projet Unity EVORIA et suis le [guide d’intégration](.agents/skills/evoria-advanced-forest-flora-engineering/references/unity-delivery.md).
