# Standard de production des assets naturels

Ce standard fixe les modes, les livrables et les vérifications de production des assets 3D d’EVORIA. Les [compétences](../SKILLS_INDEX.md) portent la méthode propre à chaque famille.

## Model First

Appliquer le [standard de performance visuelle](PERFORMANCE_STANDARD.md) dès la conception, à chaque hausse de charge significative et à la revue du modèle ou de l’assemblage. Choisir les méthodes ciblées avec le [Skill de performance visuelle](../../.agents/skills/evoria-advanced-visual-performance-engineering/SKILL.md).

**`MODEL_ONLY` par défaut.** Une demande ordinaire de création vise la phase 1. Une demande d’amélioration vise la phase 2 sur la source existante. Le livrable par asset est un `.blend` éditable, cadré et immédiatement observable dans Blender. Pour un lot, réutiliser l’organisation existante et livrer la source demandée de chaque référence.

**`FULL_PIPELINE` sur demande explicite.** Exécuter uniquement les étapes demandées et leurs dépendances techniques nécessaires. Une demande d’export, de prefab, de benchmark, de rendu externe ou de documentation fixe le périmètre de ce livrable. Les missions de programmation, de météo, de rendu global, d’outillage et de génération procédurale produisent les fichiers et vérifications nécessaires à l’opération demandée.

| Phase | Travail |
|---|---|
| 1 · Création Blender | Construire la géométrie, les proportions, les organes et les détails. Régler la matière, la physique et les animations utiles, puis vérifier la source dans Blender. |
| 2 · Amélioration artistique | Réutiliser les composants de qualité, comparer avec les références et corriger le modèle existant au cadrage approprié. |
| 3 · Intégration Unity | Exporter, importer, convertir les matériaux et préparer les shaders HDRP, colliders, LOD et prefabs requis. |
| 4 · Validation en environnement | Vérifier les interactions, le placement, la génération procédurale, le coût et le comportement de la scène ou du Player dans le périmètre demandé. |

### Source Blender

