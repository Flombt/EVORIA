# Diagnostic du rig, des signaux et des passes

## Préparer une vue de développement

Le panneau du futur Camera Laboratory peut choisir un profil, régler une copie des paramètres de locomotion et de confort, déclencher une secousse horodatée, sélectionner un état météo et capturer un trajet comparable. L’éditeur affiche source de la configuration, unité, bornes et courbes. Les opérations sauvegardées s’appuient sur les API Unity de sérialisation et d’annulation. Un essai en Play Mode travaille sur une copie. Dans le Player distribué, désactive les vues et captures de diagnostic qui consomment des ressources. [Outils Editor Evoria](../../evoria-editor-tooling/SKILL.md)

| Affichage | Information attendue |
|---|---|
| Moteur | Vitesse cible et réelle, accélération, état de locomotion, temps du tick, capsule, contact, normale et pente |
| Vue | Hauteur des yeux, pose de base et finale, offsets de position et rotation par couche, plafonds et correction d’obstacle |
| Appuis et impacts | Phase, distance, surface, amplitude de bob, intensités des shakes, seuils et horodatages |
| Projection | FOV horizontal/vertical, axe choisi, ratio effectif, near/far et coins de frustum |
| Environnement | État météo, abri, vitesse du vent, visibilité, immersion et distance signée, Volume HDRP actif et paramètres d’exposition |
| Coût | CPU main/render, GPU, nombre de requêtes et événements, allocation, passes, particules et historique effectifs |

Expose un bouton de neutralisation par couche, affiche la contribution avant et après bornage et horodate l’entrée. Un export limité à des repères communs facilite les comparaisons. Le [comparateur](../scripts/compare_camera_traces.py) contrôle pose de présentation, FOV et compteur de pas à ces repères. Pour des métriques GPU, conserve les captures et enregistrements du Profiler du build réellement concerné.

## Isoler la première cause

| Défaut | Isoler puis confirmer |
|---|---|
| Caméra dérive au repos | Figer entrée, lire pose de base et offsets. Chercher une addition sur la pose précédente, du bruit de contact ou un ressort jamais réinitialisé. |
| Bob contre un mur | Mettre en parallèle touche, déplacement réel et phase de pas. Vérifier que l’horloge des pas lit le mouvement résolu. |
| Saut, vibration sur marche ou clipping | Lire capsule, appui et hauteur avant de lire le lissage de la vue. Afficher coin du near plane et zones solides. |
| Angle différent selon FPS | Séparer souris, stick, ticks de simulation et rendu. Rejouer les entrées horodatées et vérifier unités et consommations. |
| Mouvement brusque après pause | Lire génération du mode, ancien delta, ressort, correction et volume après retour. Répéter au changement de focus. |
| Pluie à travers un abri ou manteau de brouillard | Isoler champ monde, couverture, VFX et fog, vérifier CPU/GPU et profondeur avec le Frame Debugger. |
| Effets sous-marins qui restent | Inspecter producteur, état de volume, distance signée de l’œil et transition audio après sorties répétées. |
| Artefact temporel ou flou instable | Comparer historique, vecteurs, distorsion et pipeline de transparence sous le même réglage de cadence et ratio. |

Photographie ou filme la scène avec l’effet seul puis avec composition complète. Mentionne appareil, profil, API et manipulations. [Audit visuel Evoria](../../evoria-visual-quality-audit/SKILL.md) · [Camera Laboratory](validation-benchmarks.md)
