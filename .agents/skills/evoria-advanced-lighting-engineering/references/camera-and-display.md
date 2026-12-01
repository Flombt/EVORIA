# Exposition, affichage et confort à la première personne

## Contrat perception

La caméra possède exposition, mesure, adaptation et volumes locaux de perception. Le post-traitement applique les réglages de la caméra. L’éclairage publie les sources et le milieu. Valide les unités de lumière et la balance direct/diffus sur une scène neutre avant de mesurer le confort.

L’EV100 photographique correspond à `log₂(N²/t)` pour un nombre d’ouverture N et un temps de pose t en secondes à ISO 100. À sensibilité S, normaliser par `−log₂(S/100)` lorsqu’on rapporte le réglage de capture à ISO 100. Pour un posemètre réfléchi, la relation avec la luminance dépend de sa constante de calibration et de la géométrie. Relève le mode HDRP exact, le point de mesure et la compensation. Évite de convertir arbitrairement lux en EV100. Vérifie l’histogramme, et l’emplacement de la compensation et de l’adaptation dans la chaîne. [Override Exposure HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Override-Exposure.html)

| Mode | Choix | Épreuve |
|---|---|---|
| Audit fixe | Exposition verrouillée, balance et tone mapping documentés, effets esthétiques neutralisés si nécessaire | Mesurer contrastes à même caméra, même source et même signal, avec les deux niveaux d’éclairage du scénario si pertinent. |
| Jeu adaptatif | Choisir le mode de metering, masque ou pondération si supportée, et réglages par Volume. Calibrer limites, compensation et vitesses éclaircissement/assombrissement. | Regard sol–soleil et ciel/sol. Traverser clairière–sous-bois–clairière et grotte–extérieur. Vérifier des petites zones d’éclairage intense. |
| Immersion et impacts | Lire le volume applicable et éliminer les effets doublés entre matériaux, brume et post. Contrôler réponse aux éclairs et aux transitions. | Surface–immersion–surface puis éclair près/loin. Mesurer l’ampleur et la durée du retour, avec et sans option confort. |

L’œil passe entre régimes photopique, mésopique et scotopique. Ces états affectent perception des couleurs et contrastes. Une courbe de rendu est une simplification. Garde une nuit physique de référence et documente les aides de lisibilité nocturne. Lens flare, salissures, aberration, vignette et profondeur de champ servent aux modes qui les demandent. Donne au joueur des réglages pour réduire ou désactiver les variations agressives.

## Pipeline couleur et confort

- Travaille en linéaire et contrôle la chaîne texture, shading, exposition, tone mapping, color grading et écran. Évalue les opérateurs ACES/Neutral réellement disponibles sur charte et sphères. Consigne blanc de référence, étendue SDR/HDR, sortie écran et clipping. Comparer signal scene-referred et sortie fenêtrée ou écran dédié. [Standard de calibration](asset-calibration.md) · [Tonemapping HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Post-Processing-Tonemapping.html)
- Les hautes lumières de source peuvent contribuer au bloom. Mesure la zone et le signal avant la passe. Applique une option confort qui réduit amplitude, contraste, surface couverte et fréquence des variations d’éclair, garde une lecture de la direction et évite les flashs plein écran. Vérifie luminance et variation temporelle sur la séquence réelle. Une affirmation de conformité en photosensibilité demande une évaluation dédiée.
- Au changement de milieu ou d’état, vérifier l’historique d’exposition et de reprojection. Sur un cut ou un scrub, remettre à jour selon le mode de test et le fonctionnement du pipeline. Fixer la cadence de capture si l’on compare les historiques.

## Stabilité temporelle

Commence à résolution native, TAA et configuration fixe. Vérifie motion vectors des LOD et de la déformation, alpha clipping, mips et filtrage spéculaire, puis jitter, reconstruction, disocclusion SSR et volume. Examine les feuilles et brindilles à la taille du pixel, les reflets d’eau, les gouttelettes et les microcristaux. Rejoue déplacement rapide, retour arrière, flash, franchissement de cascade et variation de résolution interne. Désactive une passe pour localiser la contribution, puis réactive-la lors du retest. Pour tout upscaler, consigne résolution et historique, mode, pilote et API. Un flou global efface aussi les détails qui permettent de voir la cause. [Première personne](../../evoria-advanced-first-person-immersion/SKILL.md) · [Post-traitement](../../evoria-post-processing/SKILL.md) · [Tests T49–T55 et T60](test-matrix.md)
