# Checklist de production d’EVORIA

EVORIA est un jeu solo en vue subjective, centré sur l’exploration contemplative puis la restauration d’écosystèmes. La première étape jouable est *The First Valley*, une vallée tempérée avec un parcours d’environ deux à quatre minutes. Les plateformes cibles sont Windows et macOS. [Vision du projet](PROJECT_FOUNDATION.md) · [Feuille de route](ROADMAP.md)

**État relevé le 29 novembre 2026.** Cochez une tâche quand le résultat indiqué est vérifié. Les preuves de test vont dans le [rapport de validation](VALIDATION.md) et les décisions ou blocages dans le journal de bord.

## Travaux déjà publiés sur GitHub

| Travail | État au 29 novembre 2026 | Suite |
| --- | --- | --- |
| Fondation Unity et scène technique | Intégrées à main. Build et contrôles de la scène technique vérifiés sur Windows 11. | Refaire les vérifications sur macOS Apple Silicon avec Metal. [Rapport de validation](VALIDATION.md) |
| Journal de bord et consignes de coordination | En pull request | Revoir les consignes avec l’équipe et les rapprocher de celles en place sur main. [PR #1](https://github.com/Flombt/EVORIA/pull/1) |
| Bibliothèque naturelle | En pull request. Les FBX ont été vérifiés dans Blender. | Vérifier le lot dans Unity avant de s’en servir pour assembler la vallée. [PR #2](https://github.com/Flombt/EVORIA/pull/2) |
| Ciel HDRI et générateur de scène | En pull request, basée sur la branche des assets naturels. | Après la bibliothèque, générer et vérifier L_FirstValley dans Unity. [PR #3](https://github.com/Flombt/EVORIA/pull/3) |
| Pack de 96 sons | En pull request avec la notice de licence d’origine. | Intégrer le pack et choisir les sons utiles à la vallée. [PR #4](https://github.com/Flombt/EVORIA/pull/4) |
| 35 idées de contenu | En pull request | Choisir les idées à produire pour chaque jalon. Le premier lot proposé couvre la cascade, sa berge et le sentier. [PR #5](https://github.com/Flombt/EVORIA/pull/5) |

## v0.0.1 — Fondation et coordination

- [x] Initialiser le projet Unity 6 avec HDRP, Input System et les versions verrouillées dans Git.
- [x] Créer la scène technique L_PrototypeValley avec caméra à hauteur d’yeux, sol, rampe, obstacles et limites.
- [x] Mettre en place le déplacement, le regard souris, les collisions et la libération du curseur.
- [x] Vérifier l’import propre, la compilation et les tests EditMode et PlayMode sur Windows 11.
- [x] Construire et lancer le Player de la Fondation sous Windows x64 en DirectX 12.
- [ ] Ouvrir un clone propre avec Git LFS dans Unity 6000.6.2f1 sur macOS Apple Silicon, puis compiler et ouvrir la scène technique.
- [ ] Générer un Player macOS et vérifier le rendu Metal, le curseur, la marche et les collisions.
- [ ] Vérifier les contrôles sur clavier QWERTY physique et comparer les réglages souris entre Windows et macOS.
- [ ] Intégrer les consignes du journal, puis inscrire le responsable, la branche et les chemins touchés pour chaque chantier actif.

## v0.1 — Construire The First Valley

### Assemblage et parcours

- [ ] Revoir les 24 modèles naturels, le FBX assemblé, les textures et les sons originaux de la bibliothèque dans Unity.
- [ ] Réintégrer le ciel HDRI et créer L_FirstValley avec le menu **EVORIA → First Valley → Create or open HDRP scene**.
- [ ] Vérifier à l’ouverture les références des modèles, matériaux HDRP, textures, volumes et clips audio.
- [ ] Valider le relief d’environ 256 × 256 m, le point de départ et la lisibilité à hauteur d’yeux.
- [ ] Tracer la boucle clairière–sous-bois–ruisseau–bassin–prairie–belvédère. Mesurer le temps de parcours.
- [ ] Vérifier les pentes, les passages étroits et les limites naturelles. Rejouer la boucle sans sortir de la carte ni tomber sous le terrain.
- [ ] Choisir le matériau de sol et les groupes d’assets qui pourront être retouchés sans modifier la scène de la Fondation.

### Cascade, berge et premier lot visuel

- [ ] Composer le sentier d’approche, le passage entre les rochers et la révélation de la cascade.
- [ ] Positionner la chute, le ruisseau et le bassin au bon niveau et aligner les berges au raccord.
- [ ] Créer la surface de référence de l’eau avec courant, remous, écume et ondulations selon les zones.
- [ ] Régler la brume légère au pied de la cascade et contrôler la visibilité du sentier.
- [ ] Préparer des matériaux cohérents pour la terre, la mousse, les galets secs et mouillés et la roche.
- [ ] Implanter arbres, arbustes, joncs et plantes proches du chemin par zone humide, ombragée ou ouverte.
- [ ] Calibrer le ciel HDRI, le soleil, les ombres et l’exposition sur trois vues reproductibles.
- [ ] Préparer les vues de rive, de lisière et de panorama, puis vérifier les contacts, reflets et silhouettes pendant la marche.
- [ ] Comparer les solutions d’eau et de réflexion sur Windows et Mac. Conserver une option jouable pour chaque plateforme.

**Jalon atteint** quand le parcours est praticable du début à la fin et que les trois vues de référence ont été contrôlées dans un Player.

## v0.2 — Donner vie à la vallée

- [ ] Intégrer le pack audio en Git LFS avec sa notice, puis enregistrer la provenance de chaque ressource utilisée.
- [ ] Associer les sons de pas aux surfaces du parcours, notamment herbe, gravier, bois et boue.
- [ ] Placer et équilibrer les ambiances de vent, de ruisseau, de chute d’eau et d’oiseaux.
- [ ] Régler l’approche de la cascade pour que l’eau soit audible avant d’être visible, puis tester la transition avec le sous-bois.
- [ ] Ajouter une première espèce animée. Le martin-pêcheur perché, en plongée puis en vol est la proposition de départ.
- [ ] Tester les déclenchements de l’animation, l’orientation, les contacts et la visibilité de l’animal sur le parcours.
- [ ] Donner un mouvement léger au feuillage, aux herbes et aux joncs, puis tester les transitions de détail pendant la marche.
- [ ] Choisir quelques effets proches et visibles, comme les gouttes, feuilles emportées, insectes ou pollen.
- [ ] Écrire le récit du lieu à partir de traces, d’une borne de crue ou de piquets de mesure, puis placer ces indices aux bons moments du parcours.
- [ ] Décider quelles variantes d’ambiance ou de faune seront développées après la première démo. [Réserve d’idées](https://github.com/Flombt/EVORIA/pull/5)

**Jalon atteint** quand une espèce est observable et que les changements de son et de mouvement sont perceptibles sur le trajet.

## v0.3 — Préparer une démo jouable

- [ ] Ajouter un démarrage, une pause, une reprise et une sortie propres pour la démo.
- [ ] Exposer les réglages utiles au test, comme la sensibilité souris, le volume, l’affichage et la qualité graphique.
- [ ] Vérifier les changements de fenêtre, de résolution et de périphérique d’entrée sur les deux systèmes.
- [ ] Calibrer les distances de détail de la végétation et des ombres, les textures, la brume, l’eau et les reflets.
- [ ] Mesurer les temps CPU et GPU, la mémoire et les images par seconde sur un parcours identique dans les deux Players.
- [ ] Régler les profils High et Ultra selon ces mesures et documenter le matériel, l’API, la résolution, le profil et le build.
- [ ] Vérifier la stabilité en mouvement, notamment les silhouettes de feuillage, la transition de détail et les reflets à la berge.
- [ ] Tester l’expérience sur des postes propres. Vérifier les fichiers LFS, les dépendances, les erreurs de shader et les références manquantes.
- [ ] Faire essayer la démo à des personnes qui découvrent le jeu. Noter les difficultés de parcours, de confort et de compréhension.
- [ ] Produire les builds Windows et macOS, trois captures originales et une courte procédure de lancement.
- [ ] Décider si un mode photo ou une seconde ambiance de lumière font partie de cette démo.

**Jalon atteint** quand les builds sont reproductibles, que les parcours sont testés sur les deux plateformes et que les problèmes restants sont consignés.

## v0.4+ — Prototyper la restauration

- [ ] Choisir une action écologique à tester, par exemple rouvrir un bras du ruisseau ou restaurer une berge.
- [ ] Définir la boucle d’exploration, d’observation, d’intervention et de retour sur le lieu.
- [ ] Construire une scène d’essai avec un état initial, une action et un changement visible dans le paysage.
- [ ] Faire comprendre l’action au joueur par les éléments du lieu et les retours visuels ou sonores.
- [ ] Préparer les étapes de réponse du milieu, comme l’eau qui rejoint une dépression, la végétation qui revient ou la faune qui se rapproche.
- [ ] Prévoir un moyen de réinitialiser le test et comparer les états avant et après depuis un même point.
- [ ] Faire tester l’action, vérifier ce que le joueur comprend et qualifier le coût technique sur Mac et PC.
- [ ] Décider quelles règles, interactions et formes de progression méritent d’entrer dans le jeu complet.

**Jalon atteint** quand une interaction écologique complète est jouable et que ses conséquences sont lisibles sur place.

## v1.0 — Produire le jeu complet et préparer sa sortie

### Contenu et systèmes

- [ ] Valider le périmètre final, les zones, la durée visée et le nombre d’actions de restauration à produire.
- [ ] Écrire le fil narratif, les points d’intérêt et la manière dont le paysage guide le joueur.
- [ ] Définir les conditions d’ouverture des zones et la progression à partir du prototype validé.
- [ ] Concevoir la sauvegarde et la reprise, puis vérifier la persistance de l’état des zones restaurées.
- [ ] Produire les environnements, ressources, animations de faune, ambiances et interactions retenus pour chaque zone.
- [ ] Intégrer les zones une à une et contrôler leur lisibilité, leur accessibilité et leur coût en jeu.
- [ ] Définir les réglages de confort et d’accessibilité, la prise en charge des entrées et les langues de lancement.
- [ ] Tester le parcours complet, de la première ouverture à la fin du jeu, avec les sauvegardes et les réglages de joueur.

### Qualité, distribution et suivi

- [ ] Fixer les configurations minimales et recommandées à partir de mesures sur Windows et macOS.
- [ ] Stabiliser les builds, corriger les blocages et tenir une liste des défauts connus par plateforme.
- [ ] Vérifier les droits des ressources, les crédits, les licences et la disponibilité du nom de publication.
- [ ] Choisir le canal de distribution et vérifier ses exigences de packaging, de signature et de publication.
- [ ] Préparer les captures, la bande-annonce et la description du jeu à partir d’un build représentatif.
- [ ] Tester l’installation, la mise à jour, la désinstallation et la conservation des sauvegardes.
- [ ] Préparer les versions de publication, les notes de version et la procédure de retour à un build stable si nécessaire.
- [ ] Mettre en place un canal de retour et préparer le suivi des correctifs après la sortie.

## Répartition à convenir entre les contributeurs

| Chantier | Périmètre à annoncer avant les changements |
| --- | --- |
| Graphisme et environnement | Relief, modèles, matériaux, végétation, eau, lumière et effets. Indiquer les dossiers d’assets concernés. |
| Parcours et scénario | Cheminement, points d’intérêt, indices dans le décor et événements de découverte. Indiquer les scènes ou documents concernés. |
| Son | Clips, mixage, surfaces de pas, ambiances et sources 3D. Indiquer les assets et scènes touchés. |
| Gameplay et intégration Unity | Contrôles, interactions, sauvegarde, réglages et assemblage des scènes. Indiquer scripts, prefabs et fichiers de réglages concernés. |
| Tests et builds | Reproduction sur PC et Mac, collecte de preuves, mesures de performance et préparation des builds. |

Quand plusieurs chantiers touchent une même scène Unity, annoncer qui se charge de l’assemblage et quelles modifications seront regroupées. Consigner le résultat et les points à revoir dans le [journal de bord](https://github.com/Flombt/EVORIA/pull/1).

La [direction artistique](ART_DIRECTION.md), le [pipeline graphique](GRAPHICS_PIPELINE.md), le [guide de démarrage Unity](SETUP.md) et le [registre des assets](ASSET_REGISTER.md) détaillent les références de travail.
