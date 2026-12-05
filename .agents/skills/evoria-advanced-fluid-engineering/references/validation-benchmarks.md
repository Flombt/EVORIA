# Fluid Laboratory et benchmarks de validation

Choisir des cas pour une étude de fluide ou une qualification en environnement demandée. La revue d’un `.blend` en `MODEL_ONLY` suit les [vérifications essentielles](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#vérifications-essentielles).

## Préparer une scène reproductible

Si le cas nécessite un laboratoire, réutilise le Fluid Laboratory disponible ou prépare le montage minimal demandé, avec unités en mètres et repères par station. Prépare dans chaque station une origine `O` au centre de l’interaction, `+Y` vertical et `+Z` vers l’aval ou dans le sens principal du mouvement. Fige les cotes, les dimensions et les repères de caméra dans la scène. Si le relevé est demandé, renseigne le [gabarit d’essai](../assets/templates/fluid-validation-report.md). Pour comparer des variantes, fige actifs, trajectoire, horaires, lumière, exposition, météo, seed et entrées. Les paramètres ci-dessous sont des points de départ pour un futur laboratoire. Le rapport fixe les valeurs et seuils avant capture. Les scènes du Player et de l’éditeur identifient le chemin testé.

Repères de caméra locaux autour de `O`, en mètres. Tous visent `O` sauf lorsque la station fixe la cible à une autre distance. Conserve le FOV horizontal de marche à 90° pour les vues de parcours et consigne le FOV des gros plans.

| Repère | Position ou trajectoire |
|---|---|
| `Rive` | `(2, 1.65, -2)`, puis pivot qui sort l’obstacle ou le reflet du champ |
| `Profil` | `(3, 1, 0)` et mouvement parallèle à `Z` de `-2` à `+2` |
| `Haut` | `(0, 4, -2)`, avec capture de coupe orthogonale si le test est quantitatif |
| `Macro` | `(0.12, 0.05, -0.15)`, cadre une mire d’échelle auprès de la goutte |
| `Ligne` | `(1, 0.3, -2)` à `(1, -0.3, -2)` en 3 s autour d’une nouvelle origine à la surface |
| `Côte` | `(4, 1.65, -8)` à `(4, 1.65, 8)`, viser la rupture de pente puis l’horizon |
| `Parcours` | Relier trois marqueurs rive, impact et zone large par une trajectoire horodatée posée au sol à 1,65 m |

## Stations et critères

| Nº | Paramètres de départ | Vues et critères |
|---|---|---|
| 1 · Pente comparative | Plaque de 2 m à 15°, 100 mL versés en 2 s à 20 °C par profil eau, huile, miel et résine. Enregistrer les viscosités et angles de contact des échantillons. | `Profil` et `Haut`. À 2, 5 et 15 s, comparer vitesse frontale, filaments et résidu selon les profils. |
| 2 · Mouillabilité | Angles de contact nominaux 30° et 110°, deux gouttes de 20 µL par support, inclinaison de 0° à 45° en 9 s | `Macro`. Vérifier rayon de contact, forme, angle de départ et coalescence. |
| 3 · Objet dans un liquide | Sphère de diamètre 5 cm et masse 0,10 kg, lâchée à 0,5 m au-dessus de bacs de 0,30 m de profondeur | `Profil`. Comparer pénétration, retour de surface et rayon de dépôt sur les 3 premières secondes. |
| 4 · Courant autour de rochers | Canal de 8 × 2 m, 0,30 m de profondeur amont, `Q = 0,30 m³/s`, rocher de 0,60 m et traceurs | `Rive` et `Haut`. Prouver déviation, sillage et comportement du bord après 20 s. |
| 5 · Cascade vers bassin | Hauteur de 4 m et débits prescrits de 0,05 puis 0,20 m³/s, 20 s par état, vent nul | `Profil` vers le pied, `Rive` vers le rebord. Lame, impact, écume, brume et son se raccordent. |
| 6 · Remplissage de flaque | Surface collectrice de 1 m² sans autre apport, capacité de 1,5 L, pluie équivalente à 12 mm/h pendant 5 min, infiltration et évaporation nulles dans le témoin | `Haut` puis `Rive`. Le stock témoin approche 1 L. Refaire avec sol infiltrant et tester l’aval avec 10 min de pluie. |
| 7 · Séchage | Sol, pierre et bois à humidité normalisée 1 au départ, air à 20 °C, humidité relative de 50 %, vent de 2 m/s, vues à l’ombre et au soleil | `Rive` cadrée au sol. À 0, 60 et 300 s, mesurer la décroissance par support et exposition. |
| 8 · Écume | Source active 5 s puis coupée, courant nominal 0,5 m/s, demi-vie visuelle de 4 s, obstacle de rive | `Haut` et `Rive`. Origine, contour et transport visibles. Contrôler la demi-vie sur le même traceur après la phase source. |
| 9 · Mélange miscible | Deux affluents de 0,05 m³/s chacun, traceur passif de 0,10 kg/m³ dans le premier, sortie ouverte | `Haut`. Relever front, dispersion et bilan. La concentration homogène idéale après mélange complet vaut 0,05 kg/m³. |
| 10 · Séparation huile–eau | Cuve de 0,25 × 0,25 m, 2 L par phase, masses volumiques 900 et 998 kg/m³, impulsion puis 20 s de repos | `Profil` et `Haut`. Vérifier l’ordre des phases et la masse de chacune. |
| 11 · Solidification | Deux dépôts de cire à 68 °C de 100 mL à t = 0, substrats fixés à 15 et 35 °C, jeu de propriétés de cire consigné | `Profil`. Suivre front, fraction solide, optique et bilan sur 120 s physiques. Pour la lave, ajouter une mesure de croûte et d’émission avec le profil du matériau. |
| 12 · Gel et fonte | Film d’eau de 1 mm à 0 °C, base isolée et flux de surface de −250 puis +250 W/m² pendant 1500 s physiques par phase | `Rive` et `Haut`. Comparer fraction, transmission et quantité d’eau restituée, avec même stock et flux intégrés. |
| 13 · Profondeur optique | Trois mires identiques à trajets optiques géométriques de 0,25, 1 et 2 m pour la vue étalon. Répéter en eau claire et trouble sous la même lumière. | `Rive` et `Ligne`. Courbe de décroissance, teinte, Fresnel, stabilité au franchissement. |
| 14 · Pluie sur feuilles | Une feuille exposée et une protégée, 12 mm/h pendant 30 s, vent de 2 m/s avec rafale à 6 m/s à mi-parcours | `Macro` et `Rive`. Suivre dépôt, fusion et détachement jusqu’à 30 s après l’arrêt de la pluie. |
| 15 · Flottabilité | Trois cubes de 10 cm de côté, masses volumiques relatives 0,5, 0,9 et 1,2 dans un fluide uniforme | `Profil`. Fractions immergées des flotteurs après stabilisation, objet dense au fond, couple et dérive. |
| 16 · Vagues et plage | Plage de pente 1:20, niveau de marée fixe, hauteur de vague de 0,40 m au large, période 3 s, incidences à 0° et 30° | `Côte`. Suivre phase, sens de déferlement, ressac et bande humide sur dix périodes. |
| 17 · Boue à seuil | Couche de 3 cm, `ρ = 1600 kg/m³`, `τ_y = 45 Pa`, pentes de 3° et 10° | `Profil`. Mesurer départ du front et fluage sous seuil sur 30 s. |
| 18 · Inondation locale | Réservoir amont de 4 m³, lit sec de 2 m de large à 3 % de pente, seuil levé à t = 0 et sortie ouverte | `Haut`. Profondeur positive, temps de parcours du front, conservation avec flux cumulés sur 30 s. |
| 19 · Qualité et coût | Échauffement de 30 s et deux trajets de 60 s par qualité, même build, météo et API | `Parcours`. Mesurer temps de trame, CPU/GPU et mémoire résidente, puis relier les écarts aux passes. |
| 20 · Mouvement et ralenti | Panoramique de 90° en 3 s et passage à la ligne d’eau, relecture à 0,25×, rendus à 30, 60 et 120 Hz si disponibles | `Rive` et `Ligne`. Repérer popping, scintillement, latence des interactions et variation artificielle avec le framerate. |

## Invariants et preuves

Indique le contrat de la méthode avant les observations, qu’il s’agisse d’une approximation perceptuelle ou d’une simulation quantitative. Pour un solveur, mesure masse, flux et quantité de mouvement lorsque garantis, stabilité, conditions aux limites et flottabilité. Ajoute un repos avec surface horizontale au-dessus d’un lit incliné pour l’eau peu profonde. Consigne divergence ou écart de densité, nombres non finis, sous-pas, cas de sortie de domaine et variations de résolution ou de fréquence. Définis les tolérances absolues et relatives à partir de l’échelle de l’essai et de la sensibilité du résultat.

Pour un bilan de masse, exporte `time_s,mass_kg,in_kg,out_kg` avec une ligne d’état initial et des compteurs cumulés d’entrée et de sortie initialisés à zéro. Mets les transferts internes hors des compteurs et borne le domaine. Le résidu à chaque instant est `M(t) - M(0) - in(t) + out(t)`, à comparer en valeur absolue à `seuil_kg + fraction × max(M(0), in(t))`. La commande ci-dessous utilise des seuils d’exemple et s’exécute depuis la racine sur [un jeu de données synthétique](../assets/templates/fluid-mass-balance.csv).

```powershell
python .agents/skills/evoria-advanced-fluid-engineering/scripts/check_mass_balance.py .agents/skills/evoria-advanced-fluid-engineering/assets/templates/fluid-mass-balance.csv --absolute-kg 0.001 --relative 0.001
```

Vérifie aussi les critères de [qualité visuelle](visual-quality-standards.md), les interactions environnementales et les mesures en [Player](fluid-performance.md). Explique les dépendances, les unités, la capacité de changer de profil et les écarts constatés. Pour une qualification projet suivie dans le [rapport de validation Evoria](../../../../docs/VALIDATION.md), renseigne résultats, build et conditions. Utilise les statuts Prévu, Réussi, Partiel, Échec ou Indisponible selon les preuves recueillies.
