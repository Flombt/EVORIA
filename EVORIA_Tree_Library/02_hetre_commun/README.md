# EVORIA — Hêtre commun | TREE_BEECH_HERO_01

**Mission 02 / 18 · Bibliothèque botanique · Blender → Unity 6 HDRP**

> Cahier des charges autonome pour Codex. Lancer cette mission avec le prompt maître. Les dimensions sont des objectifs artistiques initiaux et non des limites botaniques universelles. La production de la carte est hors périmètre. Aucun modèle n'est fourni par ce document.

## 1. Contrat de mission

Créer réellement `TREE_BEECH_HERO_01`, un arbre photoréaliste de l'espèce *Fagus sylvatica*, dont la silhouette, la structure interne, les matériaux et les détails naturalistes sont cohérents entre eux. Livrer un fichier Blender éditable, une version haute définition, un asset optimisé et un prefab Unity indépendant. Commencer par le modèle HERO uniquement ; inscrire les autres variantes au catalogue, sans les produire avant validation du premier. Ne pas modifier les modèles précédents pour leur imposer une nouvelle architecture. Le photoréalisme doit résulter du travail sur l'anatomie, la géométrie, les matériaux et l'éclairage, et non d'un filtre ou d'un décor masquant les défauts.

Charger AGENTS.md et les Skills réellement présents : advanced-tree-ecosystem-engineering, blender-pipeline, vegetation-engineering, photorealistic-assets, procedural-generation, python-automation, shaderlab-materials, hlsl-graphics, hdrp-rendering, performance-engineering, visual-quality-audit, advanced-atmosphere-weather-engineering et advanced-fluid-engineering, avec leurs préfixes EVORIA exacts. Vérifier les versions de Blender, Unity, HDRP et les outils d'exécution disponibles. Lire le registre d'assets et le rapport du dernier arbre. Réutiliser les interfaces éprouvées, sans copier une anatomie étrangère à l'espèce. Si des instructions locales divergent, résoudre la contradiction et la documenter avant une modification destructive.

## 2. Fiche botanique et intention artistique

| Champ | Valeur |
|---|---|
| Espèce | *Fagus sylvatica* |
| Nom français | Hêtre commun |
| Biome cible | Forêt tempérée humide, sols drainés et sous-bois ombragés |
| Modèle principal | `TREE_BEECH_HERO_01` |
| Dimensions de départ | 30 m de hauteur, diamètre à 1,30 m de 1,1 m, couronne 18 m; individu mature de clairière |
| Niveau visuel | Hero asset inspectable en première personne |

Constituer une planche de références authentiques : arbre entier isolé, individu en peuplement, pied et racines, écorce à différentes hauteurs, ramifications, feuilles ou aiguilles recto/verso avec échelle, organes reproducteurs, état saisonnier. Documenter la provenance, la licence et la date de consultation. Les photographies servent à la morphologie ; n'intégrer dans les textures que les ressources dont les droits le permettent. Ne pas utiliser une image générée comme seule preuve botanique. Confirmer les dimensions et caractéristiques sur des sources reconnues avant de fixer le profil de génération.

Sources de départ à consulter :
- https://forest.jrc.ec.europa.eu/en/european-atlas/atlas-download-page/
- Recherche taxonomique complémentaire : https://powo.science.kew.org/ (chercher le nom scientifique exact).
- Manuel Blender : https://docs.blender.org/manual/en/latest/ (choisir la version installée).
- Documentation Unity : https://docs.unity3d.com/ (sélectionner la version de Unity et du package HDRP installés).

Ces références constituent des points de départ pour la vérification, pas une bibliographie exhaustive de toutes les propositions artistiques.

## 3. Silhouette et architecture principale

Fût gris élancé, couronne ovoïde à large dôme irrégulier, étages de branches latérales et rameaux en éventails. Laisser quelques fenêtres dans la couronne et conserver des branches basses plus longues sur le côté ouvert.

Construire un blockout à l'échelle réelle (1 unité Unity = 1 m). Prévoir des vues orthographiques face, dos, profil et dessus, une vue à hauteur des yeux et une contre-plongée avec repère de 1,70 m. Vérifier le centre de masse apparent, les zones vides et les transitions entre grands volumes. La couronne doit être lisible sans feuillage détaillé ni textures. Modifier les courbes et proportions jusqu'à obtenir une silhouette crédible. Ne pas multiplier les petites branches avant cette validation.

