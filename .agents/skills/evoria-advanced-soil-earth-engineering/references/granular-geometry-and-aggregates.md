# Structures et granulométrie V2

## Choisir une structure observable

Relever ensemble la structure de la couche, sa granulométrie, l’état hydrique, l’organisation des vides et les interfaces organiques. La comparaison d’une coupe et d’une vraie macro aide à établir cohésion, plans de rupture, degré de tassement et calibres. Employer [les conventions pédologiques](soil-structure-and-profiles.md) et les [témoins documentés](sources-and-reuse.md).

| Famille | Construction à partir de la station |
|---|---|
| Grumeleux et organo-minéral | Assembler quelques masses asymétriques en sous-unités imbriquées. Incorporer près des appuis des particules millimétriques et de fins filaments. Garder des interstices ouverts, des petites ruptures et des crêtes émiettées. Le groupe de mottes se prolonge dans la matrice. |
| Granulaire libre | Créer de petits grains rapprochés, secteurs triés et poches à faibles liaisons. Étager les petites dimensions et garder des bosses basses. Montrer des grains dégagés en macro et le tri dans les creux. |
| Subanguleux ou polyédrique | Sculpter plusieurs plans asymétriques, bords rompus et angles diversement émoussés. Dessiner quelques fentes réelles au contact des faces et traiter le dépôt de fines dans leurs fonds. Lier les fissures de retrait à la composition et à l’état. |
| Lamellaire, tassé ou encroûté | Orienter plaques minces et plans d’appui dans la coupe. Moduler selon le passage, la battance ou le dépôt. Conserver zones friables et quelques ruptures de peau. Préserver les clastes durs qui émergent après compaction. |
| Friable par érosion | Partir d’un agrégat parent, séparer faces récentes et anciennes, conserver plusieurs volumes rompus. Faire diminuer la taille des fragments depuis la cassure ou la zone d’apport. Contrôler leur appui en pente et le trajet des fines vers l’aval. |

Le [groupe métrique](blender-procedural-workflow.md) propose des interstices à partir de limites Voronoi déformées et de sous-unités perturbées par un bruit distinct. Choisir les masques et modifier la forme d’après la station. Utiliser la sculpture et les variantes instanciées pour les lèvres, pores sous-cavés et contacts que le déplacement vertical seul ne représente pas. À la loupe, vérifier qu’au moins des secteurs distincts de la même matrice montrent les limites et arrangements observés. Corriger les formes répétées ou radiales avant de densifier.

## Étager les classes réellement présentes

Décrire séparément texture pédologique de la terre fine, clastes grossiers et taille des mottes. La règle suivante guide la représentation dans Blender. Pour des clastes, mesurer un axe de lecture documenté, de préférence le second axe (b). Employer les tailles observées ou une cible artistique nommée. La fraction relative doit indiquer sa base de mesure et les densités leur aire de référence.

| Calibre indicatif | Représentation à la distance utile |
|---|---|
| < 0,2 mm | Réponse optique et mélange minéral ou organique. Bruit fin et texture calibrés. |
| 0,2–2 mm | Fines et sable visible en macro. Normales et displacement local au besoin. Quelques groupes de grains avec parallaxe lorsque le cadrage le résout. |
| 2–8 mm | Graves fines, émiettement des mottes et poches voisines. Déplacement évalué et groupes de petites instances dans les secteurs résolus. |
| 8–25 mm | Gravillons ou agrégats visibles en volumes partiellement enchâssés. Varier tri, formes et orientation selon le dépôt. |
| 25–70 mm et au-delà | Clastes marqués là où le parent les explique. Contrôler l’emprise, la réaction des faces, la fraction exposée et les appuis. |

Échantillonner une distribution par bandes avec une ou deux tailles dominantes d’après le témoin. Calibrer d’abord le nombre ou la couverture en vue de dessus, puis la fraction émergée en rasante et en coupe. Mesurer le diamètre final du modèle après mise à l’échelle. Une petite taille peut exiger une géométrie groupée dans une macro et un détail de surface à distance intermédiaire. Les [recettes par station](../assets/soil-v2-profiles.json) proposent des densités par m² projeté. Les classes, proportions et profondeurs à retenir suivent le site et les [fiches GEO](../../evoria-advanced-geology-ground-engineering/references/modeling/gravel-and-river-stones.md).

## Relier la pierre et la terre

Choisir plusieurs morphologies du même parent lorsque le témoin les montre. Employer les galets prêts quand le transport ou le dépôt expliquent la rondeur. Insérer les clastes sur plusieurs points d’appui avec des épaules de matrice, de fines transitions de granulats et des cotes d’enfouissement différentes. Partir d’une empreinte nominale tournée selon l’appui, la fabrique ou la pente. Vérifier la paroi aval, la position d’un claste devant un creux et le passage au grain fin près des groupes. Poursuivre la vraie matière dans les interstices.

Distinguer cassure, phase minérale, peau altérée et sédiment collé. Affecter à la pierre un masque de terre compatible avec la position du contact et un état de mouillage local. Contrôler l’albédo et la roughness sous la même lumière que la matrice. Écarter les têtes toutes blanches, les contours répétés et les ombres d’appui peintes. Publier l’enveloppe des clastes majeurs pour le [placement](vegetation-contact-and-transitions.md).

## Incorporer l’organique

Reprendre radicelles, feuilles sèches ou fragmentées, fibres de gaine, débris de bois et d’écorce selon la station. Relier radicelles à leur collet, bifurcation ou horizon, taper leur section et faire aller les tronçons exposés de la terre vers la terre. Raccorder les fragments à la surface par plusieurs appuis ou un enfouissement partiel. Les feuilles et fibres accumulent dans des abris, interstices et secteurs de rupture. La part fine d’humus influence localement cohésion, couleur, humidité et matière. Garder les ressources dans leurs bibliothèques. [Microdétails NAT-05](../../evoria-forest-micro-details/references/index.md#catalogue) · [Bois mort](../../evoria-deadwood-engineering/SKILL.md) · [Matières optiques](pbr-microrelief-and-scale.md)
