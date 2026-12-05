# Écologie, placement et communautés

## Cartographier le milieu avant de distribuer

Produire un jeu de cartes par contexte plutôt qu’un masque unique d’humidité. Échantillonner un repère monde et conserver provenance, unité, fraîcheur et couverture de chaque couche.

| Couche | Mesure ou donnée attendue | Décision |
|---|---|---|
| Lumière | Ouverture de canopée, lumière directe et diffuse à la saison, ombre du relief | Une printanière de sous-bois dépend de l’ouverture saisonnière, une roselière d’une bande éclairée |
| Sol | Type de substrat, épaisseur en mètres, réaction/pH si mesuré, drainage, saturation et durée relative | Calcicole et acidocline dans des parcelles géologiquement cohérentes, litière/drainage et poches rocheuses distincts |
| Relief | Altitude relative, pente en degrés, normale, orientation, fissures et calages | Réserver des sockets d’ancrage pour les espèces de fissure et garder une direction de croissance plausible |
| Eau | Distance à l’eau, profondeur fond/surface, régime et vitesse, variation de niveau, dépôts et turbidité | Classer sol frais, saturé, littoral amphibie, eau calme, eau à courant. Le substrat et la lame d’eau se calculent séparément |
| Autres organismes | Hôtes vivants/morts, âge, couvert, emprise et associations établies | Vérifier essence et station des lichens et champignons, place des arbustes et trouées |
| Perturbation et aménagement | Chemin, clairances caméra/collisions, zones peintes, souches, sol tassé, visibilité et crues | Contrôler les exclusions, garder des vides artistiques et rendre les overrides de production rejouables |

Chaque champ marqué `unknown` remet la précision écologique en attente. Une préférence qualitative indique une zone de recherche. Un indice de flore, comme Landolt H/L/R/T, ne se convertit pas directement en mètres, pH, température ou débit. Mesurer les couches pertinentes à la région retenue (ou étiqueter leurs valeurs d’art) avant d’ouvrir les seuils de production. La surface du prototype dépend du jalon.

## Évaluer puis échantillonner

