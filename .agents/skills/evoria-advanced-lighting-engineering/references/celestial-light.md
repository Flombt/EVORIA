# Soleil, lune et lumière continue

## Géométrie et calibration

Lis le site, la date, l’instant et les vecteurs publiés par l’astronomie. À site aligné, pour azimut A horaire depuis le nord et élévation h, la direction vers la source vaut `(cos h sin A, sin h, cos h cos A)`. Oriente le rayon dans le sens opposé. Compare le disque, les ombres et le reflet sur une surface étalon. Vérifie indépendamment un nord tourné, un temps de midi solaire local et un éclairage rasant. Utilise le vecteur à proximité du zénith. [Repère du producteur](../../evoria-advanced-atmosphere-weather-engineering/references/astronomical-calculations.md)

Le diamètre apparent solaire terrestre avoisine 0,53°. USNO utilise environ 16 minutes d’arc de rayon moyen dans sa convention de lever. Le rendu peut autoriser un diamètre du disque distinct du diamètre qui conditionne le spéculaire et la pénombre selon technique. Mesure la pénombre et indique toute exagération artistique. Pour le direct, conserve l’éclairement normal au sol issu du modèle et la chromaticité. Applique une seule fois les facteurs globaux de transmission et d’occultation, puis les ombres locales. Avec Physically Based Sky, vérifie dans le package où le direct, le disque et la diffusion du ciel consomment l’atténuation. Mesure un plan horizontal et un plan normal, sous ciel dégagé puis derrière le relief. [USNO, lever et crépuscule](https://aa.usno.navy.mil/faq/RST_defs) · [Propriétés source HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/reference-light-component.html)

## Contrôles par phase

Les phases servent de points de comparaison sur des fonctions continues d’élévation solaire, des masques d’horizon et états météo. Les coupures conventionnelles sont relatives au centre géométrique du Soleil et à l’horizon horizontal. L’apparition du bord apparent sur horizon dégagé est une autre mesure. USNO emploie approximativement −0,8333° du centre géométrique pour l’horizon conventionnel au niveau de la mer. Le relief et l’air local déplacent la visibilité effective. [USNO](https://aa.usno.navy.mil/faq/RST_defs)

| Phase ou cas | Contrôle d’éclairage |
|---|---|
| Nuit profonde, soleil sous −18° | Vérifier astres, airglow, phase lunaire et contraste clairière/canopée. Le ciel de jour et ses bakes doivent avoir une politique de transition. |
| Aube astronomique, −18° à −12° | Gradient discret à horizon dégagé. Les étoiles s’effacent suivant le fond du ciel et l’exposition. |
| Aube nautique, −12° à −6° | Les silhouettes des plans lointains se séparent au fur et à mesure. Contrôler vallée et belvédère au même instant. |
| Aube civile, −6° au lever | La diffuse et la visibilité progressent. La rosée vient de l’état du monde. Vérifier les surfaces d’orientation différente. |
| Heure bleue | État diffus dépendant du Soleil rasant et du ciel. Comparer haut/bas et champs de vue au lieu de choisir une heure fixe. |
| Lever, sommet ou horizon dégagé | Vérifier premier direct au sommet, allumage progressif puis entrée dans la vallée. Le diffus éclaire les zones masquées. |
| Heure dorée matinale | Consommer le direct et le ciel pour des directions et couleurs différentes. Vérifier ombres longues, feuilles et relief. |
| Matinée dégagée | Suivre le motif de canopée et les reflets. Lire la progression de séchage fournie par météo. |
| Midi solaire | Tester la culmination propre au site, les ombres courtes relatives, les hautes lumières et la séparation direct/diffus. |
| Après-midi | Vérifier déplacement continu, contraires éventuels d’une pente et changement des reflets avec l’observateur. |
| Fin de journée et heure dorée du soir | Suivre longueur des ombres, contre-jour et bord de rive. La visibilité locale peut baisser avant le coucher. |
| Coucher et crépuscules du soir | Le direct s’éteint localement tandis que ciel et nuages élevés peuvent rester éclairés. Rejouer les bandes de crépuscule en sens inverse. |
| Retour à la nuit et minuit | Garder les interpolations, révisions et caches cohérents au franchissement de date. Vérifier la priorité lunaire et la disparition du direct solaire. |

Étendre l’échantillonnage aux équinoxes, solstices, hautes latitudes et soleil toujours au-dessus ou au-dessous de l’horizon si le biome le demande. Rejouer un changement de météo à la même phase. Prévoir pause, scrub, avance rapide, changement de date et reprise sans rejouer les événements anciens. Pour un time-lapse, évalue la courbe au temps du monde et fixe la politique de l’exposition selon [la caméra](camera-and-display.md).

## Lune et nuit

Un astre lunaire peut être visible le jour. Consomme sa direction et sa phase réelles. Le flux lunaire varie avec l’angle de phase, la distance, l’élévation, les nuages et le site. Une fraction éclairée du disque ne fournit pas à elle seule une loi d’éclairement. Compare clairière, eau et branchages entre pleine lune, nouvelle lune et croissant. Vérifie les ordres de grandeur [photométriques](photometry-pbr.md) à exposition fixe avant d’essayer l’adaptation en jeu.

Choisis une source dominante d’ombre de cascade avec un critère d’éclairement visible et une hystérésis adaptée. Si la source secondaire est visible, lui donner une contribution compatible qui respecte son énergie et ses limites d’occlusion. Vérifie T17/T18 au franchissement. Garde des étoiles et l’airglow dans l’environnement, selon occultation et ciel. La Voie lactée et les aurores demandent une vérification indépendante pour tout apport indirect ou reflet. Pour la scène d’auteur nocturne, indique l’écart entre rendu réaliste et aide de visibilité. [Ombres](shadows.md) · [Phénomènes atmosphériques](atmospheric-light.md) · [Audits LGT-001 à LGT-016](lighting-profiles.md)
