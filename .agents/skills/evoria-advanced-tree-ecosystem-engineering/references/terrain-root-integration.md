# Terrain, ancrage et adaptation des racines

## Définir les entrées et le repère

Le terrain fournit altitude, normale, géométrie rocheuse et masques de station disponibles. Relève profondeur utile, rugosité, humidité, zones saturées, berge, érosion, rochers, obstacles et surfaces candidates. Pour une heightmap, consulte une hauteur ou pente en espace monde. Sur falaise, surplomb ou rochers, emploie une interrogation géométrique locale qui choisit la surface réelle. Le fluide fournit les niveaux et l’évolution du rivage. Les trous et surfaces non couvertes demandent un état explicite. [Terrain Evoria](../../evoria-terrain-worldbuilding/SKILL.md) · [Érosion et sédiments](../../evoria-advanced-fluid-engineering/references/erosion-sedimentation.md)

## Adapter la pose et les racines

1. Place le collet à la cote du sol évalué, par une coupe et quelques échantillons autour de l’empreinte. Renseigne la base du tronc et le contact dans le repère du prefab. Conserve le port naturel du fût par rapport à la gravité et ajuste les appuis à la pente locale. [Contact avec le sol évalué](../../evoria-advanced-soil-earth-engineering/references/vegetation-contact-and-transitions.md) · [Contrat d’ancrage NAT‑12](../../evoria-ecological-placement-intelligence/references/grounding.md)
2. Oriente les axes avec contraintes souples. Un coût spatial peut augmenter dans la roche et près des zones interdites, tout en préférant un substrat ou une fissure documentée. Limite la courbure entre segments et la distance maximale d’un détour. Applique les règles de biome comme plages, puis utilise des ancres éditables pour les parti-pris du sujet.
3. Classe les anneaux le long d’une racine à partir de la position de l’enveloppe, pas seulement de son centre. Sur une zone peu pentue, compare `y_c ± r_vertical` à la hauteur de sol. Pour les volumes fermés, une distance signée échantillonnée sur le contour gère mieux les pentes et changements d’axe. Distingue partie enterrée, part émergente, pont volontaire et segment qui flotte par erreur.
4. Intègre le sol avec transitions de profondeur, masque d’humidité, litière et éventuellement retouche de berge. Garde les retouches dans une couche identifiée. À la régénération, reprends les ancres, exclusions et règles du terrain enregistrées.
Choisis des tolérances en mètres adaptées à la plus petite géométrie inspectée. Marque dans la fiche les arches et sections suspendues attendues. Lors d’une reprise du raccord, vérifie que les fibres du fût se prolongent dans les racines. Contrôle le grain avec une grille UV métrique et transfère les UV localement si une fusion l’a pincé. Dans une variante de terrain, isole les guides et la portion de collet qui changent. [Racines apparentes](exposed-roots.md) · [Standard du tronc](workflows/trunk-bark-standard.md)

## Choisir les affleurements selon le site

Les départs proches du tronc et les appuis d’arbres matures en sous-bois ancien peuvent rester lisibles si la station le justifie. Ajuste leur nombre et leur longueur visible aux conditions locales.

| Milieu | Implantation |
|---|---|
| Herbe dense | Garde les affleurements discrets, surtout près du collet, et laisse des touffes recouvrir progressivement leurs bords. [Flore](../../evoria-advanced-forest-flora-engineering/SKILL.md) |
| Terre nue ou sentier forestier | Raccorde les affleurements à la terre et à l’usure des bordures. Un franchissement visible demande un relief ou une usure qui l’explique et un passage praticable. [Terre](../../evoria-advanced-soil-earth-engineering/SKILL.md) · [Sentiers](../../evoria-advanced-natural-trails-engineering/references/ecology/edges-and-wear.md) |
| Pente, sol mince ou sol érodé | Adapte chaque axe au profil local. Laisse émerger les parties mises à nu et vérifie où elles reprennent appui puis replongent dans le substrat. |
| Sol rocheux | Contourne les volumes rocheux, épouse un relief sur un contact court ou emprunte une fissure présente dans le modèle. [Géologie](../../evoria-advanced-geology-ground-engineering/SKILL.md) |
| Berge de mare ou zone humide | Ajuste la part visible au relief de berge, à l’érosion et aux niveaux d’eau. Préserve la lecture de la rive et de la ligne d’eau. [Interfaces de berge](../../evoria-advanced-waterways-engineering/references/ecology/aquatic-interfaces.md) |

## Contrôle des racines en contexte

Effectue ce contrôle avant la validation d’un arbre, d’un module ou d’une scène qui en contient. Sur un modèle isolé, utilise un support témoin adapté à sa station. Pour une implantation, contrôle le relief évalué et le décor de la scène ou du module à valider. Reprends les vérifications sur les arbres concernés après toute modification de pose, de variante, de relief, de bordure ou de niveau d’eau qui change les contacts ou la part visible.

1. **Collet et appuis.** En coupe et en orbite proche, vérifie que l’évasement se lit, même discrètement, et que chaque départ se raccorde au volume du fût. Vérifie la continuité des appuis et des replongées. Pour une arche justifiée, contrôle ses appuis et le volume libre sous elle.
2. **Forme et empiètement.** En plan puis de profil, compare l’enveloppe réelle des portions visibles au sentier praticable, aux bordures, aux pierres, à l’herbe et à la rive. Confirme les intersections suspectes en coupe. Repère les pénétrations incohérentes, les obstacles inutiles, les tronçons flottants, les saillies trop longues ou hors échelle et les axes raides ou réguliers. Vérifie les colliders, l’enveloppe d’oscillation si l’arbre est animé et les appuis sur les LOD concernés. [Arbres et joueur](tree-interaction-physics.md)
3. **Lecture en scène.** Depuis le parcours à hauteur du regard et les cadrages utiles, inspecte en Solide puis sous la lumière de la scène et une incidence rasante. Les racines doivent renforcer l’ancrage perçu et laisser lisibles le sentier, le sol, l’herbe, les pierres et la mare. [Éclairage](../../evoria-advanced-lighting-engineering/SKILL.md)

Pour comparer des variantes de station, rejoue une prairie profonde, une pente rocheuse et une rive érodée à taxon et stade constants. Affiche les guides, les points d’appui et les échantillons en erreur pour localiser un défaut.

## Correction et nouveau contrôle

Corrige chaque défaut détecté lors d’une création ou d’un placement. Raccourcis, réenfouis ou recourbe le tronçon en cause, ou ramène son profil à la bonne échelle. Reprends le raccord si le collet paraît cylindrique ou si la racine semble ajoutée. Si les appuis restent incompatibles, ajuste la pose dans la station ou choisis une variante autorisée. Rejoue le contrôle dans les mêmes vues et garde la validation en attente tant qu’un défaut subsiste. En audit, consigne le défaut, sa localisation et le contrôle à rejouer. [Modes de réemploi](workflows/reuse-modes.md) · [Audit](tree-quality-audit.md) · [T18–T20](validation/scenarios.md)

En placement procédural, teste l’enveloppe visible de chaque candidat contre le terrain et les exclusions locales. Si un candidat échoue, applique une adaptation autorisée, essaie une variante approuvée ou cherche une autre pose admissible selon l’ordre déterministe. Signale la lacune si aucun candidat ne satisfait le contrôle, puis vérifie la lecture en contexte des arbres retenus. [Placement](workflows/alpine-placement.md)
