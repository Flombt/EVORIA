# Mesurer un parcours et attribuer son coût

## Préparer la comparaison

1. Identifie révision, version Unity, build, système, GPU et pilote. Relève profil, API graphique, résolution de sortie et interne, rendu dynamique, upscaler, VSync, limite d’images/s et mode d’alimentation. Garde les mêmes réglages entre essais. Si tu enlèves temporairement une limite pour identifier le goulot, consigne ce réglage.
2. Choisis le [parcours de référence](../../../../docs/GRAPHICS_PIPELINE.md#vues-et-parcours-de-référence), une durée et un point de départ. Stabilise l’import, les shaders, le streaming et l’exposition pour les mesures à chaud. Mesure à part le chargement à froid s’il est en cause. Évite de mélanger les trames de capture d’outils avec un résultat de débit normal.
3. Mesure le comportement global dans un Player représentatif. Utilise un Development Player avec Profiler pour attribuer le coût si nécessaire. Le Deep Profile et les captures de trame peuvent perturber le temps observé. Répète le parcours, indique la durée et rapporte la médiane et le 95e percentile des temps de trame en millisecondes ainsi que les pointes reproductibles.

À 60 images/s, une trame vaut environ 16,67 ms. Analyse CPU et GPU selon leur chevauchement réel ainsi que les attentes de présentation. Les additionner ne décrit pas le temps de trame.

## Choisir l’expérience suivante

| Symptôme | Vérification | Intervention à comparer |
|---|---|---|
| CPU main élevé | Timeline, allocation, appels liés aux objets ou à la physique | Cadence de mise à jour, réutilisation et lotissement après attribution |
| CPU render élevé | Draw calls, SetPass, éligibilité des renderers et matériaux | Instanciation, SRP Batcher, GPU Resident Drawer ou regroupement adapté |
| GPU sensible à la résolution | Passe dominante, overdraw, lectures de textures, coût d’échantillonnage | Transparences limitées, distance ou résolution de passe, upscaler mesuré |
| GPU sensible à la densité | Ombres, géométrie, végétation, LOD | Distance de visibilité, LOD, ombres par qualité et occlusion |
| Hausse de mémoire ou à-coups | Captures comparables, résidence des textures et chargement | Compression ou streaming par cible, correction des allocations ou déchargement |

1. Définis pour chaque sous-système mesuré une enveloppe (temps GPU ou CPU, instance/voix ou mémoire), un cas de charge et la qualité minimale à conserver. Pour des passes interactives, garde une marge pour les pics du parcours. Une enveloppe devient une décision du projet après une mesure représentative.
2. Après un changement, compare données brutes, vues et déplacement. Si le ralentissement reste, isole la deuxième hypothèse dans une exécution séparée. Si le gain déplace le goulot, indique la nouvelle limite.
3. Évalue une résolution dynamique ou un upscaleur dans un scénario dédié. Relève résolution d’entrée, mode, bénéfice, scintillement et traînées, ainsi que le rendu du repli. Pour une comparaison de plateformes, recommence le protocole sur le matériel cible.

## Format d’un relevé

| Build et scénario | Réglages et matériel | Images/s et ms médian / p95 | CPU main / render, GPU | Mémoire et passe dominante | Captures |
|---|---|---|---|---|---|
| Avant | API, profil, résolutions et limites | Mesure | Mesure | Mesure | Vues et trajet |
| Après | Paramètre modifié | Mesure | Mesure | Mesure | Même référence |

Ajoute les métriques spécifiques qui expliquent la décision. Indique quand un compteur ou un format de capture n’est pas disponible sur la cible. Consigne le résultat et les journaux utiles dans la [validation du projet](../../../../docs/VALIDATION.md).
