# Catalogue d’entrée et décisions de pose

| Entrée conceptuelle | Données et validité |
|---|---|
| Configuration et carte | Version de règles, seed, repère en mètres, datum, grille, IDs de zone/cellule, sources des champs, résolution, ordre et couverture. Pour une relance, conserver le même instantané de cartes et de profils. |
| Ressource | ID stable, révision, chemin source résolu, statut de l’étape, variantes admises, dimensions, pivot, emprise et attaches. En intégration, vérifier références ou GUID et dépendances. |
| Station | Identité NAT-11, pente, normale, profondeur de sol, humidité et lumière selon leur convention, secteur de couvert, substrat et voisinage. Consommer plages et provenance. |
| Placement local | Coupe de support et points d’appui, enveloppes racines/couronnes/collisions, règles de compatibilité et marges aux exclusions, zones ou retouches imposées. |
| Raccord | Référencer les ports terrain et WAT existants, version de profil, valeurs et tolérances de raccord. Les contraintes de débit restent validées par WAT. |

Pour des ressources préexistantes, rapprocher les noms et unités du contrat de [placement arbres](../../evoria-advanced-tree-ecosystem-engineering/assets/templates/placement-profile.json) et des [interfaces GEO](../../evoria-advanced-geology-ground-engineering/references/environment/contracts.md). Pour la source Blender, relever uniquement les propriétés indispensables dans le fichier, conformément à Model First. Une intégration explicite recueille les métadonnées dans la structure centrale du consommateur.

| Sortie conceptuelle | Contenu |
|---|---|
| Placement admis | `placement_id`, `asset_id`, révision et variante, transformation métrique, station, hôte ou support et attache, cellule propriétaire, règle et priorité. Conserver le seed ou sa clé de dérivation selon la révision du générateur. |
| Refus ou admission indéterminée | Zone, position ou port, contrainte, valeur demandée et observée ou inconnue, règle et IDs évalués. Distinguer absence de ressource, statut insuffisant, données manquantes, géométrie incompatible et restriction. |
| Delta | Ajouts, changements et retraits triés avec référence à la génération précédente et à l’instantané d’entrée. Conserver auteurs et placements verrouillés. |

Pour une quantité inconnue qui n’est pas demandée par la décision, continuer avec le statut `unknown`. Pour une quantité obligatoire inconnue, retourner la preuve nécessaire et réserver un état d’aperçu signalé si la mission le prévoit. Une préférence optionnelle absente peut réduire la confiance du score. Les motifs de refus servent à corriger données et catalogue. Le catalogue et l’équipe de production gardent la création et l’admission des modèles. Les matières et l’éclairage restent du ressort de leurs propriétaires.
