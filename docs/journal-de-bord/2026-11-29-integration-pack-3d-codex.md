# Intégration du pack 3D dans The First Valley

- Responsable · Codex
- Branche · `codex/valley-asset-pack`
- État · À intégrer
- Périmètre · Import du pack 3D fourni, placement dans la vallée, regroupement des ajouts Unity et préparation de la scène de démarrage sur PC et Mac.
- Zones de travail · `Assets/_Project/Environment/AssetPack`, générateur de The First Valley et documentation d’intégration.

## Résultat

- Modèles importés dans le projet Unity · 17 animaux en pose fixe, 10 modèles d’arbres et de bois mort, 17 plantes et champignons, 12 éléments de terrain et 7 ruines ou structures. Les sources Blender et les exports GLB, OBJ et MTL sont archivés hors de `Assets`. Les vignettes sont restées dans le dossier fourni, leur droit de redistribution n’étant pas documenté.
- La scène réunit l’environnement précédent, le ciel HDRI, les réglages Ultra, le cycle jour-nuit et la météo, l’eau interactive et les ambiances. Le pack de 96 sons est présent. Le son d’entrée dans l’eau rejoint la boucle de pluie déjà utilisée.
- Le menu de build choisit la scène de vallée pour la cible Windows ou macOS. Le journal, les idées et la checklist de production sont réunis dans la branche d’intégration.

## Vérifications

Les 63 FBX correspondent aux originaux, les 96 WAV ont été récupérés par Git LFS et leur format RIFF est lisible. Les vérifications hors moteur couvrent les GUID, la syntaxe C# et les placements sur le relief source. Unity `6000.6.2f1` était absent sur le Mac utilisé. La vérification des matériaux, du parcours et des Players Windows et macOS suit le [protocole d’intégration](../VALIDATION.md#intégration-du-pack-3d-dans-la-vallée).