Créer un graphe anatomique éditable : nœuds avec position, rayon, ordre de ramification, parent, tangente, âge apparent et poids de flexion. Échantillonner les angles et longueurs selon le profil de l'espèce et l'exposition. Définir les principaux axes, leur effilement et les inflexions. Les sections doivent être variables, les jonctions organiques et les branches ancrées au bois. Éviter les répétitions radiales artificielles et le bruit aléatoire sur chaque vertex. Prévoir des courbes guides manuellement ajustables sans écraser les corrections artistiques lors d'une régénération.

## 4. Racines, collet et ancrage au terrain

Collet évasé à plusieurs côtes, racines obliques et latérales suivant un sol peu profond; trois racines principales visibles sur la pente, ramifications plus fines replongeant dans l'humus. Faire une variante de sol profond sans racines excessivement exposées.

Construire une continuité entre tronc, collet et axes racinaires. Créer une géométrie réelle pour les racines apparentes, suffisamment irrégulière pour le gros plan ; suggérer le réseau invisible plutôt que le mailler intégralement. Utiliser des sections de racines évolutives, des bifurcations et des jonctions fusionnées par une technique contrôlée (maillage de courbes, sculpture/remesh localisé ou autre approche justifiée). Conserver une topologie exportable et des UV exploitables après les jonctions. Ne pas masquer des intersections de cylindres sous la mousse.

Préparer trois configurations de test : terrain plan, pente irrégulière et substrat particulier au biome. Tester la continuité avec le sol à chaque extrémité visible, l'absence de racines flottantes et les passages de surface à sous-sol. Le pivot reste stable. Documenter les limites d'adaptation et les ajustements manuels nécessaires. Ne pas déformer tout le tronc lors d'un placement sur pente. Prévoir des colliders simples sur les grosses racines franchissables ou bloquantes, indépendamment des radicelles.

## 5. Tronc, écorce et bois exposé

Gris argenté mat, relief discret, cicatrices elliptiques, renflements autour des insertions et stries délicates; quelques taches de lichen sans imiter les profondes crevasses du chêne. Bois clair exposé dans une ancienne blessure localisée.

Construire trois fréquences de détail : macro (profil et grosses plaques), méso (reliefs, fissures, cicatrices) et micro (fibres, pores, fines irrégularités). Les détails qui modifient la silhouette ou créent une vraie cavité doivent être géométriques au niveau proche. Les microreliefs transférables utilisent normal/height maps ou detail maps. Éviter l'aspect de plastique, les motifs de bruit homogène et les répétitions de textures. Le grain suit les axes du bois et se déforme aux jonctions, notamment au collet et aux attaches de branches. Prévoir une transition entre bois jeune, écorce mature et blessure éventuelle.

Pour une cavité, construire le volume, les lèvres et les parois internes ; ne pas plaquer une tache noire. Une fracture doit exposer un matériau ligneux cohérent, avec fibres et éclats orientés. Séparer les dommages optionnels du modèle sain lorsque cela facilite les variantes. N'ajouter les dégâts, les écoulements et les organismes que lorsqu'ils sont plausibles sur l'individu retenu.

## 6. Feuillage, aiguilles et canopée

Feuilles simples alternes ovales, marge légèrement ondulée, nervures latérales bien lisibles, bord cilié des jeunes feuilles; construire 5 silhouettes, pétioles courts, faces supérieures satinées et inférieures plus douces. Rameaux fins en éventails, bourgeons fuselés pointus.

Constituer au moins trois à cinq variantes morphologiques réutilisables de feuilles, pousses ou unités de feuillage, adaptées à l'espèce. Travailler le contour et la courbure réels, la structure d'attache, les différences recto/verso et les variations d'épaisseur. Pour une feuille composée, respecter la géométrie et le nombre de folioles observé ; pour un conifère, respecter la disposition des aiguilles ou écailles. Ne pas substituer une texture verte générique à ces structures.

