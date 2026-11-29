# Calcul GPU des champs et dépôts

Garde C# propriétaire du temps, du flux autoritaire et des décisions qui exigent déterminisme. Choisis compute si une grille locale de vent, un dépôt, des particules ou l’advection demandent un parallélisme mesurable. Un champ statique échantillonné ou une fonction analytique suffit souvent aux champs régionaux. Compare référence CPU, GPU et cas représentatif de déplacement ou streaming. [Unity 6000.6, Compute Shaders](https://docs.unity3d.com/6000.6/Documentation/Manual/class-ComputeShader.html)

Pour une grille, documente origine monde, taille de cellule, format, limites, couches, pas et durée de vie. Pour une advection, lis l’état précédent et écris le suivant dans un second buffer ou une seconde texture. Calcule les groupes de dispatch par division plafond et ajoute une borne dans le kernel. Pour transport de masse, contrôle la diffusion numérique et, si nécessaire, la conservation par flux entre cellules. Une grille près de la caméra conserve la cohérence par tuiles monde ou transfère correctement ses états.

Identifie l’ordre production–lecture avec le mécanisme de passes du projet. Libère GraphicsBuffer et RenderTextures au cycle de vie prévu et vérifie formats UAV ainsi que taille/alignement. Si le CPU a besoin d’un contrôle, limite la fréquence et traite latence et erreur d’AsyncGPUReadback. Évite une lecture bloquante par frame. [Unity, AsyncGPUReadback](https://docs.unity3d.com/6000.6/Documentation/ScriptReference/Rendering.AsyncGPUReadback.html)

Valide cellule de bord, zone sans source, dôme qui se déplace, spawn/despawn et deux caméras. Pour un stock, compare résidu et champ de contrôle CPU. Profile temps de dispatch, passages de barrières, mémoire, réallocation au streaming et coût des consommateurs sur le Player ciblé.
