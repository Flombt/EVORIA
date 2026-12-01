# Comparer, profiler et transmettre une mission

## Plan de revue

- Garder le dossier du modèle et la preuve d’ouverture. Ouvrir la fiche, une sélection authentique/art et des rendus de référence. Configurer l’[aperçu Blender commun](../../../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) pour l’arbre. Garder tout étalon de mesure dans la scène de revue. [Standard de production](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md) · [Calibration](../../../evoria-advanced-lighting-engineering/references/asset-calibration.md)
- Inspecter face, profil, arrière, trois quarts, dessous de couronne, collet, feuille et écorce en vue 3D. Ajouter un contrôle en Solide ou filaire. Figer unités, distance, projection, pose, exposition et gestion couleur pour les comparaisons. Pour la correction, garder A/B à scène, inventaire et éclairage comparables. Un rendu existant sans empreinte est une preuve historique attribuée à sa version documentée.
- Revoir silhouette et ramification, puis jonctions et ancrage, matériaux et feuillage, états/vent, collisions et budgets. Pour chaque anomalie garder preuve et cause présumée, puis modifier une variable à la fois. Procéder à la comparaison rapprochée et en mouvement. Examiner tous les côtés concernés. Qualifier l’effet transmis dans les ombres et LOD.
- Utiliser [Tree Laboratory](../tree-laboratory.md) si la station existe, puis une station d’essai propre à l’arbre. Vérifier lumière neutre, aube/midi, nuit et contre-jour selon disponibilité. Distinguer preuves studio Blender et Player Unity. Pour le studio blanc, garder les assets voisins en dehors du cadrage et réserver les tests en contexte aux scènes séparées.

## Performance

Étalonner le témoin HERO proche, groupe, bosquet dense et paysage. Garder même Player, build, scène, seed, API, trajectoire, profils et résolutions interne/sortie. Répéter après préchauffage au même mode d’alimentation. Utiliser Unity Profiler, GPU Profiler et Frame Debugger selon support. Noter p50/p95 CPU main, CPU render, GPU, VRAM stable et pic, mémoire de textures et buffers, draw calls, effectifs visibles, triangles/passes, coût des ombres, overdraw et stabilité des LOD. Isoler feuillage, ombres et culling sans changer de posture de caméra. Mesurer séparément la résolution dynamique ou l’upscaler et relever thermiques/configuration. Un essai caméra fixe de laboratoire couvre cette vue et les conditions du test.

Performance réduit d’abord les détails distants et zones de shadow. High qualifie le trajet courant. Ultra maximise la qualité utile à mesure égale. Cinematic autorise des options de capture compatibles. Évaluer RT dans un profil séparé avec repli raster. Les 60 i/s QHD/QHD+ (~16,7 ms par trame toutes passes comprises) sont une cible de travail sur le portable de référence. [Mesures lumière](../../../evoria-advanced-lighting-engineering/references/quality-performance.md) · [Performance des arbres](../tree-performance.md)

## Remise locale à Claude ou à une autre session

Créer un dossier de travail par asset et révision avec la fiche et le prompt, le profil, le manifeste des sources et fichiers, la sélection d’images, les décisions KEEP/ADAPT/REBUILD/MISSING/BLOCKED, les vues A/B, les résultats et le reste à faire. Pointer vers les exports et planches autorisés déjà présents. Inclure les paramètres de génération, les entrées/sorties nommées, les corrections autorisées, la baseline et comment revenir à la référence. Utiliser [HANDOFF.md](../../assets/templates/HANDOFF.md) et [handoff.json](../../assets/templates/handoff.json).

Convertir chaque retour en tâche localisée et retestable. Décrire ce qui est autorisé pour le prochain intervenant. Le responsable choisit les ressources et la portée d’un éventuel partage externe. Le workflow prépare uniquement un dossier local.
