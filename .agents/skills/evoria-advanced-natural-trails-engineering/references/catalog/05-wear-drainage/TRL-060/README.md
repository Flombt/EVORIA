# TRL-060 — État saisonnier froid

**État candidat · P3**

Reprendre l’état partagé de froid et la réponse du sol. Utiliser rétention, relief et couvert pour rendre gel, neige ou dégel selon leurs conditions.

## Réemploi

[SOIL-034](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-034.md) · [NAT-06-20](../../../../../evoria-forest-ground-assembly/references/catalog/NAT-06-20/README.md) · [NAT-10-16](../../../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-16/README.md) · [NAT-10-17](../../../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-17/README.md) · [NAT-10-18](../../../../../evoria-environmental-surface-interactions/references/catalog/NAT-10-18/README.md) · [États communs météo](../../../../../evoria-advanced-atmosphere-weather-engineering/SKILL.md)

## Réglage et vérification

- **Paramètres.** État météo et température avec fournisseur, masque de rétention, épaisseur de dépôt, eau de fonte et état d’appui.
- **Incompatibilités.** Météo déclenchée par le tronçon, neige constante partout ou comportement de dégel qui enlève les autres états.
- **Coût.** Favoriser les champs et matières partagés. Porter un dépôt en géométrie localisée uniquement s’il change le contour ou l’appui.
- **Contrôle.** En activant et retirant l’état, garder le substrat, les points d’appui et les transitions lisibles. Vérifier la rétention et le trajet de la fonte si représentés.

[Drainage et traversées](../../../hydrology/drainage-and-crossings.md) · [Soil Microstructure First et PBR](../../../soil/surface-and-materials.md) · [Bordures et usure](../../../ecology/edges-and-wear.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-060)
