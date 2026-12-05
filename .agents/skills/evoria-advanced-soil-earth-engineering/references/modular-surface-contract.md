# Contrat modulaire de parcelle

## Entrées paramétriques et provenance

Adopter l’origine XY du terrain, les axes et le datum Z du projet. Dans Blender, travailler à un mètre par unité et appliquer les transformations de pose utiles avant de construire la géométrie locale. Pour représenter un repère géographique de grands nombres, conserver une origine de zone commune et son décalage documenté. Résoudre sa transformation dans le même sens pour sol, eau et végétation. Partager la résolution de champ, l’ancrage centre ou coin, la convention de lignes et la valeur manquante. [Grille et ports NAT-07](../../evoria-terrain-erosion/references/interfaces.md)

| Famille | Entrées et limites |
|---|---|
| Surface | Maillage cible, étendue et datum en m, pente en degrés, orientation, courbure et cartes de dépression, érosion et drainage référencées. |
| Composition | Profil et `source_catalog_ids`, lithologie, tailles de fractions en m, densité par m² si utilisée, matrice et élément grossier, organique et plage d’enfouissement en m ou en fraction de l’épaisseur du claste. Déclarer la base masse sèche, volume ou couverture de chaque fraction. Additionner uniquement sur la même base et des classes disjointes. |
| Structure | Intensité et taille du mesorelief en m, pression relative ou compaction visuelle avec convention, épaisseur de croûte et ouverture de fissure en m, masques de transition `0..1`, zones d’érosion. Borner les paramètres d’après le profil et l’échelle observée. |
| Environnement | Exposition, humidité et rétention avec convention, température et cote avec unité, fournisseur et validité. Lire [SurfaceState](moisture-and-surface-states.md). |
| Placement et qualité | Emprises et exclusions, bandes de pente et d’ancrage, `placement_seed` stable, variation, densité par m² avec base de surface projetée ou surface réelle déclarée, résolution et budget séparés pour qualité interactive et proximité. |

Le coupon de 0,25 × 0,25 m sert à inspecter la macro. Les formats 1 × 1 et 2 × 2 m servent de patchs de travail, 5 × 5 et 10 × 10 m de repères de parcelle. L’étendue échantillonne une plus grande portion de champ tout en conservant taille de bruit, granulats, profondeur de déplacement et densité en unités physiques. Pour une coupe ou un module isolé, conserver dimensions et rotation autorisée et choisir un détail adapté au contexte.

## Calculer et vérifier un raccord

1. **Partager les champs avant la découpe.** Employer une surface continue ou des champs monde communs échantillonnés à la même grille sur les frontières. À un port fixé, fournir position, datum, hauteurs, tangente, normale, orientation aval si elle existe, largeur, tolérances et marge de raccord. Calculer normales et variation de pente depuis des échantillons de part et d’autre avec la même interpolation. Si deux maillages sont nécessaires, réutiliser les sommets du bord ou évaluer exactement aux mêmes coordonnées et pas. Un LOD distinct doit conserver le bord ou l’adapter au port approuvé. Vérifier la compatibilité des rotations et de la pente avant de joindre.
2. **Mélanger en bande utile.** Définir une distance signée depuis le même bord ou l’axe physique. Appliquer une courbe continue à dérivée nulle aux extrémités, par exemple `t²(3−2t)` sur une progression bornée `t`. Utiliser des poids cohérents pour hauteur et dérivée, amplitudes de displacement, proportions, granulats, rugosité, humidité et couvert. Si les profils possèdent des champs de relief différents, mélanger leurs surfaces dans la bande et préserver tailles et échelle métrique. Tester points porteurs et masques après le mélange. Pour rigole, berge ou roche, conserver sens d’écoulement, gabarit et influence des ports existants. [Raccords GEO](../../evoria-advanced-geology-ground-engineering/references/modeling/soil-and-path-tiles.md)
3. **Déterminer les instances indépendamment de la tuile.** Utiliser les coordonnées de la grille monde et la révision du générateur pour les clés de candidats. Évaluer les marges des deux côtés sur une largeur au moins égale à la portée des contraintes d’empreinte et de filtre. Pour les règles d’espacement, traiter les voisins avec une priorité déterministe cohérente. Garder un seul propriétaire suivant la convention de cellules semi-ouvertes en XY ou du générateur central. Des clastes peuvent dépasser leur cellule par leur emprise, l’origine de leur candidat tranche la propriété. Réutiliser la [méthode déterministe](../../evoria-procedural-generation/references/deterministic-placement.md).
4. **Contrôler le raccord évalué.** Comparer positions Z, tangente transversale et normales aux mêmes coordonnées, puis continuité de composition, contact et nombre d’instances uniques le long du bord. Fixer la tolérance de hauteur et d’écart angulaire d’après appuis, résolution et angle rasant du sujet. Comparer les tuiles dans les rotations proposées et vérifier que l’eau rejoint son exutoire. Rejeter un port qui dépasse ce contrat avant le placement.

