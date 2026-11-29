# Fiche de conception d’une caméra Evoria

## Comportement et jalon

- Jalon, scène, profil, mode et propriétaire de la pose
- Trajet, vitesse, obstacles et hauteur des yeux. Entrées à rejouer et matériel visé
- Changement perceptible recherché et cas d’acceptation du [Camera Laboratory](../../references/validation-benchmarks.md)

| Décision | Paramètres, unités et limite |
|---|---|
| Moteur et capsule | |
| Vitesse, accélération, regard et horloges | |
| Pose de base, ordre des couches et collision de caméra | |
| Pas, head bob, sway, shake et respiration | |
| FOV, exposition, effets optiques et réglages utilisateur | |
| Météo, état aquatique, végétation et audio | |
| Replis par qualité et par API | |

Pour chaque état reçu, indique producteur, repère, unité, cadence, validité et réaction après téléportation. Pour chaque effet ajouté, indique comment l’isoler et comment le profil Comfort le traite. Enregistre le profil de comparaison, le budget de trame identifié et les ressources nécessaires dans le [rapport d’essai](camera-validation-report.md).
