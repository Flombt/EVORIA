# ANNEXE A — Catalogue complet

# EVORIA — Catalogue des 152 références hydrologiques et aquatiques

Catalogue de production mixte : modules, plans d’eau, profils, états, effets et interfaces. Chaque référence doit disposer d’une fiche spécifique et d’un prompt ; les interfaces végétales réutilisent les assets de flore. V1 = utile à La Vallée de la Source, V2 = extension, Futur = autre biome ou simulation avancée. Les priorités sont proposées et modifiables.

| Catégorie | Nombre |
|---|---:|
| Sources et émergences | 12 |
| Ruisseaux et petits chenaux | 18 |
| Rivières, jonctions et transitions | 16 |
| Cascades, chutes et torrents | 16 |
| Mares, étangs, bassins et lacs | 16 |
| Zones humides et eaux diffuses | 12 |
| Berges, fonds et raccords | 12 |
| Interfaces avec la flore aquatique | 10 |
| Écoulement de surface, mousse et optique | 12 |
| États et événements hydrologiques | 10 |
| Marées et littoraux | 10 |
| Mers, océans et vagues | 8 |
| **Total** | **152** |

## 01 — Sources et émergences (12)
Dossier : `references/catalog/01-sources/`

- **WAT-001 — Source ponctuelle de fissure** (source, V1). Jet discret depuis une fracture réelle; raccord à un chenal de tête et débit réglable, sans eau apparaissant dans le vide.
- **WAT-002 — Résurgence sous bloc** (source, V1). Eau émergeant sous un rocher réutilisé; filet convergent, zone humide et petite sortie unique.
- **WAT-003 — Source de versant diffuse** (source, V1). Plusieurs suintements convergent dans une rigole; animation de films d'eau et collecte sans multiplication artificielle du débit.
- **WAT-004 — Source en pied de falaise** (source, V2). Émergence au contact de deux formations plausibles; chute courte puis chenal, masques d'humidité verticaux.
- **WAT-005 — Source de cuvette rocheuse** (source, V1). Remplissage lent d'une dépression avec seuil de trop-plein; ondulations locales et niveau stable à l'équilibre.
- **WAT-006 — Source bouillonnante non thermale** (source, V2). Remontée d'eau et agitation de surface au point d'émission; bulles seulement si présence de gaz ou entraînement d'air justifié.
- **WAT-007 — Résurgence karstique** (source, Futur). Sortie d'un réseau souterrain dans un contexte calcaire compatible; débit variable, grotte et conduit réutilisés.
- **WAT-008 — Source intermittente** (état/source, V2). Émission activée selon disponibilité hydrologique, avec vidange progressive du chenal; état sec rendu sans disparition brutale.
- **WAT-009 — Suintement de paroi** (source, V1). Filets minces et gouttes progressant le long du relief; pas de grande surface HDRP horizontale pour le film vertical.
- **WAT-010 — Source sous racines** (source, V1). Écoulement par un interstice du substrat près de racines existantes; aucune émission depuis le tissu végétal sans justification.
- **WAT-011 — Source de talus sableux** (source, V2). Front de suintement diffus, dépôt et chenal de drainage; stabilité du talus dépendant du profil géologique.
- **WAT-012 — Source thermale** (source, Futur). Eau chaude, vapeur visible uniquement si condensation favorable, profil thermique et minéral spécifique.

## 02 — Ruisseaux et petits chenaux (18)
Dossier : `references/catalog/02-streams/`

