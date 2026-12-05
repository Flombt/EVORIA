# Audit botanique, graphique et technique

## Classer les preuves par trait

| Axe | Critère et preuve |
|---|---|
| Identification | Nom scientifique, synonymes éventuels, stade et station. Forme vérifiée par clé, document botanique ou plusieurs observations pertinentes. |
| Silhouette | Rapport hauteur-largeur et volume de couronne, axes et vides visibles sur silhouette neutre à deux angles. |
| Collet et racines | Évasement lisible, continuité des jonctions et appuis en coupe, architecture et repli hors vue plausibles, empiètement vérifié sur le décor. [Contrôle en contexte](terrain-root-integration.md#contrôle-des-racines-en-contexte) |
| Surfaces ligneuses | Profondeur et silhouette des fissures dominantes, raccords des charpentières, continuité de fibre, densité UV, défauts de répétition et réponse lumineuse à quelques centimètres. |
| Organes | Feuilles, aiguilles, bourgeons, écorce et structures reproductrices correspondantes à la saison. |
| Microhabitats | Lien entre forme, organisme, support, secteur, saison et niveau de représentation. |
| Intégration graphique | Sources de matière, pas de répétition forte, relief et teinte calés, ombres et transparence lisibles à plusieurs distances. |
| Mouvement et performances | Vent, attaches, transition LOD et contact cohérents en Player. Mesures versionnées et statut de la cible. |

1. Pour le botanique, compare l’atlas, la fiche d’individu et des images ou coupes dont l’espèce et la station sont connues. Note les inférences et les choix stylisés. Un écart peut être justifié par l’âge, le site ou la direction artistique.
2. Pour le tronc, le collet et les charpentières, observe à 3–8 cm et 20–50 cm de la surface, puis depuis le parcours. Inspecte en Solide, filaire et matériau sec/humide, avec lumière diffuse et deux rasantes. Repère creux plats, coutures, fibres étirées, motifs périodiques et mousse uniforme. Pour les autres organes, utilise les poses de référence à 10 cm, 50 cm, 2 m, 10 m et 50 m selon leur taille et le parcours. [Standard du tronc](workflows/trunk-bark-standard.md)
3. Pour la géométrie et le rendu, affiche branches, racines, colliders, poids de vent, triangles, UV, normales, masques et LOD. Isole couleur, profondeur, ombres et motion vectors. Vérifie les contacts près de la caméra, les désalignements aux jonctions et les disparitions après animation.
4. Rejoue vent et mouvement, puis le profil de repli et le scénario dense. Note la résolution, l’équipement, le profil, la position de caméra et le coût. Évalue l’importance de chaque défaut et sa fréquence. Une fonctionnalité sans accès au rendu ou à la plateforme garde un statut à vérifier.

Avant d’admettre un nouvel arbre, relire les contrôles du tronc, dont T17, T18, T21, T34 et T39, ainsi que T22 pour une cavité visible. Documenter les conditions de vue et l’état. Une fissure dominante sans profondeur observable au cadrage utile, un raccord qui se brise ou une réponse qui garde une ombre directionnelle fixe demande un retest de la zone. Consigner séparément les résultats obtenus en Blender et la qualification en jeu.

[Feuille d’audit réutilisable](../assets/templates/tree-audit-report.md) · [Audit visuel Evoria](../../evoria-visual-quality-audit/SKILL.md) · [Laboratoire](tree-laboratory.md)
