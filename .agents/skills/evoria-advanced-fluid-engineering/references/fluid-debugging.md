# Outils de création et diagnostic des fluides

## Inspecter et comparer sans changer le contenu

Une fenêtre d’éditeur peut afficher une coupe spline–lit–surface, sélectionner un profil, prévisualiser les réglages physiques, optiques et environnementaux et enregistrer un preset. Compare deux profils sur le même support, avec même volume, position, luminosité, seed et durée. Étiquette les champs en SI et affiche la valeur convertie du matériau. Prévois une copie de prévisualisation, des boutons distincts pour appliquer et réinitialiser et un delta des modifications de scène. Pour une écriture souhaitée, utilise `SerializedObject`, `SerializedProperty`, `Undo` et les API `AssetDatabase`/`PrefabUtility` selon cible, conserve les GUID et vérifie annulation, relecture et overrides. Limite le code UnityEditor à l’assembly éditeur. [Outils d’éditeur Evoria](../../evoria-editor-tooling/SKILL.md)

| Vue technique | Contrôles de lecture |
|---|---|
| Flèches de vitesse et lignes de courant | Repère monde, référence m/s, direction près du lit, zones sèches et inversion aux rives |
| Hauteur, profondeur et drainage | Coupe et carte de niveau, exutoires, stock, franchissement de selle et état des frontières |
| Pression, divergence et densité | Légende Pa, s⁻¹ ou kg/m³, histogrammes, résidu par itération et zones du masque fluide |
| Collisions et interface | Signe du SDF, normale, bande active, obstacles hors écran, trajectoire balayée et profondeur de pénétration |
| Température, fraction solide, transport | Unité K, plage et source de chaleur, chaleur latente et zones de mélange |
| Humidité, sédiments, turbulence et écume | Plage et seuils, temps d’accumulation, sources, advection et disparition |
| LOD, capacité et ressources | Tuiles actives, sous-pas, indices valides, redimensionnements et passes réelles |

Utilise des surcouches activables par développeur, un dump ponctuel pour le solveur et une légende stable à travers les captures. Prévois un chemin de build distribué où ces vues et compteurs lourds sont désactivés. [Profilage](fluid-performance.md)

## Remonter à la source des défauts

| Symptôme | Premier isolement | Confirmation |
|---|---|---|
| NaN, vitesse excessive, particules expulsées | Compter les non-finis et identifier la première passe, puis regarder pas, taille de cellule, dénominateurs, capacité et initialisation | Entrées bornées, même seed, relecture à moitié de pas, surface de collision visualisée |
| Fuite ou perte de niveau | Mesurer masse, entrées/sorties, cellules sèches, flux de joint et resets de tuiles | Boîte fermée puis contrôle de masse en domaine ouvert |
| Pénétration à vitesse élevée | Visualiser distance au solide et intervalle de collision | Tester géométrie mince, obstacle mobile et déplacement balayé |
| Fluidité variant avec le framerate | Journaliser ticks, interpolation et unités par seconde | Rejouer 30, 60 et 120 Hz avec la même séquence temporelle |
| Courant ou mousse qui recule à une couture | Afficher base tangente, champ orienté monde, UV et phase | Traceur entre sections et valeur de champ échantillonnée de part et d’autre |
| Rive qui clignote ou reflet qui disparaît | Figer niveau et caméra, isoler reflet, réfraction, profondeur et transparences | Frame Debugger puis panoramique avec objet quittant le champ |
| Voile ou ghosting excessif | Figer exposition, comparer volumes, VFX et historique temporel | Contre-jour, mouvement latéral et changements de résolution |
| Altération après désactivation/reprise | Identifier propriétaire des textures, buffers ou événements | Charger/décharger plusieurs fois pendant une demande de lecture asynchrone |
| Gain apparent absent en Player | Vérifier résolution, marqueurs, réglages et budgets du build | Rejouer un scénario comparable, avec CPU/GPU distincts |

En diagnostic physique, une visualisation des valeurs aberrantes précise d’abord la passe et le domaine. Pour l’optique, manipule une seule hypothèse par capture. Contrôle fichiers de profil avec le [validateur d’échange](../scripts/validate_fluid_profile.py) et les flux avec le [contrôle de bilan](../scripts/check_mass_balance.py). [Stabilité du solveur](navier-stokes.md) · [Protocole du laboratoire](validation-benchmarks.md)