- **WAT-013 — Ruisseau droit peu profond** (segment, V1). Lit irrégulier, eau claire sur galets, courant stable; ports amont/aval de même classe et profondeur variable.
- **WAT-014 — Ruisseau droit en pente douce** (segment, V1). Profil longitudinal descendant continu, rides advectées et accélération plausible; largeur et pente bornées.
- **WAT-015 — Ruisseau forestier sinueux** (segment, V1). Courbe de faible rayon adaptée au gabarit, vitesse distribuée et berge extérieure plus sollicitée.
- **WAT-016 — Virage gauche de ruisseau** (segment, V1). Courbe modulaire avec tangentes aux extrémités, débit inchangé sans apport; géométrie miroir seulement si le matériau le permet.
- **WAT-017 — Virage droit de ruisseau** (segment, V1). Variante asymétrique avec racines et galets issus du catalogue; continuité des coordonnées d'écoulement.
- **WAT-018 — Ruisseau en S** (segment, V1). Deux courbures inverses, variation de vitesse latérale et transition continue de surface.
- **WAT-019 — Ruisseau à lit sableux** (segment, V2). Sable humide et rides submergées visibles; courant lent, turbidité distincte du matériau du fond.
- **WAT-020 — Ruisseau à lit de gravier** (segment, V1). Granulats partiellement noyés et petites variations de hauteur; reflets mobiles et caustiques contrôlées.
- **WAT-021 — Ruisseau à lit rocheux** (segment, V1). Eau épousant irrégularités du socle, chenaux secondaires courts et remous aux obstacles.
- **WAT-022 — Ruisseau sous racines** (segment, V1). Obstacles racinaires approuvés créant des déviations locales; vérifier volume libre et écoulement sous les arches.
- **WAT-023 — Ruisseau sous tronc tombé** (segment, V2). Bois mort réutilisé, contournement du support, remous et éventuelle retenue selon obstruction.
- **WAT-024 — Ruisseau encaissé étroit** (segment, V1). Berges abruptes, faible largeur, ombrage prononcé; animation lisible même avec lumière indirecte.
- **WAT-025 — Ruisseau de clairière** (segment, V1). Berges basses et herbe, variation de reflets selon ciel ouvert; pas de couleur solaire précalculée.
- **WAT-026 — Ruisseau entre blocs** (segment, V1). Courant se séparant autour des blocs et se rejoignant; champ vectoriel sans intersection solide.
- **WAT-027 — Ruisseau à seuil de galets** (segment, V1). Accélération locale sur un seuil, vague de surface en aval; continuité du niveau et de la pente aux ports.
- **WAT-028 — Ruisseau temporaire** (segment/état, V2). Lit identifiable à sec, mise en eau graduelle lors des apports; états humides conservant le support.
- **WAT-029 — Ruisseau ramifié peu profond** (segment, V2). Deux bras parallèles autour d'un îlot, répartition de débit et recombinaison contrôlées.
- **WAT-030 — Rigole de ruissellement** (segment, V1). Faible largeur, film d'eau et petits filets suivant microrelief; activation par état de pluie partagé.

## 03 — Rivières, jonctions et transitions (16)
Dossier : `references/catalog/03-rivers-junctions/`

- **WAT-031 — Rivière droite à courant modéré** (segment, V1). Section plus large, courant longitudinal, lit et rives séparés; interpolation de profondeur entre ports.
- **WAT-032 — Rivière lente profonde** (segment, V1). Surface peu agitée et absorption selon profondeur; vitesse non nulle, pas de texture bleue opaque.
- **WAT-033 — Rivière forestière large** (segment, V1). Courant central et marges plus calmes, reflets de canopée et variations de bathymétrie.
- **WAT-034 — Méandre de rivière** (segment, V2). Courbure large, banc intérieur et rive extérieure plausible; champ de courant orienté le long du chenal.
- **WAT-035 — Transition étroit vers large** (transition, V1). Diffusion du courant et baisse de vitesse à débit et profondeur compatibles; port de largeur différente.
- **WAT-036 — Transition large vers étroit** (transition, V1). Concentration du courant, contrôles de section et niveau amont; ne pas accélérer sans bilan.
- **WAT-037 — Transition faible vers forte pente** (transition, V1). Raccord progressif du fond et de la surface; pas de marche sauf seuil choisi.
- **WAT-038 — Transition pente vers plat** (transition, V1). Décélération ou changement de régime selon profondeur; préparer l'arrivée dans bassin ou tronçon lent.
- **WAT-039 — Confluence en Y** (jonction, V1). Deux entrées vers une sortie, tangentes compatibles et mélange de flux, débit sortant calculé.
- **WAT-040 — Confluence latérale en T** (jonction, V2). Affluent arrivant sur le côté, zone de mélange sans choc de deux animations opposées.
- **WAT-041 — Bifurcation autour d'îlot** (jonction, V2). Une entrée et deux sorties, bilan des débits et possibilité de réunion en aval.
- **WAT-042 — Réunion de deux bras** (jonction, V2). Deux bras de même réseau, éviter compter deux fois le débit source; continuité des niveaux.
- **WAT-043 — Rivière à banc de gravier** (segment, V1). Banc émergé variable avec niveau; circulation concentrée dans le chenal restant.
- **WAT-044 — Rapides sur blocs** (segment, V1). Ondes stationnaires, mousse advectée en aval et déviation autour des pierres; pas de blanc uniforme.
- **WAT-045 — Radier et mouille alternés** (segment, V2). Alternance peu profond turbulent puis plus profond lent; transitions de lit sans rupture visuelle.
- **WAT-046 — Gorge fluviale** (segment, V2). Lit étroit entre parois modulaires, débit et niveau compatibles; brume seulement si mécanisme justifié.

