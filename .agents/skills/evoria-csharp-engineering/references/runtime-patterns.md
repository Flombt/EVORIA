# Configuration et cycle de vie C# dans Evoria

## Choisir le propriétaire des données

| Usage | Configuration | État par instance et contrôle |
|---|---|---|
| Caméra | `ExplorationCameraSettings` fournit hauteur, vitesse, sensibilité et FOV | Le rig possède la rotation, la vitesse verticale et la capture du curseur. Vérifier deux activations successives et le retour après une perte de focus. |
| Temps et météo | Durées, intensités et courbes dans un profil partagé | Le composant météo possède le temps de transition et publie un instantané courant. Un consommateur activé après une averse reçoit l’humidité actuelle. |
| Végétation | Courbes de vent, limites de variation et références d’espèce dans la configuration | La parcelle possède ses instances et sa seed. Deux parcelles partageant le profil conservent des identités propres. |
| Faune | Clips et vitesses en fonction de l’allure | L’animal possède sa pose et son état de locomotion. Un changement d’allure ne modifie pas le profil des autres instances. |
| Rendu | Pipeline, qualité et profils de Volume sérialisés | Le contexte de rendu identifie ce qui est actif pour la caméra. Un essai de réglage runtime doit isoler les profils ou valeurs modifiés. |
| Restauration à terme | Règles du futur prototype écologique | Le système propriétaire produira ses observations de sol ou d’habitat. Les consommateurs existants pourront accepter un signal défini au jalon concerné. |

## Rendre l’intégration observable

1. Définis un état initial valide sans dépendre de l’ordre implicite entre instances. Quand une référence est obligatoire et manquante, indique le composant et le champ dans l’erreur et interromps l’activité de ce composant.
2. Pour un événement, souscris avec un propriétaire identifiable et un désabonnement symétrique. Après souscription, lis aussi l’état courant si une valeur doit être disponible immédiatement. Vérifie les déclenchements après désactivation, destruction de scène et rechargement.
3. Garde la boucle qui met à jour beaucoup d’objets dans une structure qui favorise un parcours direct. Mesure sur le volume prévu les recherches de composants, allocations, copies et synchronisations. Déplace le calcul vers Jobs et Burst si la mesure justifie le coût de préparation et de récupération. Termine les jobs qui utilisent une ressource avant de la libérer.
4. En cas de migration de données, teste une instance configurée avec les anciens champs et une instance créée à neuf. La réouverture d’un prefab ou d’une scène doit montrer les valeurs attendues. [Tests du projet](../../../../docs/VALIDATION.md)
