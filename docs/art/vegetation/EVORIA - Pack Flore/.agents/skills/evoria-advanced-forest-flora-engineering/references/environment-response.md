# Mouvement et états de surface

## Consommation des champs

Lire les signaux disponibles selon le [contrat](project-integration.md). Capturer la source, le temps d’échantillon et son repère. Définir repli stable au calme ou dernier état valide avec durée explicite selon le besoin. Brancher météo, terrain, eau et éclairage à leurs propriétaires. Un laboratoire peut injecter vent, niveau, courant et cycles déterministes pour une capture.

### Vent et contact

- Pour chaque organe choisir pivot, axe de flexion, rigidité, amplitude maximale, facteur d’exposition et phase. Conserver pivot et points d’attache entre LOD. Partir d’une base fixe et déformer successivement la tige, le rachis ou les rameaux, puis les pointes des limbes. Une fronde mouillée se plie en fonction du poids calibré. Une tige de jonc et une lame de graminée ont des amplitudes et des échelles distinctes.
- Utiliser un échantillon par instance ou cellule puis un champ local moins coûteux pour les pointes. La direction globale reste cohérente. Déduire la phase par taxon/instance avec seed stable et moduler la turbulence d’après abri et profils partagés. Tenir les feuilles et boutures attachées au repère de l’hôte animé. Refaire les bounds avec la déformation maximale et éviter d’inscrire les poids dans un canal non exporté.
- Lisser la cible du vent par temps réel. Pour un filtre d’ordre un à constante `tau > 0`, `gain = 1 - exp(-deltaTime / tau)`, puis `state += gain * (target - state)`. Cette approximation sert au mouvement visuel. Tester un échelon à plusieurs pas et calibrer amortissement et fréquence sous rafale. Pour contact, appliquer une perturbation locale de rayon, amplitude et durée bornés au champ existant, conserver le retour au repos et une sobre collision proxy si nécessaire.
- Utiliser mêmes positions et états temporels dans les passes visibles, depth et shadow. Les motion vectors demandent souvent un état précédent cohérent du vent et de l’instance, à vérifier dans le shader utilisé. Inspecter le profil au changement de caméra/LOD et sous TAA.

### Surface, eau et courant

Au pivot, lire l’identifiant de l’eau, `surface_y`, validité, profondeur de fond si connue et débit local. Définir la profondeur signée de la partie animée `surface_y - organ_y` dans un même espace. Un blend de part et d’autre de l’interface pondère vent et courant pour un organe amphibie, avec hystérésis ou marge de quelques échantillons si nécessaire. Vérifier les vitesses et longueurs d’organe observées séparément de leurs poids artistiques.

- Pliante ancrée. Fixer le pied sur le fond, garder une direction de croissance avec courbure aval croissante le long du chaume. Pour la renoncule, la partie filiforme s’oriente au courant. Pour la fontinale, mettre l’effet sur les longues pousses et la raideur sur la base. Cacher ou remplacer selon le stade si le niveau sort du domaine défini.
- Flottante ancrée. Déplacer la lame vers l’interface, ajuster le roulis à la surface avec amortissement et conserver la longueur utile du pétiole. Ne pas faire dériver le fond. Pour flottante libre, advecter la cellule de surface sous limites de densité et frontière d’eau, et utiliser interruptions/culling sur le patch.
- Émergente. Déformation par vent majoritaire en surface, sous l’eau par courant. Pour une lame dont un segment traverse l’interface, utiliser l’orientation des segments. Faire le test variation de niveau avec partie basse et partie haute visibles simultanément.
- Turbidité, caustiques, reflets, surface et ombre de l’eau sont lus dans le rendu de l’eau. Préparer une simple comparaison air/eau de l’asset avec le même éclairage. Vérifier profondeur de transmission, clignotement à l’interface et absence de flottement du pivot.

### Pluie, rosée, neige et gel

| Entrée météo | Donnée de la flore | Contrôle |
|---|---|---|
| Pluie et égouttement | Réception par orientation, mouillabilité, résistance et absorption relatives, masque humide et retard de séchage dépendant du milieu | Humidification non uniforme, retour au sec, courbure d’un organe fin, gouttes visibles seulement où justifiées |
| Rosée | Température de surface, humidité/condensation fournie, exposition au ciel | Dépôt local au bon moment, évolution du reflet et évaporation. Le consommateur ne calcule pas une autre météo |
| Gel et givre | Température, humidité et dépôt, masque de sommets et nervures exposées | Localisation et disparition progressive au redoux. Ne pas blanchir toute la plante |
| Neige | Charge, orientation normale et gravité, abri, persistance et régime de fonte | Dépôt sur supports crédibles, masse et flexion limitées, absence de neige sur faces en dessous ou organes immergés |
| Soleil, lune, saisons | Horloge des états, irradiation de scène et provenance de phénologie | Tester au laboratoire plusieurs lumières et profils. Pour l’état saisonnier, suivre [états](anatomy-phenology.md) |

Conserver les paramètres et évènements de faune, VFX et audio à l’interface. Un passage local peut déplacer visuellement une tige et signaler un froissement au système d’audio existant. Une floraison peut fournir un point d’intérêt pour la faune future. Tester les contacts sans colliders individuels et sans modifier la caméra par défaut.