Créer des rameaux et groupes de feuillage éditables avec Geometry Nodes ou instances Blender. Les feuilles doivent être attachées à des pousses réelles. Distribuer les groupes selon la hiérarchie des branches et la silhouette cible : densité variable, zones dégagées, variations d'orientation et de taille. Utiliser la géométrie individuelle pour les éléments accessibles et des groupes optimisés à distance. Les cartes alpha doivent épouser les silhouettes pour réduire les pixels transparents. Inspecter le dessous et les angles obliques, sans amas sphériques ou croix de plans manifestes.

## 7. Organes reproducteurs et accessoires botaniques

Faînes triangulaires dans cupules hérissées, bourgeons allongés, fleurs discrètes à saison correcte; cupule ouverte et fermée, faînes au sol en modules séparés.

Modéliser les éléments les plus caractéristiques à leur vraie échelle. Créer des modules attachables avec points d'origine explicites et références à leur saison. Prévoir quelques variantes propres (immature/mature, ouvert/fermé ou intact/tombé selon le cas). Ne pas afficher simultanément des états biologiquement incompatibles. Les petits éléments proches peuvent utiliser une géométrie détaillée ; les versions éloignées peuvent être regroupées, simplifiées ou désactivées. Les accessoires tombés au sol sont des assets indépendants réutilisables dans d'autres scènes.

## 8. Microécosystème et interfaces de faune

Mousse au collet humide, lichen crustacé gris et verdâtre, cavité optionnelle, champignon en console sur bois dégradé, litière de feuilles cuivrées; aucun accessoire obligatoire sur tous les individus.

Préparer des points d'attache facultatifs identifiés : cavité, fourche, perchoir, zone humide, zone de débris ou surface colonisable. Les nids, toiles, ruches naturelles, insectes, champignons et végétaux associés ne sont pas obligatoires sur chaque arbre. Évaluer leur présence avec le profil écologique de l'espèce, son âge et son biome. Les gros accessoires doivent posséder un volume réel ; les très fins détails utilisent les techniques adaptées à leur taille à l'écran. Prévoir masques de mousse et lichen suivant cavité, humidité et exposition, sans règle universelle du côté nord. La mousse proche utilise une géométrie de petites touffes ou un relief convaincant, et un matériau simplifié au loin. Les organismes mobiles restent sous la responsabilité du système de faune.

## 9. Saisons, météo et fluides

Printemps vert tendre, été feuillage dense, automne cuivre et brun, hiver branches nues avec possibilité de marcescence localisée sur jeunes individus; neige sur branches horizontales, pluie assombrissant l'écorce lisse.

Ne pas dupliquer le moteur météorologique. Consommer ses paramètres (vent global/local, humidité, température, précipitations et saison) par les interfaces existantes. Prévoir un état de référence, un état humide et un état de stress ou saisonnier pertinent ; n'implémenter neige ou gel que comme compatibilité documentée si cela ne correspond pas au biome. Les masques de neige privilégient les surfaces de dépôt plausibles et les zones abritées restent distinctes. Les transitions d'humidité doivent être progressives. Les gouttelettes, résines, exsudats et ruissellements utilisent le Skill des fluides ; aucun solver indépendant par arbre.

Préparer les profils saisonniers en séparant états de matériau et changements structurels. La perte de feuilles ou d'aiguilles doit permettre de révéler de véritables branches. Les arbres persistants ne doivent pas être défoliés systématiquement en hiver. Si le système de saisons n'est pas encore implémenté, fournir des configurations de test manuelles clairement identifiées comme telles.

## 10. Pipeline Blender : production éditable

Créer les collections SOURCE_GUIDES, HIGH_POLY, GAME_LOD, FOLIAGE_MODULES, ROOT_MODULES, ACCESSORIES, COLLISION, EXPORT et REVIEW, ou adopter la convention existante. Conserver les courbes, Geometry Nodes et profils paramétriques en source. Isoler les objets de baking et les configurations de rendu. La scène de travail ne doit pas exporter les caméras, lumières ni objets de référence.

Utiliser bpy pour les tâches répétitives et Geometry Nodes pour les distributions. Établir un fichier de paramètres par espèce ; seed stable, version du générateur, unités, paramètres de morphologie et chemins relatifs. Les scripts doivent être relançables, produire des logs, vérifier les entrées et écrire uniquement dans leurs dossiers de sortie. Protéger les assets approuvés et les corrections manuelles. Exporter une copie évaluée des modifiers/instances quand le format l'exige, sans détruire la source. Vérifier géométrie dégénérée, faces inversées, doublons, normales, tangentes, jonctions et transformations. Éviter les remesh globaux coûteux s'ils détruisent le détail ou les données d'animation.

