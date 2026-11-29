# Caméra et sons de locomotion dans The First Valley

- Responsable · Codex
- Branche · `codex/valley-asset-pack`
- État · À intégrer
- Périmètre · Caméra subjective, marche, course, saut, nage et contact sonore dans la scène de vallée. Import du pack de respiration.
- Dossiers · `Assets/_Project/Scripts/Exploration`, liaison eau–joueur sous `FirstValley` et bibliothèque audio.
- Références · Compétences caméra subjective, C# Unity, audio environnemental et tests.

## Résultat

- La caméra accompagne les appuis, la course, le freinage, l’impulsion du saut, l’atterrissage et les mouvements de nage. Les contacts utilisent le déplacement obtenu après collision. Les rides d’eau et les sons suivent la même cadence.
- Le ruisseau se traverse à pied. La profondeur du bassin déclenche la nage. La position des yeux pilote l’immersion sonore, l’atténuation des ambiances et la reprise d’air.
- Les 44 sons de respiration et leur notice CC0 sont intégrés via Git LFS. Les 96 effets du premier dossier étaient déjà présents à l’identique. Le balancement est ajustable dans l’Inspecteur.

## Vérifications

Les fichiers WAV et les références, la syntaxe et les calculs de déplacement, d’immersion et de cadence ont été contrôlés hors moteur. Les premiers essais Unity ont révélé deux appels de raycast incompatibles, un démarrage sur une scène sans nom et des sources audio manquantes à la génération. Les corrections ont permis de générer la vallée avec les 63 modèles.

Les huit essais PlayMode sous Metal et les deux tests EditMode ont réussi sur macOS avec Unity `6000.6.2f1`. L’appui en marche a déclenché le clip audio et l’impact caméra sur la même image. Les Players et l’écoute en conditions de jeu restent à contrôler suivant le [protocole de validation](../VALIDATION.md#caméra-et-sons-de-locomotion).
