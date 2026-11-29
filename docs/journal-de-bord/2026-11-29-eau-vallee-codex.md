# Eau de The First Valley

- Responsable · Codex
- Branche · `codex/unity-first-valley`
- État · Prêt pour validation en jeu
- Intégration · [Pull request #3](https://github.com/Flombt/EVORIA/pull/3)
- Périmètre · Bassin, ruisseau et interaction visuelle avec le joueur dans `L_FirstValley`. Réglages et outils associés sous `Assets/_Project/Environment/FirstValley`.
- Références · Compétences eau des paysages et ingénierie avancée des fluides. Jalon Fondation, HDRP 17.6.0.

## Décisions

- Conserver le lit du ruisseau en pente et le bassin en place. Les matériaux HDRP Lit reprennent l’optique de la référence Ultra, avec des normales calculées en mètres et une réfraction distincte pour chaque surface. Le contour importé sert aussi à mesurer la hauteur d’eau sous la caméra et les pieds.
- Créer des anneaux amortis lors de l’entrée et lors des déplacements dans l’eau. Le cycle météo alimente les impacts de pluie. Quand les yeux s’immergent, la caméra mélange progressivement un volume HDRP de brume et de couleur.
- Désactiver les rubans d’écume statiques dupliqués le long du courant. Le shader et les matériaux générés utilisent les ressources du projet et de Unity.

## Vérifications

Les contrôles hors moteur ont couvert la syntaxe C#, les coordonnées, la profondeur au bassin et au ruisseau, la décroissance des anneaux, les variations spatiales des normales et les métadonnées Unity. L’éditeur verrouillé était absent sur le Mac utilisé. L’apparence, la compilation Unity et les performances des Players restent à vérifier selon le [protocole de l’eau](../VALIDATION.md#eau-procédurale-et-interactive-de-the-first-valley).
