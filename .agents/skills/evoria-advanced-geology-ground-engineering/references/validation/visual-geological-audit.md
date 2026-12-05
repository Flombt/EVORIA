# Audit géologique, graphique et technique

Pour un audit demandé, cibler les critères liés à la question. Les contrôles de collision, d’import et de Player s’appliquent aux essais Unity prévus.

1. **Identifier.** Sélectionner la fiche et ses sources. Comparer l’asset à un témoin légendé et une échelle. Noter pourquoi la lithologie et le processus sont justifiés ou rester descriptif. Vérifier parent, phases et forme, puis vue en coupe, grains et axes. Écarter les fossiles, altérations ou raffinements minéraux sans analogue.
2. **Inspecter la géométrie.** Afficher clay, wireframe, vrais profils et coupes. Chercher primitives déformées par le bruit, surfaces gonflées, cassures projetées, vides peints, contact plat exposé et arêtes uniformes. Tester orthogonales et déplacement. Vérifier cage de bake, UV et normales tangentes. Si l’import est audité, comparer après réimport.
3. **Inspecter le signal.** Sec sous lumière douce et rasante, puis contexte et états. Contrôler teintes, compression, taille des grains et reflets. Vérifier que grain minéral, patine et colonisation peuvent être testés indépendamment. Le détail reste lisible sur une roche claire ou sombre sans contraste artificiel.
4. **Inspecter terrain et exposition.** Contrôler base, pente, joints et formes des dépôts. Chercher lévitation, intersections, couronnes sombres, alignements de scatter et coupures de tuiles. Explorer caméra et contrôleur, eau variable, lumières de jour/soir/nuit lorsque disponibles, disparition au LOD et stabilité de mips/ombres.
5. **Inspecter les coûts et la livraison.** Tester colliders et tags, taille, imports et GUID. Utiliser le protocole mémoire/CPU/GPU pour cas demandé, enregistrer passes réelles et objets du prefab. Vérifier studio, provenance, dépendances et portée du rapport.

| Gravité | Exemple | Décision |
|---|---|---|
| Bloquante | Ressource sans droit de réemploi établi, échelle erronée, passage bloqué, scène dépendante du plateau, identification majeure erronée | Corriger avant admission, puis rejouer les cas affectés. |
| Importante | Continuité de foliation fausse, cartes de normales inversées, grain surdimensionné, couture visible au trajet, budgets dépassés | Consigner preuve, solution ciblée et test de contrôle. |
| Locale | Détail discret hors trajet, approximation de signal signalée et mesurée | Documenter portée, preuve et acceptation avec la personne qui tranche. |

Relever l’ID, la révision, le cadrage et les mesures utiles au constat. Ajouter des captures dans le périmètre d’un rapport demandé. Qualifier cause établie ou à confirmer. N’actualiser le statut de production qu’à partir de ces observations. [Audit visuel EVORIA](../../../evoria-visual-quality-audit/SKILL.md) · [Tests](../../../evoria-testing-debugging/SKILL.md) · [Rapport](../../assets/validation-report.template.md)
