# Croissance procédurale et règles botaniques

## Séparer les mécanismes utiles

Définis des états de graine, germination, plantule, jeune pousse, jeune arbre, croissance, maturité et vieillissement. Représente la taille des unités, leur potentiel de branche, la présence de bourgeons et les dates saisonnières comme des paramètres. La dominance apicale, la position des bourgeons, leur activation, la lumière accessible, l’espace libre et la contrainte mécanique modulent les axes. Une règle d’environnement est bornée par l’espèce et l’âge observés. Pour un palmier ou un conifère caduc, commence sur un modèle dédié.

| Approche | Nécessité et coût |
|---|---|
| Profils de forme et graphes | Rapide à produire et éditer, adapté à la silhouette et au maintien des points d’intérêt. Les formes répétitives demandent des variations spatiales. |
| L-systems paramétriques | Règles de réécriture, pile d’axes et phyllotaxie pour les motifs répétables. Limiter profondeur et nombre de bourgeons. La concurrence de place ou de lumière réclame un champ externe. |
| Colonisation de l’espace | Points d’attraction dans l’enveloppe, propagent des axes vers les zones encore vides. Contrôler rayon d’influence, retrait des points atteints, pas et espace minimal. Le profil botanique filtre directions, étages et diamètres. |
| Simulation ciblée dans l’éditeur | Pour étudier une contrainte visible de croissance, produire des étapes puis cuire des assets. Définir la précision utile et la frontière de calcul. |

[Colonisation de l’espace, Runions et al.](https://www.algorithmicbotany.org/papers/colonization.egwnp2007.pdf)

## Tirer un asset d’un état de croissance

1. Échantillonne dans le repère de l’arbre initialisé par seed, version du générateur, état de site et profil. Écarte les pousses bloquées selon l’enveloppe lumineuse et les limites géométriques. Garde une relation parent–enfant et des identifiants qui survivent aux retouches.
2. Accumule longueurs et diamètres par âge d’axe et classe de port. Les couches d’écorce réagissent à l’âge local. À l’apparition d’une branche, donne un collet et un minimum de section adapté. Si une branche disparaît par casse ou recouvrement, conserve le lien avec la cicatrice.
3. Fige le graphe au moment de la génération, exporte les maillages, UV, poids de vent, variantes et attaches. Un changement de stade en jeu peut activer une variante préparée ou interpoler quelques paramètres visibles. Préserve les coordonnées de contact et les portes d’accès.
4. Compare deux graines d’une même espèce et deux stades de la même graine. Mesure proportions, nombre d’axes par ordre et distribution des attaches. Garde un test déterministe de génération et un audit des modifications manuelles.

[Architecture des profils](procedural-tree-generation.md) · [Stades de l’arbre](tree-age-variations.md) · [Branches](branching-architecture.md)
