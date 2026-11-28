# Éléments naturels de The First Valley

- **Début** 28 novembre 2026.
- **Responsable** Codex, chantier des éléments naturels.
- **État** Terminé à l’intégration de cette fiche.
- **Branche ou pull request** `codex/nature-first-valley`, [pull request #2](https://github.com/Flombt/EVORIA/pull/2).
- **Objectif** Créer et publier les éléments naturels du biome tempéré défini dans le README.
- **Périmètre** `Assets/_Project/Environment/FirstValley/`, `Assets/_Project/Audio/FirstValley/`, `tools/first-valley/`, les métadonnées Unity correspondantes, le registre, la validation et cette fiche.

## Vérifications au départ

- Relecture intégrale des cinq fichiers de `origin/main` à `fed3072`, puis des modifications de la branche du journal.
- La pull request du journal était le seul chantier publié. Aucun travail sur les éléments naturels n'était visible.
- Le dépôt ne contenait ni projet Unity ni modèle 3D. La réservation est annoncée sur la branche du chantier pendant la revue des règles du journal dans la pull request #1.

## Avancement et décisions

- Création de 24 modèles originaux pour le relief, les roches, la végétation, l’eau et la faune de la vallée tempérée. Export d’un FBX de la vallée assemblée avec 2 797 placements et sauvegarde de la source Blender.
- Création de 26 textures PNG, dont huit jeux PBR, et de trois boucles synthétiques WAV de 16 secondes. Ajout des métadonnées Unity et du [registre des assets](../ASSET_REGISTER.md).
- Densification des houppiers et adoucissement des transitions du sentier et des berges après inspection des premiers rendus.
- La Fondation Unity a été publiée pendant le chantier dans `3ab2893`. Le kit a rejoint `Environment/FirstValley/` selon l’architecture publiée. Le GUID existant de `Assets/_Project.meta` et les entrées du registre de la Fondation ont été repris.

## Vérifications

- Le lancement de Blender dans le bac à sable s’est arrêté au démarrage lors de la détection de Metal. Le lancement depuis l’image disque vérifiée, hors du bac à sable et avec l’autorisation de l’utilisateur, a permis les exports et le rendu.
- Les 25 FBX ont été réimportés dans Blender 4.5.16. La vérification couvre les UV, les coordonnées finies, le relief de 256 × 256 m et les 2 797 objets du FBX assemblé. L’export de l’assemblage signale des indices de matériaux réutilisés entre instances. Après réimport, l’ordre des emplacements correspond au modèle individuel pour chaque instance.
- Les 26 PNG ont été décodés, les trois WAV vérifiés (mono, 44,1 kHz, 16 bits, 16 s) et les 89 GUID Unity de la fondation et du kit vérifiés uniques.
- Le rendu Cycles final de 1 200 × 740 a été inspecté.
- Git LFS a confirmé le téléversement des 56 médias (74 Mo) et GitHub a ouvert la pull request.
- La Fondation verrouille Unity `6000.6.2f1`. Cet éditeur est absent du Mac utilisé pour ce chantier. L’import des nouveaux assets et les builds macOS et Windows restent à vérifier.

## Suite

- Reprendre les modèles ou le FBX assemblé lors de l’intégration graphique dans Unity HDRP. Préparer les niveaux de détail des arbres avant de tester une scène jouable, puis ajouter les animations de faune et régler l’eau et le son dans le moteur.