### Boucle de production obligatoire

1. Références, dimensions et profil botanique vérifiés.
2. Blockout et silhouette sans matériaux ; corriger avant d'aller plus loin.
3. Tronc, racines, branches et géométrie haute définition.
4. Feuillage, organes reproducteurs et accessoires indépendants.
5. Retopologie, UV, baking, textures PBR et matériaux.
6. Rendus Blender neutres et naturels ; inspection réelle et corrections.
7. LOD, colliders, attributs de vent et exports.
8. Import Unity, reconstruction HDRP, prefab autonome et test en scène propre.
9. Audit artistique, mesure des performances et rapport ; retour aux étapes précédentes si nécessaire.

## 11. Textures et baking PBR

Créer des UV cohérents, orientés selon les structures biologiques. Mesurer la densité de texels sur tronc, racines, feuilles et accessoires ; éviter les étirements aux jonctions. Combiner tuilage orienté et masques uniques lorsque pertinent. Réserver les textures de haute résolution aux zones qui en bénéficient. Commencer par 2K/4K selon usage, et justifier toute texture 8K par une comparaison réelle et son coût VRAM. Prévoir padding des îlots et tests de mipmaps.

Baker les normal maps tangent-space depuis la géométrie haute définition lorsque nécessaire, AO sans intégrer une lumière directionnelle, curvature pour les masques et height si le matériau en tire parti. Vérifier cage, projection, raccords UV, compression et orientation du canal vert suivant le pipeline. Enregistrer les réglages et le modèle source du bake.

Créer Base Color (sRGB), Normal, Smoothness/Roughness, AO, Height selon besoin, Thickness/Transmission pour le feuillage, alpha pour les découpes, masques de mousse, humidité, neige et blessures selon pertinence. Les textures de données sont importées en linéaire selon leur fonction. Pour HDRP, vérifier le conditionnement de Mask Map dans la version installée (convention Lit généralement R metallic, G AO, B detail mask, A smoothness). Ne pas confondre roughness et smoothness. Le bois, les feuilles et les organismes sont majoritairement diélectriques. Ne pas utiliser une valeur métallique pour produire de simples reflets argentés. Aucun éclairage, ombre dure ou reflet photographique ne doit être peint définitivement dans le Base Color.

## 12. Matériaux HDRP, éclairage et ombres

Reconstruire les matériaux Unity à partir des textures et des données exportées ; les nodes complexes Blender ne se transfèrent pas automatiquement. Utiliser HDRP Lit, Shader Graph ou un shader ciblé lorsque nécessaire. Pour le feuillage, tester matériau double face, orientation des normales, alpha clipping, transmission et diffusion profile selon capacités réelles de la version. Éviter l'émission artificielle verte et l'usage de transparence alpha blend non nécessaire. Contrôler les silhouettes des feuilles à différents mip levels et contre-jours.

Tester sous ciel neutre, lumière rasante, midi, temps couvert, coucher de soleil, clair de lune et pluie simulée si disponible. Les matériaux doivent conserver leur identité sans retouche spécifique à un seul éclairage. Les ombres doivent être cohérentes avec la géométrie déformée par le vent ; inspecter les passes de profondeur, d'ombre et motion vectors si shaders personnalisés. Ne pas prétendre que des réflexions, une GI dynamique ou un effet non disponible fonctionnent : documenter les limites HDRP locales.

## 13. Vent et interaction à la première personne

Préparer les attributs ou pivots hiérarchiques du vent : flexion de l'axe, grosses branches, branches fines, rameaux et feuillage. Réutiliser la convention existante des vertex colors, UV auxiliaires ou buffers ; documenter les canaux et vérifier leur conservation après FBX. Les structures rigides restent ancrées ; la flexion doit augmenter selon rigidité et exposition, non par simple translation uniforme. Les enfants héritent du mouvement des parents. Prévoir des phases différentes par instance, un retour au repos stable et une réponse aux rafales. Tester le vent faible et fort avec une caméra fixe et en mouvement. Si aucun shader de vent opérationnel n'existe, livrer les données et le statut non validé, sans fabriquer une animation fictive.