1. Filtrer par biome, proximité de l’hôte et exclusions (allée, eau libre à préserver, roselière en rapide, absence de substrat ou hors limite verticale). Les règles fortes portent la justification et la classe de provenance. Si une règle indispensable est impossible à évaluer, produire un aperçu marqué incomplet, sans en déduire une implantation finale.
2. Définir pour chaque préférence `s_i(x)` une valeur d’aptitude `0..1` et une pondération calibrée sur la mini-parcelle. Une rampe douce convient à une transition d’humidité ou de lisière. Un pic à plateau convient à un intervalle. Calculer, par exemple, une moyenne pondérée sur les couches renseignées. Garder leur fraction de couverture et rejeter les candidats de faible confiance lorsque la précision est requise. La moyenne est un outil de composition. Elle ne permet pas de compenser un hôte absent ou une exclusion forte.
3. Poser en premier le squelette à grande échelle (cellule de communauté, chemins et ouvertures), puis les patchs de dominantes et les petites colonies. Un Poisson disk à rayon adapté interdit les recouvrements critiques. La densité cible et des amas à plusieurs échelles donnent des écarts de couvert crédibles. Échantillonner les espèces secondaires sur les bords ou dans des trouées avec une seed liée à la zone et un ordre stable.
4. Utiliser deux échelles de pose pour un habitat dense. Grands patchs pour enveloppe et vides, petites touffes pour orientation et variation courtes. La litière, le sol, les pierres et l’eau libre participent à la distribution. La palette de la scène peut n’employer que quelques taxons compatibles par morceau. Une espèce rare est placée ponctuellement sur la preuve du microhabitat.
5. Lier l’ancrage après le choix de cellule par raycast avec masque explicite, point de contact sur le support évalué, normale filtrée et nom du support. Pour la flore enracinée, appliquer le [calage du pied et le contrôle de la jonction](../../evoria-ecological-placement-intelligence/references/methods.md#implantation-des-plantes-enracinées). Échantillonner plusieurs points si la couronne occupe une grande emprise. Séparer support au sol et orientation de l’organe. Pour une plante fixée sur hôte, enregistrer transform local et ID. Pour une plante d’eau, conserver coordonnées du fond ou de surface selon le type et vérifier que les pivots de fond restent stables.
6. Sauvegarder `seed`, version des règles et cartes, cell ID, overrides manuels et raisons de rejet. Affecter chaque cellule par coordonnées et génération, indépendamment de l’ordre de parcours. Un dry-run montre seuls les deltas. Regénérer le même contour sur deux exécutions, comparer IDs et positions ordonnées avec tolérance documentée. Examiner la traversée et les bords de cellules depuis la caméra.

Pseudo-code pour une cellule, à développer dans le propriétaire de la génération si demandé.

```text
samples = stratified_points(cell, seed(cell_id, plan_seed))
for candidate in stable_order(samples):
    env = sample_maps(candidate.position)
    rules = evaluate_exclusions(candidate.species, env)
    if rules.blocked or rules.missing_required_input:
        record_rejection(candidate, rules)
        continue
    score, evidence_coverage = weighted_preferences(candidate.species, env)
    if passes_density(candidate, score, evidence_coverage):
        support = project_to_surface(candidate, env)
        add_if_valid_anchor_and_spacing(candidate, support)
```

## La Vallée de la Source

Les espèces ci-dessous sont des candidats de l’[annexe](source-catalog.md). Décider selon le substrat, le régime d’eau, la région climatique et le jalon du projet.

| Zone | Communauté et limite | Essai de transition |
|---|---|---|
| Entrée | Noisetier en cépées, fraisiers, brunelle, primevères et herbes fines, franges de ronce | Maintenir la poche de sol nu et l’allée dans la transition au sous-bois |
| Sous-bois principal | Dryopteris, Athyrium, oxalide, gaillet, laîche des bois, mélique, lierre, mousses et litière. Anémones si la lumière printanière convient | Faire varier le couvert, montrer creux secs et trouées, vérifier la lumière reçue au sol |
| Rivière centrale | Laîche espacée, menthe, cardamine et prêles au gradient de rive. Fontinale sur roches immergées. Renoncule flottante si le chenal local le permet | Traversée visuelle de sol humide à lit actif et distinction zone calme/rapide |
| Clairière du Grand Chêne | Trèfles et herbes, campanules, digitales si sol convenable, noisetier en lisière et lierre/mousse à quelques racines | Partir des sockets d’hôte, éprouver les passages autour du chêne et limiter l’ombre continue |
| Ravin des Roches Humides | Mousses, hépatiques, fougères souples et scolopendre sur le substrat attesté | Différencier parois ruisselantes, poches de sol, fissures sèches. Réserver les grandes fleurs de pleine lumière à l’ouverture |
| Bassin inférieur | Iris, joncs, laîches, salicaire, reine-des-prés. Quelques roselières et nénuphars dans les poches calmes et éclairées | Observer reflets sur eau libre, convergence de rivage et absence de feuilles flottantes en rapide |
| Chemin vers la source | Herbes et ligneux bas de talus, myrtilles et callunes sur secteur acide, jeunes arbustes en replis et fougères | Tester pente, ombrage et visibilité horizontale du chemin |
| Sommet de la source | Orpins et herbes de fissures sur pierre exposée, fétuque de pelouse si identité confirmée. Mousses et cardamines limitées aux niches de résurgence | Traverser le contact sec/humide. La petite élévation reste celle d’une vallée tempérée, sans hypothèse alpine |

Mesurer la clairance et l’intérêt visuel de chaque limite à la hauteur de la caméra réelle. Comparer carte diagnostic et vue de jeu côte à côte, puis relever densités, aire couverte par communauté et intersections répétées. [Scénarios FL-20, FL-34 et FL-35](laboratory-scenarios.md)
