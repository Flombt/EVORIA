# Assemblage depuis le catalogue approuvé

## Sélection, emprise et terrain

1. Relever datum, terrain, drainage, zones verrouillées, géologie, floristique et budget. Planifier le graphe, la coupe longitudinale et les nœuds avant de placer les meshes. Pour les confluences et biais de pente, réserver les transitions et longueurs nécessaires.
2. Filtrer la bibliothèque par statut `Approved`, version et dépendances également approuvées, gabarits de port, orientation, courbure, pente, largeur, profondeur, débit, emprise et compatibilité écologique. Exclure les candidats qui dépassent les contraintes dures. Classer le reste par erreur de raccord, coût estimé, diversité, visibilité et pénalités de terrain. Trier les ex æquo avec une clé stable, par exemple ID et variante. Échantillonner une variation seulement si la demande en a défini le domaine. Sauvegarder la seed, la révision, le terrain, les choix et leurs scores.
3. Ajuster les splines par abscisse curviligne. Contrôler tangentes, continuité de coupe, longueurs, gabarits et distance entre rives. Comparer les cotes avec le terrain et publier les conflits avec les volumes solides. Demander au propriétaire du terrain une mutation si le lit ou le relief en dépend. Dans un maillage de terrain trop grossier, un lit local raccordé peut conserver les coupes et la collision sans trou visuel.
4. Lire les ports et plages de la source. Suivre la politique d’édition du profil puis mettre à jour niveau, largeur, section, vitesse, déformation, colliders et masque de contact dans les domaines validés. Recalculer les coordonnées métriques du matériau pour conserver l’échelle visuelle. Générer la surface de liaison depuis les coupes approuvées si ce mode a été validé. Préserver les placements manuels verrouillés. Respecter les dépendances, le budget et les classes de port. Si le filtre rend l’ensemble vide, retourner la position et la raison, avec classe, dimensions, état, références candidates et gabarit manquant. Présenter un aperçu interactif des placements et changements avant application. Garder l’annulation du lot et un journal de décisions.

## Raccord géométrique et hydrodynamique

Après pose, comparer centre et normale, tangente, largeur, cote d’eau, cote de fond, profondeur, section et bord des profils dans le même référentiel. Échantillonner toute la coupe et un ruban de part et d’autre avec détection de trous, double surface, flottement et intersection au repos et aux niveaux extrêmes. Pour une géométrie continue, le contour de rendu peut franchir les limites logiques des tronçons et conserver des ports de données distincts. En cas d’écart, choisir une transition approuvée ou refuser la paire.

Contrôler le débit signé, le champ de vitesse avec traceurs à vitesse réelle, la phase commune des ondes, la direction des UV, les normales/tangentes, le matériau (ou sa zone de mélange), l’épaisseur, la transmission et l’extinction de l’écume. Les marges peuvent ralentir et les recirculations être locales sans annuler le courant au raccord. Documenter une discontinuité de débit par un apport, un stockage ou une perte. Vérifier de près, au ras de la surface, sous fort contraste, la nuit, sous eau claire et aux changements de LOD. Les masques de mousse suivent leurs zones d’émission hydraulique.

## Rapport de manque

Inclure le nœud ou l’intervalle de spline, source et sortie prévues, filtre bloquant, profils disponibles rejetés, candidat ou transition à produire, niveau et débit à respecter. Une démonstration de laboratoire peut afficher des marqueurs de diagnostic. Les modules prévus au catalogue restent `Planned` jusqu’à production et validation.

[Profils et ports](ports-and-profiles.md) · [Laboratoire](../validation/water-laboratory.md) · [Réseau et bilan](../hydrology/network-and-states.md)
