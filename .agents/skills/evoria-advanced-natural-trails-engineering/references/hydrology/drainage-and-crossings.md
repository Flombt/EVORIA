# Drainage local, érosion et traversées

## Lire le relief et conserver l’écoulement

Reprendre la grille et les révisions [NAT-07](../../../evoria-terrain-erosion/references/interfaces.md), la pente en long, le dévers, les chenaux, le sens et l’accumulation de flux, les dépressions et leurs sorties. Consommer le profil de rétention et d’infiltration SOIL, minéral et organique. Employer les champs de pluie, température et vent des systèmes communs. Documenter les estimations de représentation et les observations disponibles.

1. Lire dans le même datum les cotes du terrain avant et après adaptation du corridor. Échantillonner les profils en long et en travers, l’amont et l’aval et les points bas du bord de marche. Relier la première réception à une pente, une zone d’infiltration ou un exutoire existant. Garder le cheminement de l’eau continu dans le terrain. Un écoulement peut traverser le sentier, longer une épaule ou se disperser sur le versant.
2. Pour une rigole marginale, suivre le sens réel du gradient et raccorder l’extrémité au point de sortie. Pour un écoulement transversal, vérifier que ni l’épaule, ni un ajout rocheux, ni le raccord de tronçon ne forme de barrage. Recalculer les pentes locales après l’insertion. Rejeter le profil qui crée un chenal interrompu ou un dévers impropre à l’usage.
3. Décrire toute érosion représentée par départ, trajet et dépôt plausible. Un filet peut emporter les fines et laisser des clastes exposés. En retrait d’une racine ou près d’un bloc, placer la matière seulement là où un creux la retient ou où le flux ralentit, en vérifiant côté amont et sillage selon la section. Atténuer progressivement au-delà de la zone. Garder distinctes matière minérale et litière retenue. Employer [NAT-07-15](../../../evoria-terrain-erosion/references/catalog/NAT-07-15/README.md), [NAT-06-14](../../../evoria-forest-ground-assembly/references/catalog/NAT-06-14/README.md) et la fiche TRL du cas.

## États du sol et stockage d’eau

| Cas | Réponse du chemin |
|---|---|
| Sol légèrement humide ou en séchage | Utiliser le champ d’exposition et de rétention de la station et le profil [SOIL d’état](../../../evoria-advanced-soil-earth-engineering/references/moisture-and-surface-states.md). Garder relief et granularité sous variation locale de teinte et de rugosité. |
| Boue | Réserver la matière fine cohésive aux zones compatibles avec rétention, drainage et usure. Caler son épaisseur, l’état de saturation et sa variation avec la microtopographie. |
| Microdépression | Mesurer fond, pourtour et point de surverse dans le repère du terrain. Un creux ouvert peut drainer rapidement. Une terre humide suffit si l’état de mouillage est connu et que la cote d’eau ou la retenue demeure inconnue. |
| Flaque | Intersecter la surface d’eau libre avec une cuvette ou une retenue réelle. En stagnation garder une cote de surface commune et des bords cohérents avec la cote du seuil. Au-delà, raccorder à l’exutoire. Consommer [WAT-086](../../../evoria-advanced-waterways-engineering/references/index.md#wat-086) ou une source approuvée compatible. |
| Gel, neige ou dégel | Consommer `SurfaceState` et NAT-10. Garder le sol nu paramétrable, les masques de rétention séparés, un couvert saisonnier plausible et l’impact local du dégel sur la surface. |

Les profils décrivent un état de représentation et les décisions de raccord. Les volumes, débits et chronologies simulés relèvent des fournisseurs WAT, Fluides et Atmosphère. Si une animation est demandée et nécessaire, laisser WAT produire ou adapter le module, ses cotes et sa preuve. TRL fournit le support et les masques, avec provenance, unité, validité et comportement en cas d’absence. [Ports hydrologiques](../../../evoria-advanced-waterways-engineering/references/modular/ports-and-profiles.md)

### Flaques et rigoles en source Blender

Construire le lit avant l’eau. Échantillonner le support évalué, isoler la zone réellement retenue et relever la cote du seuil de débordement. En stagnation, produire une surface au niveau de la gravité sur un volume d’eau délimité par la cuvette. Découper les bords sur le relief et mesurer profondeur, emprise et mouillage. Sur un versant, connecter le chenal de collecte à la cuvette ou à un exutoire par des cotes décroissantes. Garder à part le stockage horizontal et le film d’écoulement incliné. Une représentation statique locale convient à une simple flaque sans évolution demandée.

Utiliser une eau douce diélectrique autour d’un IOR de 1,333, avec réflexion selon l’angle, transmission du fond et atténuation par l’épaisseur. Varier la turbidité du clair au chargé de fines, avec la profondeur et le substrat. Réserver les rides aux cas plausibles et conserver la cote d’équilibre. Dans Blender, comparer en vue plongeante et rasante le fond, les cailloux immobiles enchâssés, les débris qui touchent la rive et le film d’humidité. Regrouper le lit et ses états dans la source éditable. Toute adaptation du relief demande une nouvelle intersection et une nouvelle lecture des niveaux.

## Longer ou traverser un ruisseau

En rive, vérifier berge, espace de marche, cote de l’eau, courant, zone inondable et végétation riveraine. Suivre la terrasse ou le replat naturel sans couper le chenal, supprimer le talus utile ou enfouir les plantes aquatiques. Interroger les emprises WAT dans le même repère. [Berges et interfaces végétales](../../../evoria-advanced-waterways-engineering/references/ecology/aquatic-interfaces.md)

Pour une traversée, n’utiliser qu’une interface de passage documentée et disponible. Vérifier, dans la section et aux deux atterrissages, la cote d’eau pertinente, la profondeur maximale sur l’itinéraire, le courant, la stabilité des appuis, les ressauts et l’enveloppe praticable du contrôleur. Vérifier également l’état et la variation des conditions visibles. Un gué [WAT-102](../../../evoria-advanced-waterways-engineering/references/index.md#wat-102) avec appuis GEO compatibles est un point de départ. GEO-102 apporte une arène granitique si le matériau parent le justifie. Les pierres porteuses viennent des références du gué. En cas d’information manquante ou de profil incompatible, signaler la cause, dévier vers un passage vérifié ou terminer le tracé avant le chenal. La création d’un ouvrage ou d’un nouveau module WAT relève d’une demande dédiée.