### Exemple de raccord entre prairie et humus

Évaluer les deux profils sur la même grille et la même peau d’entrée dans une bande plus large que le raccord visible. Pour chaque point XY, lire les cotes complètes `z_prairie` et `z_humus` et calculer `z = (1-w)*z_prairie + w*z_humus` avant la découpe des tuiles. Le poids continu `w` suit une distance signée commune. Recalculer les normales sur le support mélangé, puis rééchantillonner les appuis. Partager cette bande ou ses mêmes échantillons des deux côtés.

Utiliser le même poids pour les masques de composition, la réponse PBR et la densité effective. Si les deux matériaux ont des palettes différentes, mélanger leurs paramètres ou leurs réponses dans un matériau commun sur la bande. Garder les tailles effectives des grains et les clés de chaque profil et variante. Filtrer les deux jeux de candidats par leur poids respectif, puis résoudre conjointement leurs emprises avec un propriétaire par instance. Vérifier le résultat final sous lumière mobile et avec le couvert masqué.

## Champs publiés par V2

Le groupe métrique V2 stocke les flottants suivants sur le domaine POINT. Conserver leur sémantique et interpolation lorsqu’ils passent dans une autre représentation. Le code fournit des mesures optiques bornées et une candidature de granulats. Les états mesurés et les décisions de pose restent chez leurs propriétaires.

| Champ | Sens |
|---|---|
| `soil_aggregate`, `soil_pore` | Intensité structurale de surface et ouverture relative dans l’assemblage. Le support évalué décide de la profondeur et de l’appui en mètres. |
| `soil_compaction`, `soil_erosion` | Intensités bornées du profil de station, avec provenance et unité d’origine séparées. |
| `soil_organic_cover`, `soil_mineral_exposure` | Masques d’exposition au sein de la matrice. Une proportion mesurée garde sa base. |
| `soil_wetness`, `soil_masks_valid` | État visuel remappé et présence du paquet de champs V2. Pour une valeur obligatoire inconnue, suivre les règles du fournisseur et de placement. |

Appliquer les mêmes limites, poids de bord et échelle métrique aux champs partagés et aux candidats filtrés. En cas de révision qui change le relief ou les obstacles, invalidation locale du cache de contact. Pour une simple évolution de la matière, conserver les clés et transformations.

## Données conservées dans le maître

Consigner les valeurs dans propriétés Blender, groupes ou texte interne lisible par l’assembleur. Réutiliser conventions GEO et registre quand elles couvrent un champ. Associer à chaque mesure, cible artistique ou inconnue sa provenance et sa définition. Le [contrat de contact](vegetation-contact-and-transitions.md) règle la requête évaluée.

| Groupe | Champs utiles et interprétation |
|---|---|
| Identité | `asset_id` identité source ou clé de travail, `profile_id` profil SOIL, `source_catalog_ids` propriétaires et origines, `source_status` statut de la source au registre avec provenance des données séparée. |
| Emprise | `dimensions_m`, origine/datum/axes et orientation, `height_bounds_m` [min, max] dans ce repère, `detail_scale_m` bandes et amplitudes représentées, `surface_id` et `surface_revision` pour identifier le support de pose. |
| Milieu | `parent_material`, `soil_texture_class` avec convention, `coarse_fraction` et `organic_fraction` avec base et unité, `moisture_state` (fournisseur, unité, validité), `compaction_state` (mesuré ou art, avec convention). |
| Limites et pose | `edge_mode` (continu, port ou fin de coupe, selon usage), ports et marges si applicables, `allowed_slopes` en degrés et par usage, `compatible_biomes` par clé de station, `vegetation_support` vers la surface, zones et exclusions utiles. |
| Rejeu et budget | `placement_seed`, révision de règles, `quality_profile` et paramètres de densité et de détail associés. |

Un modèle prêt porte le statut réel du [registre](../../../../docs/ASSET_REGISTER.md#bibliothèque-blender-prête). Les fiches de design SOIL peuvent désigner une règle ou une ressource à qualifier. Les champs spatiaux, ports et métadonnées constituent la frontière transmissible. Lors d’une future intégration demandée, choisir les formats, unités et capacités du HDRP résolu. Garder les groupes Geometry Nodes et shaders Blender dans leur rôle d’édition du maître.
