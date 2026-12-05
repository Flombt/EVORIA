# Consommation des états et bilan partagé

| Donnée | Contrat pratique |
|---|---|
| `WeatherSample` et horloge | Températures d’air et de surface en °C, point de rosée, précipitations, vent, abri et temps du fournisseur. Conserver cadence et validité. Pour une phase mixte, documenter comment les flux liquide et solide sont répartis. |
| `SurfaceState` du fournisseur | Lire film et capacité en mm, humidité interne avec sémantique et unité, neige en mm équivalent-eau et épaisseur en m, glace et historique. Renseigner durée, domaine et valeur initiale. Un scalaire `0..1` est une couverture ou un remappage déclaré, avec courbe et plage. |
| Récepteur | ID et type de matière, normales du support, rétention, exposition, masque de contact, saturation visuelle et courbes PBR locales. Un éventuel masque de salissure garde sa provenance. |
| WAT et fluides | Identifiant du corps d’eau, cote et courant, interfaces de liquide ou glace et flux de ruissellement. Conserver datum, sens et unités. |
| Éclairage | Reçoit matériau, film ou dépôt et normale selon son contrat. Le récepteur écrit sa contribution locale sans remplacer les paramètres d’un autre système. |

Vérifier qui détient chaque stock. Appliquer le [bilan hydrologique existant](../../evoria-advanced-atmosphere-weather-engineering/references/hydrological-cycle.md) si un transfert est dans la demande. A un pas, chaque quantité transférée est retirée d’un seul stock et ajoutée au destinataire, dans une unité commensurable. Une fonte se répartit entre film, infiltration ou ruissellement. Distinguer quantité disponible, taux et état visuel, borner chaque transfert à la quantité disponible, et vérifier le résidu du bilan sur un témoin. Une flaque WAT possède un seul plan d’eau porteur du volume.

Partager valeur courante, validité et timestamp pour la réactivation. Grouper mises à jour par cellule ou matière et garder une réponse spécifique par instance lorsque visible. Une source Blender stocke profils et masques dans ses données. Une démonstration expose uniquement les contrôles utiles. Pour une connexion Unity demandée, choisir les variantes PBR et les encodages selon le shader HDRP réellement résolu.
