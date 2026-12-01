# Animation dans Blender et préparation de la source

## Organisation du fichier

Réserver des collections au fluide, aux solides nécessaires, aux courbes/ports, aux effets et aux domaines de simulation. Utiliser unités métriques, repère de module et pivot contractuel. Placer les réglages réellement modifiables sur un objet racine, un groupe Geometry Nodes ou les propriétés de scène. Pour une surface de chenal, échantillonner une coupe métrique le long de la courbe. Conserver l’abscisse curviligne en mètres, la position transversale, l’orientation et une phase de référence. Documents et coordonnées de validation se lisent dans la source.

Régler la **vue 3D** d’ouverture pour voir le module en orbite sans passer par une caméra. La timeline présente une plage lisible, des marqueurs d’amorçage, d’impact ou de régime si utiles, et une cadence consignée. Garder la vitesse physique et les horloges environnementales distinctes. Les FPS choisis suivent le besoin de lecture. La résolution d’image et les sorties médias ne font pas partie du livrable.

## Choisir une animation

| Cas | Représentation de travail |
| --- | --- |
| Source, film et chenal | Surface le long du lit, déformation et vitesse liée à la section, traceurs et contacts. Géométrie locale pour un film ou un filet. |
| Plan d’eau | Ondes de surface et déplacements selon profondeur, vent ou impact. Un bassin au repos peut ne déplacer que ses rides locales. |
| Chute cohérente | Lame épaissie dont profil, bords et pied varient. Paramétrage avec (Q), gravité, conditions initiales et trajet. |
| Chute avec fragmentation, impacts ou topologie variable | Domaines de liquide locaux et couplés au profil d’approche et de réception. Comparer les maillages évalués à plusieurs temps. Les particules secondaires et les volumes restent distincts du liquide principal. |
| État ou interface | Animer le paramètre et sa conséquence sur un hôte simple. Par exemple niveau, mouillage, optique, flexion ou ancrage. Exposer les bornes et le temps de changement. |

Une boucle est optionnelle pour un régime stable. Vérifier phase, positions et vitesses au retour à la première image. Une chute transitoire, une crue ou une renverse garde son évolution et ses événements. Pour un phénomène lent, permettre de naviguer vers des instants repères ou de transformer explicitement l’échelle de temps du scénario. Conserver un segment local observable en secondes physiques. L’observation se fait aussi à point de vue fixe.

## Caches, dépendances et coût

Sélectionner un domaine et une résolution utiles aux observables. Enregistrer dimensions, voxel, méthode, pas adaptatif ou sous-pas, domaine de collisions, sources, pertes et plage stabilisée. En Mantaflow, utiliser le cache qui permet de reproduire la lecture. Le mode Modular sépare la donnée de base du mesh et des particules. Documenter les phases indispensables à la lecture. Les zones Simulation des Geometry Nodes peuvent demander une lecture séquentielle ou leur propre bake. Vérifier le comportement réel d’un graphe et de son cache dans la version utilisée. [Blender 5.2 et cache](../sources.md#blender)

Le `.blend` est le fichier maître. Incorporer les références et données indispensables lorsque Blender sait les incorporer. Pour les données précalculées qui restent externes, mettre la dépendance sous `//cache/` ou un chemin relatif dans le dossier déplaçable. Garder le cache requis de chaque état livré, la plage et le lien depuis les propriétés de la source. Une simulation qui semble se lire grâce à un ancien cache absolu nécessite un essai à partir d’une copie déplacée. Pour un graphe recalculable, consigner le point de départ de lecture et les paramètres.

Pour un champ vectoriel, indiquer unités, base, échantillonnage, sens, intervalle et convention d’encodage si une texture auxiliaire est utilisée. À la jonction, contrôler avance temporelle commune et continuité de la déformation. Le contrôle final examine la continuité avec et sans détails de matériau. [Standard V2](../production/physics-first.md) · [Validation dans la vue 3D](../validation/viewport.md) · [Préparation d’une future intégration](../unity/delivery.md)