Utiliser des colliders simples composés pour le tronc et les grosses racines ; branches basses seulement lorsque nécessaires. Les feuilles n'ont pas de colliders individuels. Pour la végétation flexible, exposer des points d'interaction locaux au système de caméra/joueur sans l'implémenter intégralement. Vérifier que les déplacements ne traversent pas les structures solides et que la caméra ne coupe pas de manière gênante les surfaces principales.

## 14. LOD, budgets et rendu de masse

Créer au moins LOD0 à LOD2 pour le HERO ; LOD3 et impostor si les tests justifient leur coût de production. LOD0 garde les grosses racines, cavités, branches et feuilles de proximité. LOD1 réduit les petits détails sans modifier la silhouette. LOD2 regroupe le feuillage et simplifie branches/reliefs ; les détails optionnels ont leur propre activation. Si un impostor est réalisé, vérifier plusieurs angles, lumière et ombres. Utiliser des seuils basés sur la taille projetée à l'écran, pas uniquement une distance fixe. Vérifier les transitions, le culling, les bounds tenant compte du vent et les éventuels cross-fades.

Mesurer les triangles, vertices, matériaux, draw calls, SetPass, overdraw, coûts d'ombres, mémoire des textures et meshes, CPU/GPU et VRAM. Ne pas imposer un budget unique à toutes les espèces. À titre d'essai, construire trois niveaux de complexité du feuillage et comparer la qualité à coût égal. Tester 1, 10, 50, 100 instances, puis une densité représentative du biome quand cela est pertinent ; pour les arbres monumentaux, préférer des densités géométriquement plausibles. Comparer à une scène de base sans arbres. Mesurer dans un build si possible, à résolution QHD/QHD+ constante, paramètres et matériel notés. La RTX 5070 Ti 12 Go, le Core Ultra 7 255HX et 32 Go de RAM constituent la référence proposée, à vérifier ; 60 FPS est une cible globale, pas un résultat promis. Reporter les temps médians et percentiles (par exemple P95), pas uniquement le meilleur FPS. Conserver une marge pour le reste du monde.

## 15. Export, prefab et intégration au catalogue

Exporter FBX par LOD ou selon convention existante, avec les axes, l'échelle et les noms vérifiés par un cube étalon de 1 m. Conserver le fichier .blend éditable hors Assets pour éviter des imports involontaires. Vérifier les UV, normals/tangents, poids et attributs de vent après import. Créer un prefab autonome `TREE_BEECH_HERO_01` : root stable au sol, enfants géométrie/LOD, colliders, paramètres environnementaux et attaches optionnelles. Les matériaux communs doivent rester partagés. Ne pas créer un matériau par arbre sans nécessité. Tester le glisser-déposer dans une scène Unity neuve sans dépendance au laboratoire. Ne pas modifier le terrain de la carte principale.

Inscrire le modèle et les futures variantes au registre central. Conserver miniature, identifiant stable, taxon, biome, taille, diamètre, rayon de couronne, emprise racinaire, conditions de placement, seed, source .blend, FBX, prefab, listes de textures et licences, LOD et statistiques, statut et lien du rapport. Mettre à jour le catalogue existant, pas de registre concurrent. Respecter les GUID/.meta, Git LFS selon budget et licences, et exclure Library, Temp, logs générés et caches. Ne rien pousser à distance sans autorisation et ne rien acheter.

## 16. Variantes proposées après validation

HERO mature ouvert; FOREST élancé avec couronne haute; YOUNG à écorce fine; ANCIENT à cavité; DEAD à branches réduites.

Utiliser les identifiants `TREE_BEECH_<VARIANTE>_01`. Les états saisonniers qui n'exigent pas un nouveau mesh peuvent être des profils et non des modèles complets. Les individus distincts doivent avoir des différences de morphologie : nombre d'axes, emplacement des grosses branches, hauteur de couronne, collet, réseau racinaire et densité. Une échelle ou une couleur différente ne suffit pas. Documenter les dépendances partagées et conserver les références stables. Ne pas générer les variantes avant l'approbation du HERO.

## 17. Validation botanique et visuelle spécifique

