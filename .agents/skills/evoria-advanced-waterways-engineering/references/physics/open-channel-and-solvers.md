# Hydraulique à surface libre et choix de représentation

## Grandeurs et contrôles

| Symbole | SI | Usage |
| --- | --- | --- |
| `Q`, `v̄`, `A`, `T`, `P` | m³/s, m/s, m², m, m | Débit signé, vitesse moyenne normale, section mouillée, largeur de surface et périmètre mouillé. |
| `h`, `z`, `η`, `S` | m, m, m, m/m | Profondeur, altitude de fond, cote d’eau, pente (tan de l’angle si fourni en degrés). |
| `g`, `ρ`, `μ`, `σ`, `p` | m/s², kg/m³, Pa·s, N/m, Pa | Gravité de départ 9,81, propriétés du milieu et pression. Ajouter T en °C et pluie en mm/h avec conversion. |

Une coupe traverse la direction moyenne du courant. `Q = ∫A u·n dA = A v̄`. Pour une section rectangulaire illustrative de 0,60 m × 0,20 m, `A = 0,12 m²` et `v̄ = 1 m/s` donnent `Q = 0,12 m³/s`. À débit conservé, une section de 0,18 m² donne environ 0,67 m/s. Calculer `D = A/T`, `Rh = A/P` et `Fr = |v̄|/√(gD)`. Le premier exemple donne `Fr ≈ 0,71` pour la coupe rectangulaire. En dessous de 1, l’écoulement est subcritique dans ce modèle. En amont et aval d’un éventuel ressaut, comparer sections et conditions aux limites.

- À pression atmosphérique en surface, `p − p_surface ≈ ρgh` en approximation hydrostatique. La charge à surface libre s’écrit `z + h + α v̄²/(2g)` sous hypothèses de section. Les pertes de frottement et de contraction réduisent cette charge en écoulement gravitaire. Documenter `α`, l’aval et les singularités.
- Manning en SI donne `v̄ ≈ Rh^(2/3) √Sf / n` pour écoulement permanent uniforme, `Sf` pente de charge et `n` calibré en s/m^(1/3). Avec `Rh=0,12 m`, `Sf=0,004` et `n=0,035`, l’ordre de grandeur est 0,44 m/s. Les valeurs sont des essais indépendants. Pour un jet idéalisé, `v² = v₀² + 2gΔz`. Une chute de 2 m avec `v₀=1 m/s` atteint environ 6,34 m/s dans ce cas sans interaction.
- `Re = ρUL/μ` aide à choisir une représentation de la turbulence. `We = ρU²L/σ` compare inertie et tension lors de la fragmentation. Déclarer le choix de `U` et `L` (goutte, film ou section). Pour rides micrométriques à millimétriques, distinguer tension, gravité et modes de rendu.
- Les vitesses de phase et de groupe, la vitesse d’une mousse transportée et la vitesse moyenne de section représentent des observables distincts. Enregistrer laquelle alimente chaque système.