## 04 — Cascades, chutes et torrents (16)
Dossier : `references/catalog/04-waterfalls/`

- **WAT-047 — Cascade basse sur seuil** (chute, V1). Lèvre, lame mince, chute courte, impact et écume transitoire; deux ports à altitudes différentes.
- **WAT-048 — Cascade de 2 à 4 m** (chute, V1). Rideau discontinu, gravité et accélération, bassin récepteur dimensionné; simulation locale de référence.
- **WAT-049 — Cascade en marches** (chute, V1). Plusieurs ressauts et bassins intermédiaires, bilan du débit et dissipation à chaque impact.
- **WAT-050 — Cascade en éventail** (chute, V2). Étalement progressif sur roche inclinée, films et filets latéraux; masque d'adhérence à la paroi.
- **WAT-051 — Cascade en voile** (chute, V2). Lame fine semi-transparente se fragmentant en gouttes; contre-jour et absorption adaptés à l'épaisseur.
- **WAT-052 — Cascade en rideau large** (chute, V2). Lèvre horizontale ou irrégulière, variation latérale du débit et volume d'air entraîné.
- **WAT-053 — Cascade à plusieurs filets** (chute, V1). Séparation par reliefs puis réunion dans le bassin; pas de duplication du débit de la source.
- **WAT-054 — Cascade en goulotte** (chute, V1). Courant contraint sur roche inclinée, vitesse variable et éclaboussures aux rebords.
- **WAT-055 — Cascade libre en surplomb** (chute, V2). Détachement de la lame et trajectoire balistique, arrière du rideau visible sans plan opaque.
- **WAT-056 — Cascade adossée à falaise** (chute, V2). Eau partiellement collée au substrat, écoulement de film et contacts de roche; pas de pénétration.
- **WAT-057 — Grande chute verticale** (chute, Futur). Échelle hors V1, fragmentation multi-échelle, brume d'impact et budget de rendu à distance.
- **WAT-058 — Torrent à forte pente** (segment/chute, V2). Séquence de rapides et seuils, courant rapide contrôlé par pente et débit; pas de simulation intégrale particulaire.
- **WAT-059 — Cascade entre deux blocs** (chute, V1). Passage étroit, impacts asymétriques sur les faces, sortie vers bassin commun.
- **WAT-060 — Cascade sous racines** (chute, V2). Petite chute au contact de racines exposées, ruissellement et éclaboussures locales.
- **WAT-061 — Cascade à débit variable** (état/chute, V2). Profil étiage/normal/crue modifiant épaisseur, couverture et énergie d'impact sans étirer la vidéo.
- **WAT-062 — Bassin de réception de cascade** (transition/bassin, V1). Jet plongeant, zone d'aération, remous puis sortie calme; mousse évacuée, pas de croissance illimitée.