Silhouette sans matériau distincte du chêne; gros plan écorce sans relief de chêne; feuille ovale non lobée; contre-jour avec nervures; test du vent sous la couronne dense.

Prendre des captures du modèle entier, du collet, de l'écorce, des branches, du feuillage recto/verso et des structures reproductrices. Réaliser des plans à 20 cm, 50 cm, 2 m, 10 m, 30 m et à une distance représentative de l'arbre entier. Pour les arbres de grande taille, adapter la distance d'ensemble à la hauteur. Ces distances servent à inspecter la qualité, pas à définir mécaniquement les LOD. Faire une inspection neutre puis naturelle, en Blender et Unity. Comparer à des références authentiques et au chêne de référence sans imposer sa forme à cette espèce. Corriger la cause racine des défauts, puis refaire les captures.

### Grille d'acceptation

| Contrôle | Attendu | Preuve à fournir |
|---|---|---|
| Botanique | Espèce identifiable par silhouette et structures caractéristiques | Références et vues sans matériaux |
| Racines | Jonctions organiques, contacts terrain plausibles | Gros plans et essais sur pente |
| Matériaux | Pas de tiling évident ni d'artefacts majeurs | Rendus neutres et rasants |
| Feuillage | Attaches visibles, contours et transmission plausibles | Macro, contre-jour et vue de dessous |
| Vent | Mouvement stable et hiérarchique, sans détachement | Capture vidéo ou test décrit |
| LOD | Silhouette conservée, transitions acceptables | Captures par niveau et parcours |
| Prefab | Placement autonome et colliders fonctionnels | Test en scène neuve |
| Performance | Budgets mesurés et compromis justifiés | Profiler et configuration |
| Licences | Origine et droits documentés | Manifest des ressources |

L'asset ne peut être déclaré Approved que si les vérifications indispensables ont été réalisées et que les défauts bloquants sont corrigés. Si Unity ou Blender est inaccessible, utiliser le statut Blocked ou Pending Visual Review selon le cas. Un script écrit, un fichier exporté ou un rendu Blender seul ne prouvent pas la qualité du prefab dans Unity.

## 18. Livrables, nomenclature et rapport final

Respecter l'arborescence existante ; à défaut utiliser :

```text
ArtSource/Trees/hetre_commun/TREE_BEECH_HERO_01.blend
ArtSource/Textures/Trees/hetre_commun/
Tools/Blender/Trees/
Assets/Evoria/Environment/Trees/hetre_commun/Models/
Assets/Evoria/Environment/Trees/hetre_commun/Materials/
Assets/Evoria/Environment/Trees/hetre_commun/Textures/
Assets/Evoria/Environment/Trees/hetre_commun/Prefabs/
Docs/Art/Trees/hetre_commun/
Docs/Validation/Trees/hetre_commun/
```

Livrer le modèle .blend, sa géométrie de travail haute définition, les meshes runtime avec LOD, les textures et bakes, la documentation des shaders/attributs, les colliders, l'export, le prefab, la fiche botanique, les miniatures et les captures, les scripts utiles et le registre actualisé. Pour les assets partagés, référencer leur emplacement réel plutôt que recopier les fichiers. Utiliser le contrôle de version pour l'historique, sans empiler FINAL_V2, FINAL_FINAL et dossiers de sauvegarde redondants.

Le rapport doit indiquer : versions utilisées, opérations réellement exécutées, fichiers effectivement créés, références et licences, paramètres de génération, métriques par LOD, résultats de tests, comparaison avant/après, défauts encore visibles et limites matérielles ou logicielles. Distinguer « implémenté », « testé », « prévu », « bloqué ». Identifier les prochaines corrections concrètes ; ne pas promettre un photoréalisme jamais observé.

## 19. Ordre d'exécution immédiat

Commencer par l'analyse des Skills, du catalogue et de l'environnement. Réaliser la fiche de *Fagus sylvatica*, puis le blockout, la géométrie, les matériaux, les détails, les rendus et la validation. Enchaîner les tâches réalisables et corriger les défauts constatés. Présenter le modèle `TREE_BEECH_HERO_01` et son rapport avant de commencer une autre espèce. La réussite est un arbre original, botaniquement reconnaissable, détaillé au sol comme en panorama et directement réutilisable dans EVORIA, pas un simple exercice procédural.