- Conserver maillages, modificateurs, Geometry Nodes, réglages, rig et animations éditables. Incorporer les textures et ressources utilisables par Blender. N’ajouter que les dépendances indispensables qui ne peuvent être incorporées, comme certains caches physiques. Utiliser des chemins relatifs `//`.
- Inscrire les métadonnées utiles dans les propriétés personnalisées ou un bloc Texte. Indiquer dimensions en mètres, pivot et orientation, emprise et points d’attache, paramètres physiques et unités, contraintes de placement et variantes autorisées. Pour l’eau, préciser ports hydrologiques, sens et cotes d’écoulement et raccords. Pour les arbres et la flore, préciser implantation, racines, station écologique et paramètres d’animation pertinents.
- Ouvrir la fiche et le prompt de la référence, puis les modèles, photos authentiques, concepts générés et sources de l’EVORIA Reference Factory utiles au sujet. Réutiliser leurs chemins et identifiants. Privilégier les composants éprouvés et corriger ce qui affecte la vraisemblance du modèle.
- Enregistrer la source finale et ses seules dépendances indispensables dans la [bibliothèque centrale](#bibliothèque-centrale-des-modèles-3d). Garder les scripts génériques, matériaux partagés, archives et références dans leurs bibliothèques respectives.
- Les rendus PNG/JPEG, vidéos, miniatures, planches, rapports, fichiers HANDOFF, JSON de décision ou de validation, manifestes redondants, copies de références ou de scripts, dossiers de preuves ou de baseline et catalogues individuels sont des livrables explicites. Produire un FBX, OBJ, glTF ou Alembic lorsque l’export est demandé. Les prefabs, scènes de test et benchmarks relèvent des étapes Unity explicitement demandées. Préserver les productions et preuves historiques.

### Bibliothèque centrale des modèles 3D

La destination permanente de tout modèle Blender terminé est `ASSETS_3D_READY/<CATEGORY>/`, relative à la racine du dépôt EVORIA actif. Résoudre le chemin depuis ce dépôt, indépendamment du disque et du répertoire courant. Appliquer cette convention aux commandes, aux Skills nouveaux ou repris et aux nouvelles entrées du [registre des assets](../ASSET_REGISTER.md).

- Utiliser `Trees`, `Plants`, `Grass`, `Water`, `Rocks`, `Ground`, `Fungi`, `Moss_Lichen`, `Deadwood` ou `Natural_Details` selon l’usage principal. `Wildlife` et `Structures` accueillent la faune et les constructions quand une source terminée le justifie.
- Placer le `.blend` autonome directement dans la catégorie sous son nom stable. Garder les variantes utiles réunies dans un fichier maître si elles y sont conçues ensemble. Utiliser un sous-dossier individuel uniquement pour joindre les dépendances indispensables. Embarquer les textures compatibles, conserver les caches nécessaires en chemins relatifs `//` et contrôler la réouverture depuis la nouvelle adresse.
- Utiliser un espace de travail pour les essais, simulations et révisions. `ArtSource/` et `Sorties/` conservent notamment les archives, bakes et références. Après les vérifications essentielles, publier la source dans sa catégorie. Pour une reprise, conserver le nom canonique et vérifier la copie de travail avant tout remplacement. Préserver les originaux lors d’une migration.
- Le [résolveur de destination](../../Tools/Blender/evoria_asset_output.py) donne le chemin aux scripts qui prennent `--output`. Le configurateur Blender accepte `--ready-category` pour une nouvelle source autonome. Employer `--bundle` avec le résolveur pour une source accompagnée de ressources indispensables. Les scripts de reproduction historiques peuvent conserver leurs entrées et chemins de travail dans une copie de staging.
- `READY` qualifie une source Blender réutilisable. Conserver le statut réel d’intégration Unity dans le registre. Le futur placement consulte ce registre et `ASSETS_3D_READY/`. Garder les identifiants, pivots, contraintes, variantes et ports existants.

### Vérifications essentielles

Rouvrir le `.blend` final dans Blender. Vérifier le cadre d’ouverture, le pivot, l’échelle et les dimensions, l’intégrité de la géométrie, les matériaux et textures, puis observer la silhouette et les détails sous plusieurs angles dans la vue 3D. Si le modèle est animé, lire une plage représentative et examiner les contacts, déformations ou écoulements pertinents. Corriger immédiatement tout défaut important dans le périmètre et rejouer le contrôle correspondant. Signaler brièvement les contrôles réellement effectués et toute limite utile dans la réponse de livraison.

### Sols et substrats naturels

Pour une terre nue, une prairie, un tapis végétal avec substrat, un sous-bois ou un terrain naturel dont le sol est livré, ouvrir le [Skill Sols naturels](../../.agents/skills/evoria-advanced-soil-earth-engineering/SKILL.md). Appliquer Soil Microstructure First V2. Réutiliser les profils GEO et NAT et choisir des témoins à l’échelle. Construire relief, agrégats distincts, vrais pores et fractions enchâssées en géométrie ou displacement évalué. Réserver textures, bump et normales à la réponse PBR et au détail optique fin. Dans `PREVIEW_SOIL`, examiner le sol nu en solide et sous lumière diffuse, latérale et rasante, à 5–20 cm. Valider visuellement la graduation de tailles, les contacts, les matériaux et le raccord. Corriger la surface uniforme, les bosses répétitives et les grains posés avant la livraison. [Inspection du sol](../../.agents/skills/evoria-advanced-soil-earth-engineering/references/quality-and-performance.md#inspection-dans-blender)

Pour le couvert, utiliser le [contrat de contact](../../.agents/skills/evoria-advanced-soil-earth-engineering/references/vegetation-contact-and-transitions.md) et le [raccord métrique de parcelles](../../.agents/skills/evoria-advanced-soil-earth-engineering/references/modular-surface-contract.md). Garder source et matériaux éditables, aperçu Blender automatique et éclairage dynamique indépendant. Publier les maîtres de sol vérifiés en `MODEL_ONLY` dans `ASSETS_3D_READY/Ground/`. Un végétal isolé publie ses ancrages et son empreinte.

## Frontières de données

| Donnée | Contenu et propriétaire | Contrôle d’indépendance |
|---|---|---|
| Géométrie | Source Blender et meshes de jeu, silhouette, UV, normales et tangentes, ancrages, rig, LOD et proxies de collision. | Un clay et un wireframe permettent de lire relief, appuis et volumes sans texture. Les versions partagent le même repère. |
| Propriétés physiques | Profil de l’asset, avec unité, source et plage d’usage. Densité, friction, flexion, épaisseur physique, porosité ou absorption selon le support. Les systèmes terrain, physique, végétation et fluides appliquent ces propriétés. | Les paramètres physiques restent accessibles séparément des réglages visuels. Une carte d’épaisseur ou de rétention peut dériver du profil en gardant son unité ou son remappage documentés. |
| Matériau PBR | Pigmentation intrinsèque, réflectance, rugosité, microrelief, AO locale, épaisseur optique et couverture selon le matériau. | Examiner les cartes séparément et vérifier le matériau sec dans l’environnement de la phase en cours. Les couches environnementales conservent leurs propres masques et paramètres. |
| États environnementaux | Humidité et séchage, température, neige, gel, immersion, vent ou autre état pertinent. Les fournisseurs de météo, de fluides et de végétation publient les champs. L’asset applique une réponse locale bornée. | Varier et retirer un état sans remplacer les cartes de référence ni effacer les contributions des autres états. |
| Éclairage global | Horloge et astres côté atmosphère. Sources directes, ciel, lumière indirecte, ombres, sondes et reflets côté scène et HDRP. Exposition et effets de perception côté caméra et Volumes. | Déplacer une source et changer d’ambiance sans toucher au modèle ni à sa Base Color. Les ombres, reflets et transmissions suivent les conditions de scène. |

Attribuer une identité stable et un nom technique anglais. Relever dans la source éditable la graine et les réglages procéduraux utiles, les références autorisées et les mesures. Travailler en mètres, avec pivot et orientation d’usage. Pour un aller-retour Blender–Unity demandé, vérifier un repère asymétrique de 1 m. [Registre des assets](../ASSET_REGISTER.md)

## Base Color sans éclairage incrusté

**Aucune Base Color d’un asset naturel ne contient de soleil ou lune peints, d’ombre directionnelle ou ambiante incrustée, ni de reflet permanent.** Cette règle s’applique aussi aux atlas, couleurs de sommets qui modulent l’albédo et imposteurs jouables. L’alpha peut porter la découpe si le shader l’attend. Les couleurs intrinsèques de tissus, nervures, patines et minéraux restent visibles. L’AO locale est portée par une donnée séparée.

- À partir d’une photo ou d’un scan, conserver la source. Privilégier éclairage diffus, charte et prises polarisées si disponibles. Retirer ombres portées, reflets, dominantes et gradients d’éclairement mesurables, en conservant les variations de matière. Comparer les résidus à une source à lumière différente ou à un témoin procédural calibré. Un recadrage ou un filtre passe-haut seul ne valide pas le retrait de l’éclairage.
- Pour un bake de couleur dans Blender, isoler la contribution Color du bake Diffuse, sans contributions Direct/Indirect. Une branche de bake d’émission peut transférer une couleur déjà isolée de la lumière. Une passe Combined, un rendu studio ou une capture Unity reste une preuve de présentation. Produire normales, height et AO séparément. [Bake Cycles](https://docs.blender.org/manual/en/latest/render/cycles/baking.html?highlight=bake)
- Inspecter la carte seule au UV et sur un diagnostic sans éclairage. Faire tourner ensuite la lumière à cadrage et exposition fixes dans Blender ou dans HDRP selon la phase en cours. Une ombre ou un éclat restant collé au même texel appelle un contrôle de provenance, de carte ou de modulation avant admission.

## Préparer les matériaux et leurs réponses

Pour chaque fonction utile, garder le matériau parent, les cartes et leurs encodages ainsi que le paramètre consommé lisibles dans le graphe ou les propriétés. Pour une intégration demandée, relever le repli et le résultat de contrôle pertinents. Employer une valeur constante justifiée lorsqu’une carte n’apporte pas de variation utile. Renseigner « non applicable » avec le motif, par exemple transmission d’un bloc opaque. Un état en attente de fournisseur peut être préparé sous forme de masque, profil ou variante testable.

| Fonction | Données et comportement à préparer | Observation selon la phase |
|---|---|---|
| Couleur et couverture | Base Color encodée en sRGB, alpha de découpe si nécessaire. Pour la végétation à alpha, vérifier la même couverture dans rendu, ombres et LOD. | Couleur isolée et mips en marche, sans ombre fixe ni disparition abrupte. |
| Réflexions | Réflectance et rugosité cohérentes avec la matière, généralement diélectrique pour roche, sol et végétation. Laisser HDRP calculer les reflets d’après ses sources et sondes. Employer le support de shader approprié pour un film d’eau. | Reflet qui évolue avec lumière, ciel ou position de caméra. Vérifier la contribution et le repli effectifs. |
| Microrelief | Normales tangent-space, height ou détail à une échelle en mètres lorsque nécessaire. Garder la géométrie des silhouettes, des vrais creux et des arêtes qui portent l’ombre. | Profil, lumière rasante et raccord de normales après import. |
| Transmission des végétaux | Matériau éclairé avec transmission supportée, épaisseur et remappage selon organe, profil de diffusion lorsque requis, traitement double face et normales explicites. Une carte de découpe décrit la couverture. | Contre-jour et éclairage frontal comparables, avec occultation réelle, sans luminosité permanente dans les limbes. |
| Humidité | Paramètre de mouillage et masque de rétention ou d’exposition pertinents. Caler teinte apparente, lissage et film spéculaire sur le support. Préparer état sec, état humide et retour progressif. | Séquence pluie et séchage à même lumière, zones abritées et combinaison avec les autres états. |
| Neige, gel et autres variations | Masque de rétention et données de support, orientation et abri. Préparer couche de neige ou géométrie de dépôt si sa profondeur change le contour. Les variantes et les organes saisonniers restent identifiables. | Accumulation, retrait et absence de dépôt là où les conditions l’excluent. Contrôler silhouette et mips. |

En Blender, échantillonner les cartes de données sans conversion colorimétrique. Pour une intégration HDRP demandée, importer ces cartes en linéaire et les normales avec le type Normal Map. Pour la Mask Map du shader **HDRP/Lit**, R = Metallic, G = AO locale, B = Detail Mask et A = Smoothness. Convertir `1 − roughness` si la définition de la source est la grandeur perceptuelle complémentaire. Vérifier canaux, compression, densité de texels, mips et remappages sur le shader et la version réellement résolus. Tester les variantes nécessaires, notamment transmission et Coat. Un paramètre chiffré modifié par instance doit être consommé par la variante effectivement rendue. [Mask Map HDRP 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Mask-Map-and-Detail-Map.html) · [Mask Map HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)

Associer chaque champ à un fournisseur, une unité, un repère et un comportement en cas d’absence. Les paramètres d’instance composent les effets sans modifier le matériau maître ni réinitialiser les paramètres d’un autre système. Les valeurs injectées au laboratoire sont identifiées. Lorsque la qualification HDRP est demandée, vérifier la réponse sous soleil, lune, lumière indirecte et conditions atmosphériques pertinentes. Si la scène utilise des données précalculées, vérifier leur cohérence avec les changements de lumière et d’état visés. [Autorités de rendu](../../.agents/skills/evoria-advanced-lighting-engineering/references/integration.md) · [Mouillage](../../.agents/skills/evoria-advanced-atmosphere-weather-engineering/references/dynamic-wetness.md)

## Aperçu Blender et export de jeu

Avant la livraison d’une source Blender, appliquer le [standard d’aperçu du Skill éclairage](../../.agents/skills/evoria-advanced-lighting-engineering/references/blender-asset-preview.md). Choisir le profil lumineux adapté à la famille et un [mode de performance](../../.agents/skills/evoria-advanced-lighting-engineering/references/blender-asset-preview.md#modes-de-performance-du-viewport) stable. Appliquer [`NON_DESTRUCTIVE_OPTIMIZATION`](PERFORMANCE_STANDARD.md#optimisation-non-destructive) dès qu’une optimisation est envisagée. Garder la scène `EVORIA_PREVIEW` cadrée à l’ouverture avec la géométrie détaillée et les matériaux de référence, avec lampes et accessoires de présentation dans `EVORIA_PREVIEW_LIGHTING` et un monde de revue indépendant. Rouvrir le fichier et effectuer les vérifications essentielles dans cette scène. Les sources WAT suivent aussi leur [validation dans la vue 3D](../../.agents/skills/evoria-advanced-waterways-engineering/references/validation/viewport.md).

### Export et intégration demandés

Appliquer ces contrôles aux opérations prévues en `FULL_PIPELINE`.

1. Partir de la **liste positive** des objets de jeu dans la scène source. Contrôler leur sélection et leur ascendance avant export, y compris les supports de studio qui sont des meshes.
2. Examiner l’export. Si l’import est dans le périmètre, réimporter dans Unity. Désactiver l’import des caméras et des lumières sur les modèles naturels. Vérifier la hiérarchie importée, les dépendances et prefabs imbriqués. Le prefab de jeu contient ses renderers, colliders, rig, LOD et composants utiles. Les éléments de studio, y compris les éclairages et caméras désactivés, restent en dehors de cet arbre et de ses dépendances.
3. Pour les ressources Unity concernées, contrôler dimensions, pivots, transformations, slots, UV, bounds, collisions, LOD et réponse du matériau réimporté. Conserver chemin et `.meta` sous `Assets/_Project/`, ainsi que les GUID, affectations et overrides. Garder source et bakes maîtres hors du Player. Vérifier Git LFS pour les binaires. [Règles du projet](../../AGENTS.md) · [Chaîne Blender](../../.agents/skills/evoria-blender-pipeline/SKILL.md) · [Import FBX Unity](https://docs.unity3d.com/6000.2/Documentation/Manual/class-FBXImporter.html)

## Admission et reprise des assets existants

- **Intégrité.** Vérifier identité, provenance et droits, profil physique, cartes et encodages. Lorsque l’admission Unity est demandée, contrôler aussi la liste d’export, l’inventaire du prefab et les versions effectives.
- **Rendu.** Examiner silhouette et matière dans la vue 3D sous le profil d’aperçu adapté. Pour une mission Unity, comparer une lumière diffuse et deux directions de lumière directe à exposition fixe, puis vérifier indirect, lune, contre-jour des végétaux et états pertinents. Montrer les canaux utiles et le mouvement des ombres/reflets. Documenter les paramètres de scène qui changent par scénario.
- **États.** Tester l’activation, le retrait et la combinaison des états qui affectent le matériau. Relever valeurs, versions de fournisseurs et éventuelles injections de laboratoire. Consigner ce qui a été réellement branché.
- **Reprise.** Pour un asset existant, diagnostiquer en lecture seule et comparer les preuves disponibles. Identifier le fichier source et la correction la plus étroite. Vérifier une variante de travail à même cadrage et dimensions avant tout remplacement ciblé. Indiquer brièvement les points encore à vérifier. Utiliser un rapport dédié si la demande en prévoit un. [Validation du projet](../VALIDATION.md) · [Pipeline graphique](../GRAPHICS_PIPELINE.md)