[USGS, mesure de débit](../sources.md#usgs) · [HEC-RAS, équations](../sources.md#hec) · [IAPWS](../sources.md#iapws)

## Choisir à partir de l’observable

| Niveau | Méthode | Cas et validité |
| --- | --- | --- |
| Bassin versant | Graphe, bilan, stock et débit à pas dédié | Résurgence, retard de pluie, niveau et exutoire. Suffit pour sélectionner les modules en régime planifié. |
| Chenal | Profils `Q–h`, sections et transport 1D, éventuellement shallow water 1D/2D | Les effets de remous, mouillage/séchage ou propagation justifient un modèle conservatif. Le shallow water moyenne verticalement et suppose une faible profondeur relative. Chute libre, lames superposées et impact exigent une autre représentation locale. |
| Surface | Shader et normales, hauteur déplacée, flowmap, Gerstner ou spectres | L’eau calme utilise des modes sobres. Les rides suivent le vent ou le champ. Les Gerstner sont des ondes paramétriques et les spectres reproduisent des distributions de houle. Conserver un flux indépendant. |
| Domaine 3D local | Mantaflow FLIP/APIC pour référence. SPH ou PBF pour une exigence de couplage ciblée et un backend existant validé. VFX pour la phase dispersée purement visuelle. | Tester une rupture de topologie, un jet, un impact ou un obstacle complexe. FLIP conserve mieux les variations de vitesse qu’un mélange PIC dissipatif mais peut introduire du bruit. APIC transporte une composante affine. SPH approxime les grandeurs par noyau de voisinage. PBF projette les contraintes de densité itérativement et demande un contrôle des pertes d’énergie et collisions. |

Les fluides avancés portent le détail [des solveurs](../../../evoria-advanced-fluid-engineering/references/sph-pbf-flip-mpm.md), [des méthodes GPU](../../../evoria-advanced-fluid-engineering/references/gpu-fluid-simulation.md) et [des échanges](../../../evoria-advanced-fluid-engineering/references/fluid-interactions.md). Le raccord entre niveaux fixe volume ou débit aux frontières, correspondance spatiale, phases et recouvrement contrôlé. Définir un seul auteur de la surface visible par zone.

## Décider du niveau de simulation

- Si l’observable est un niveau, un bilan de bassin ou un hydrogramme, résoudre le stockage et le réseau. Donner les pertes et les apports, distinguer la simulation simplifiée d’une cote animée.
- Si l’observable est une surface libre qui varie dans une section, un coude ou au contact d’un obstacle, partir d’un champ métrique et d’une surface de chenal couplés. Si l’aval, l’inondation ou la propagation nécessitent une réponse, prendre un modèle de quantité de mouvement et conservation, par exemple Saint-Venant 1D/2D via les [fluides avancés](../../../evoria-advanced-fluid-engineering/SKILL.md).
- Si l’air, la fragmentation, le détachement, la fusion, l’impact ou la collision conduisent à un changement de topologie nécessaire, comparer un solveur liquide 3D local dans Blender. FLIP et APIC sont accessibles dans Mantaflow 5.2.1. Tester à domaine, pas, entrée et obstacles comparables. Caler d’abord le flux moyen d’entrée et le volume sur un test court. Relever sensibilité du contact au maillage et nombre de pas, temps et mémoire avant d’augmenter le domaine. Les particules de spray, bulles et écume sont secondaires.
- Un champ ou un calcul de profil peut suffire à l’approche et à la reprise, tandis que le seuil ou le pied de la même chute utilise un domaine local. Associer les vitesses, les cotes, l’arrivée du flux et la réserve de volume à l’interface. Tester ce raccord à matériau neutre. Des motifs procéduraux ou une texture auxiliaire suivent cette base.
- Les zones de simulation Geometry Nodes permettent des évolutions d’état. Qualifier les lois effectivement encodées. Le déplacement d’une surface, un masque d’écume ou l’avancement d’un motif reste visuel lorsque le calcul hydraulique correspondant est absent.

[Contrôles en vue 3D](../validation/viewport.md) · [Blender 5.2 et Geometry Nodes](../sources.md#blender)

## Stabilité et reproductibilité

Pour une grille explicite simple, contrôler `Δt (|u| + √(gh))/Δx` sous la limite du schéma, tenir compte des deux axes en 2D et vérifier le critère réel de l’implémentation. Enregistrer `Δx`, pas, sous-pas, bilan cumulé et politique de mouillage/séchage. Tester `h ≥ 0`, valeurs finies, débit signé, absence de fuite sur limite fermée, sensibilité à demi-pas et à la résolution de grille. Un clamp en dernier recours nécessite un relevé de volume corrigé et un diagnostic. Définir les stocks, sources et puits.

Le pas physique reste indépendant des FPS, de l’interpolation, de la compression de l’horloge astronomique et des time-lapses vidéo. Versionner entrées, algorithme, seed, GPU et résidu admis. Comparer les observables avec des tolérances, en particulier entre matériels. [HEC-RAS, pas de calcul](../sources.md#cfl) · [APIC et PBF](../sources.md#apic) · [Scénarios T01 à T16](../validation/scenarios.md#t01)
