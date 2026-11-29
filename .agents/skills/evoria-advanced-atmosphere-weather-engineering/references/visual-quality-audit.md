# Audit graphique en mouvement et par distance

Règle d’abord une pose et une exposition fixe pour identifier l’illumination. Choisis une prise proche, moyenne et éloignée selon la taille du phénomène, puis un parcours incluant rotation, déocclusion et changement de milieu. Reprends la même date, seed, pose initiale, FOV, qualité et résolution. Change un paramètre à la fois pour le diagnostic. Rejoue ensuite le cas combiné avec exposition, VFX, eau et végétation de la scène. [Laboratoire](weather-laboratory.md)

| Aspect | Contrôle |
|---|---|
| Géométrie | Angle des disques, horizon, direction et contact des ombres, occultation, parallaxe de précipitation, dépôts orientés, reflet |
| Signal | Luminance et contraste par distance, exposition et tonemapping, perte dynamique, couleurs hors référence |
| Mouvement | Apparitions brutales, resets, traînées TAA, scintillement des particules, recouvrement ou rémanence du flash |
| Échelles | Répétition des volumes, transitions de LOD, raccords du brouillard, résolution d’ombres et cohérence en lointain |
| Coût | Mesurer dans un Player identifié si la cible est la jouabilité, après chauffe et sous mêmes conditions |

Pour une comparaison, capture les mêmes instants juste avant, au pic et après l’événement. Archive graphiques, données et captures, puis classe les défauts observés par gravité. Un mouvement subtil ou l’arrivée d’une ombre se vérifient en séquence depuis le moteur. Enregistre l’état de la validation lorsque la scène ou le Player attend son implémentation. [Audit visuel d’Evoria](../../evoria-visual-quality-audit/SKILL.md), [rapport type](../assets/templates/weather-validation-report.md)