## 05 — Mares, étangs, bassins et lacs (16)
Dossier : `references/catalog/05-standing-water/`

- **WAT-063 — Mare forestière peu profonde** (plan d'eau, V1). Eau calme, rides de vent et fond visible par endroits; niveau global, contours irréguliers.
- **WAT-064 — Mare temporaire** (état/plan d'eau, V2). Remplissage et évaporation graduels, bord humide persistant, végétation appropriée.
- **WAT-065 — Mare à litière immergée** (plan d'eau, V1). Eau teintée par matière organique, feuilles du catalogue au fond; reflets et absorption distincts.
- **WAT-066 — Bassin de source clair** (plan d'eau, V1). Alimentation et sortie définies, rides concentriques au point d'arrivée; équilibre de niveau.
- **WAT-067 — Bassin miroir forestier** (plan d'eau, V1). Surface calme avec micro-ondes, réflexion des arbres et de la lune; ouvertures libres de plantes.
- **WAT-068 — Bassin rocheux naturel** (plan d'eau, V1). Cuvette en roche, limites de niveau, profondeur variable, contacts mouillés sur les bords.
- **WAT-069 — Bassin de rivière latéral** (plan d'eau, V2). Connexion au chenal par une entrée étroite, échanges et remous localisés; niveau commun si connecté.
- **WAT-070 — Étang forestier** (plan d'eau, V1). Surface plus étendue, zones de faible vent et berges végétalisées, variations lentes du niveau.
- **WAT-071 — Petit lac forestier** (plan d'eau, V1). Contours et bathymétrie paramétrables, rides et vagues légères selon fetch; pas de mesh géant importé.
- **WAT-072 — Lac moyen** (plan d'eau, V2). Représentation à tuiles ou surface native, vent par secteur, transition de profondeur et rives.
- **WAT-073 — Grand lac** (plan d'eau, Futur). Surface lointaine à LOD, vagues liées au fetch et zones abritées; échelle hors première vallée.
- **WAT-074 — Lac profond oligotrophe de référence** (profil/plan d'eau, Futur). Eau claire, forte profondeur optique, fond invisible au-delà des conditions plausibles; valider données réelles.
- **WAT-075 — Lac trouble riche en particules** (profil/plan d'eau, V2). Diffusion accrue et visibilité réduite, sans couleur uniforme; profondeur et concentration indépendantes.
- **WAT-076 — Lac de montagne** (plan d'eau, Futur). Berges rocheuses et profil thermique adapté, surface exposée au vent, éventuel gel saisonnier.
- **WAT-077 — Bras mort de rivière** (plan d'eau, V2). Ancien méandre isolé ou connecté lors de crue, faible courant et végétation de bord.
- **WAT-078 — Déversoir naturel de lac** (transition, V1). Niveau réglé par seuil de sortie, décharge dépendant de hauteur; raccord vers segment aval.

## 06 — Zones humides et eaux diffuses (12)
Dossier : `references/catalog/06-wetlands/`

- **WAT-079 — Marais d'eau douce** (zone, V2). Mosaïque d'eau peu profonde, sol saturé et végétation émergente; micro-ondes dans les trouées.
- **WAT-080 — Marécage boisé** (zone, V2). Eau entre troncs et racines, niveaux et occlusion cohérents; interactions sans fusionner les assets d'arbres.
- **WAT-081 — Prairie humide inondable** (zone/état, V2). Inondation par faible lame d'eau selon altitude; herbes émergentes et drainage progressif.
- **WAT-082 — Tourbière et gouilles** (zone, Futur). Petites cuvettes, eau organique et sphaignes compatibles; couleurs et propriétés validées par biome.
- **WAT-083 — Roselière inondée** (zone, V1). Tiges émergentes, rides amorties, courant faible; variation de densité sans collisions par tige.
- **WAT-084 — Marge à joncs** (zone, V1). Peuplement discontinu près du niveau d'eau, zones abritées et reflet des tiges.
- **WAT-085 — Petite flaque forestière** (zone, V1). Dépression réelle, film d'eau et impacts de gouttes; s'assèche progressivement.
- **WAT-086 — Flaque de sentier** (zone, V1). Contours adaptés aux rigoles et au tassement, profondeur faible et ruissellement possible.
- **WAT-087 — Nappe d'eau sur dalle rocheuse** (zone, V1). Film mince suivant pente et microrelief; shader local plutôt que grande surface de lac.
- **WAT-088 — Lit humide sans eau libre** (état, V1). Support saturé, réflexion modifiée et petits films selon masque; pas de volume d'eau fictif.
- **WAT-089 — Poche de stagnation derrière obstacle** (zone, V1). Faible vitesse derrière un bloc, échanges avec courant principal et dépôt éventuel.
- **WAT-090 — Zone de drainage de sous-bois** (zone, V2). Microchenaux et infiltration simplifiée, activation lors d'apports; bilan avec hydrologie de bassin.

## 07 — Berges, fonds et raccords (12)
Dossier : `references/catalog/07-banks-beds/`

- **WAT-091 — Berge terreuse douce** (interface, V1). Profil de pente et bande humide selon niveau; raccord sans flottement du support ni couture d'eau.
- **WAT-092 — Berge rocheuse** (interface, V1). Roches approuvées, surface mouillée sur la ligne d'eau et zone d'impact du courant.
- **WAT-093 — Berge de galets** (interface, V1). Granulats répartis par zones de courant, submersion partielle et variation de niveau.
- **WAT-094 — Berge sableuse** (interface, V2). Pente faible, limite d'humidité graduée et traces de petites vagues; pas de bord parfaitement droit.
- **WAT-095 — Berge érodée à racines** (interface, V1). Sous-cavage plausible, racines du catalogue et zone profonde; support solide distinct de l'eau.
- **WAT-096 — Berge végétalisée basse** (interface, V1). Gradients d'humidité, placement de plantes validées et zones d'eau libre.
- **WAT-097 — Fond de rivière de galets** (interface, V1). Bathymétrie visible, tailles cohérentes et occlusion par l'eau; animation des caustiques, pas du fond entier.
- **WAT-098 — Fond rocheux fissuré** (interface, V1). Socle géologique cohérent, petites poches d'eau, caustiques suivant la lumière.
- **WAT-099 — Fond sableux à rides** (interface, V2). Rides du substrat orientées selon le régime, mouvement de sédiments optionnel et lent.
- **WAT-100 — Fond vaseux** (interface, V2). Sédiments fins, turbidité lors de perturbations et contact progressif avec végétation.
- **WAT-101 — Plage lacustre** (interface, V2). Transition eau peu profonde vers sol sec, animation de petites vagues et bande mouillée.
- **WAT-102 — Gué naturel** (interface, V1). Traversée peu profonde, grosses pierres stables et courant entre obstacles; collision du fond et requête de profondeur.

## 08 — Interfaces avec la flore aquatique (10)
Dossier : `references/catalog/08-aquatic-flora/`

- **WAT-103 — Nénuphar blanc — Nymphaea alba** (interface flore, V1). Réutiliser le prefab de flore, ancrer le rhizome au fond, feuilles suivent surface et petites oscillations; eau calme.
- **WAT-104 — Nénuphar jaune — Nuphar lutea** (interface flore, V1). Réutiliser la fiche botanique, fleurs émergentes et feuilles flottantes selon état; pas de dérive libre de plante enracinée.
- **WAT-105 — Petite lentille d'eau — Lemna minor** (interface flore, V2). Petites frondes libres, agrégation dans zones calmes, advection et dispersion par lots GPU.
- **WAT-106 — Potamot nageant — Potamogeton natans** (interface flore, V2). Feuilles flottantes attachées, tiges submergées flexibles et limite de profondeur issue du profil.
- **WAT-107 — Potamot crépu — Potamogeton crispus** (interface flore, V2). Feuillage submergé ondulant au courant; ancrage et caustiques, pas d'animation aérienne recyclée.
- **WAT-108 — Myriophylle en épi — Myriophyllum spicatum** (interface flore, V2). Feuillage fin immergé, amortissement et déformation hiérarchique; limiter overdraw sous l'eau.
- **WAT-109 — Cornifle immergé — Ceratophyllum demersum** (interface flore, V2). Plante sans vraies racines, possibilité de dérive ou de rétention selon référence; ne pas imposer pivot enterré universel.
- **WAT-110 — Callitriche des étangs — Callitriche stagnalis** (interface flore, V2). Petites rosettes flottantes en eau peu profonde, réponse à la surface et tiges flexibles.
- **WAT-111 — Renoncule flottante — Ranunculus fluitans** (interface flore, V1). Feuilles immergées alignées au courant et fleurs de surface selon saison; éviter eau stagnante imposée.
- **WAT-112 — Sagittaire à feuilles en flèche — Sagittaria sagittifolia** (interface flore, V2). Feuilles émergentes, tiges et ancrage du fond; niveau variable et limites d'immersion.

## 09 — Écoulement de surface, mousse et optique (12)
Dossier : `references/catalog/09-water-effects/`

- **WAT-113 — Rides capillaires de surface** (effet, V1). Micro-ondes continues, fréquence et amplitude bornées, normales et reflets dynamiques.
- **WAT-114 — Ondes de vent de petit plan d'eau** (effet, V1). Direction issue du vent, amplitude liée au fetch; ne pas confondre avec advection fluviale.
- **WAT-115 — Ondulations concentriques de pluie** (effet, V1). Impacts temporels et amortissement, densité dépendant de l'intensité de pluie et de l'abri.
- **WAT-116 — Remous derrière obstacle** (effet, V1). Zone de recirculation locale, trajectoires de mousse cohérentes; pas de rotation de toute la rivière.
- **WAT-117 — Vague stationnaire de rapide** (effet, V1). Onde fixée au relief avec eau qui la traverse; motif et particules animés séparément.
- **WAT-118 — Mousse de surface advectée** (effet, V1). Formation par agitation et transport par champ de vitesse, dissipation et amas fragmentés.
- **WAT-119 — Écume d'impact de chute** (effet, V1). Émission au contact de l'eau réceptrice, durée et étendue liées à l'énergie du jet.
- **WAT-120 — Bulles submergées** (effet, V2). Trajectoires ascendantes sous impact, tailles et dissolution simplifiées; réfraction et profondeur.
- **WAT-121 — Embruns et éclaboussures** (effet, V1). Gouttes balistiques puis retour/évaporation, densité localisée et ombre/contre-jour cohérents.
- **WAT-122 — Brume de cascade** (effet, V1). Gouttelettes fines dispersées par vent partagé, volume limité et lumière volumétrique.
- **WAT-123 — Caustiques sous-marines** (effet, V1). Motifs lumineux mobiles issus des normales, source et profondeur; pas de motif emissif nocturne.
- **WAT-124 — Front de mélange de turbidité** (effet, V2). Transition advectée entre deux eaux, dispersion et absorption; mélange conservatif approché.

## 10 — États et événements hydrologiques (10)
Dossier : `references/catalog/10-hydrologic-states/`

- **WAT-125 — Étiage** (état, V2). Baisse progressive de débit et niveau, bancs exposés, végétation et bande humide cohérentes.
- **WAT-126 — Débit normal de référence** (état, V1). Profil calibré par section, niveau et vitesse stables; animation de base reproductible.
- **WAT-127 — Crue de rivière** (état, V2). Débit accru, montée du niveau et éventuel débordement suivant terrain; turbidité et mousse ajustées.
- **WAT-128 — Crue soudaine** (état, Futur). Onde de montée transitoire propagée dans le réseau, temps de réponse et bilan explicites.
- **WAT-129 — Débordement de bassin** (état, V2). Franchissement d'un seuil de trop-plein, chemins aval et conservation du volume.
- **WAT-130 — Ruissellement après pluie** (état, V2). Apports de pluie efficaces selon surface et infiltration, retard et évacuation vers chenaux.
- **WAT-131 — Fonte de neige alimentant rivière** (état, V2). Apport fourni par météo/fluide thermique, délai et variation de débit; pas de double comptage.
- **WAT-132 — Gel de bordure de lac** (état, V2). Glace progressive sur zones favorables, phase solide et surface liquide séparées; pas de gel instantané universel.
- **WAT-133 — Dégel et plaques flottantes** (état, Futur). Fragmentation optionnelle, dérive et fonte cohérentes; conserver le volume équivalent en eau si simulé.
- **WAT-134 — Assèchement progressif** (état, V2). Diminution de volume et zones humides résiduelles; le fond reste visible, pas de disparition instantanée.

## 11 — Marées et littoraux (10)
Dossier : `references/catalog/11-tides-estuaries/`

- **WAT-135 — Estran sableux à marée basse** (zone/état, Futur). Zone découverte selon niveau astronomique et topographie, sable humide et petits chenaux.
- **WAT-136 — Estran sableux à marée haute** (zone/état, Futur). Même géométrie, montée et recouvrement continus; connexion au niveau marin commun.
- **WAT-137 — Estran rocheux** (zone, Futur). Roches, cuvettes et ligne d'eau mobile; embruns et algues uniquement si disponibles.
- **WAT-138 — Mare de marée isolée** (plan d'eau, Futur). Cuvette résiduelle coupée de la mer à basse mer, échange lors du recouvrement; niveau indépendant temporaire.
- **WAT-139 — Chenaux de marée** (segment, Futur). Courant réversible lié au gradient de niveau, transition par courant faible et vérification des ports bidirectionnels.
- **WAT-140 — Estuaire à mélange eau douce/salée** (jonction, Futur). Apport fluvial et niveau marin, mélange simplifié, turbidité et salinité documentées.
- **WAT-141 — Lagune littorale** (plan d'eau, Futur). Échange par passe, vent et renouvellement dépendant du profil; eau distincte du large.
- **WAT-142 — Vasière intertidale** (zone, Futur). Sédiment fin découvert à marée basse, drainage par microchenaux et ligne humide persistante.
- **WAT-143 — Cycle vives-eaux/mortes-eaux** (profil, Futur). Variation d'amplitude à partir des composantes astronomiques locales, pas un effet quotidien identique.
- **WAT-144 — Surcote météorologique** (état, Futur). Contribution de vent et pression séparée de la marée; niveau régional et inondation si terrain compatible.

## 12 — Mers, océans et vagues (8)
Dossier : `references/catalog/12-marine/`

- **WAT-145 — Mer côtière calme** (plan d'eau, Futur). Petites vagues, reflets du ciel, profondeur et transition vers plage; profil marin partagé.
- **WAT-146 — Océan au large** (plan d'eau, Futur). Houle multi-échelle, surface étendue à LOD; modèle spectral ou HDRP natif selon coût.
- **WAT-147 — Houle de longue période** (effet, Futur). Ondes régulières mais non parfaitement répétitives; vitesse de phase et direction distinctes du courant.
- **WAT-148 — Vagues de plage déferlantes** (interface/effet, Futur). Shoaling et rupture en faible profondeur, écume et reflux; animation localisée selon pente.
- **WAT-149 — Vagues sur côte rocheuse** (interface/effet, Futur). Impact et projections, retrait et films humides sur roche; pas de déferlement uniforme sur toutes les faces.
- **WAT-150 — Mer agitée par tempête** (état, Futur). Vent fort, houle et embruns selon météo, transition progressive et horizon cohérent.
- **WAT-151 — Crique abritée** (plan d'eau, Futur). Réduction des vagues par exposition et relief, échanges avec mer, eau calme près du bord.
- **WAT-152 — Courant marin de surface** (profil/effet, Futur). Champ régional indépendant de la phase de houle, advection de mousse et objets flottants compatibles.
