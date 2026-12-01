# Lighting Laboratory et Lighting Studio

## Bancs à préparer au jalon approprié

| Banc | Éléments et observables |
|---|---|
| Studio neutre LGT-035/036 | Collection de référence blanche, surfaces de test, sphères grise et chrome, charte, lumières sans dépendance au monde. Contrôler échelle, distribution des sources, hautes lumières, cartes et export. |
| Carré forestier | Clairière, arbres de bibliothèque, fougère et plantes basses, roche sèche/mouillée, sol de sentier, racines, cavité et pente qui fait écran. Sphères dans clairière, canopée et cavité. |
| Parcours aquatique | Bassin, cours d’eau, fond clair, chute et volume de brume. Un couple de rayons et vues objectivement placés vérifie l’interface et la visibilité. |
| Forêt dense représentative | Ensemble d’assets et trajet aux densités du jalon. Mesurer ombres proches/lointaines, LOD, volumes, indirect et reflets ensemble en Player. |

Garde le Studio distinct du carré naturel et de la scène représentative. Réutilise TreeLaboratory et les laboratoires des autres domaines si la scène existe. Choisis des positions enregistrées en macro à 20 cm, à 1 m, hauteur d’œil (référence actuelle 1,65 m), sous canopée, vers 10 m et 30 m, et en panorama selon le test. Ces distances donnent des prises répétables. Les LOD sont qualifiés séparément. Rejoue les poses fixes et une trajectoire de marche avec panoramique de rive. Inclure une trajectoire qui sort un reflet du champ et un aller-retour à l’interface de l’eau.

Injecte avec une fixture étiquetée seulement quand le producteur d’autorité manque ou quand une condition forcée sert à isoler le phénomène. Les essais partiels portent la portion réellement démontrée. Utilise une scène dupliquée ou un scénario de test réversible. Les assets source restent des références d’entrée. Identifie seed, horloge du test légitime, sources d’images et zones échantillonnées.

## Futur outil d’édition EVORIA Lighting Studio

- **Contrôle**. Sélection d’un profil LGT et d’un profil qualité, état de lecture/pause, scrub/date/site qui passent par le fournisseur autorisé ou une fixture locale, comparaison A/B et restauration de l’état initial.
- **Inspection**. Vecteurs Soleil/Lune et sens des rayons, éclairements et unités, phase, révision, zone, causes d’occultation, ciel/volumétrie, paramètres caméra, cascades, probes, méthode de réflexion et dernier rafraîchissement. Afficher l’origine des valeurs et les ruptures entre révisions.
- **Preuves**. Poses et trajets reproductibles, inventaire de l’asset HDRP et des passes, capture fixe et vidéo, journal des paramètres et défauts. Borner les coûts du mode diagnostic et prévoir sa désactivation en production.
- **Intégration**. Réutiliser les données de l’Atmosphere Studio ou des laboratoires d’assets disponibles. Le studio manipule un état de test. L’état permanent conserve ses propriétaires. Les modifications d’inspection n’entrent pas dans un export runtime.

## Exécuter un audit

1. Vérifie la configuration et le jalon. Définis la question et les seuils de décision avec leur justification. Choisis LGT, T, modèle, profondeur, plans et poses. Mets source, ciel et exposition en référence sur un plan et une sphère.
2. En présence du problème, isole une contribution. Vérifie ombres, indirect, reflets, volumes et transmission suivant le symptôme. Pour une ressource, comparer studio, laboratoire naturel et scène représentative aux mêmes paramètres de modèle.
3. Enregistre le fixe, le mouvement autour de la transition, les mesures et la méthode de repli. Utilise des photographies annotées avec conditions et un rendu de référence compatible. Pour le Player, suivre le [protocole de mesure](quality-performance.md). Documente les différences d’algorithme pour Blender et Unity.
4. Remplis [la fiche d’exécution JSON](../assets/templates/lighting-run.json), le [journal de capture](../assets/templates/capture-log.md) et le [rapport](../assets/templates/lighting-report.md) selon les preuves disponibles. La [matrice](test-matrix.md) définit les attentes et statuts. Vérifie la fiche avec `python scripts/lighting_catalog.py check-run <fichier>` depuis la racine du skill.

## Ordre de qualification proposé

1. Calibrer le carré minimal avec un arbre, une fougère, une roche et un bassin. Vérifier studio, contrats, soleil/lune, ciel, exposition et ombres directionnelles à un instant de référence.
2. Sur un jalon dynamique, échantillonner le jour-nuit, qualifier GI hybride, transmission et canopée, reflets/réfraction, mouillage, volumétrie et qualité.
3. Étendre à neige, glace, caustiques, éclairs, couches nuageuses, zones locales et streaming en fonction des résultats.
4. Tester phénomènes rares, RT optionnel, éclairage artificiel futur et références path tracing à la demande du jalon.
