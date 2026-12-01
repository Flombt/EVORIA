# WAT-057 · Grande chute verticale

**Prototype de laboratoire hors V1** · `TALL_VERTICAL_30M_LAB_01` · 1er décembre 2026<br>
Source Blender 5.2.1 LTS. Démonstrateur Windows Unity 6000.2.13f1 et HDRP 17.2.0 dans une copie isolée du projet.

![WAT-057 dans le ravin de laboratoire](../../../../ArtSource/Waterways/WAT-057/Previews/Ravin.png)

## Livrables

| Fichier | Usage |
| --- | --- |
| [Source Blender](../../../../ArtSource/Waterways/WAT-057/WAT-057-Grande-chute-verticale.blend) | Scène d'ouverture sur plateau blanc, caméra trois quarts, scène de ravin séparée, calques de lames et effets éditables. |
| [Plateau blanc](../../../../ArtSource/Waterways/WAT-057/Previews/Plateau.mp4) · [Ravin](../../../../ArtSource/Waterways/WAT-057/Previews/Ravin.mp4) | Deux prises à vitesse réelle, 240 images à 30 i/s, transitoire de 8 s. |
| [Profil et impact animés](Evidence/Profil_Impact.mp4) | Deux vues du même transitoire, avec cotes et horloge communes. |
| [Profil](Evidence/Profil.png) · [Dessus](Evidence/Dessus.png) · [Lèvre](Evidence/Levre.png) · [Impact](Evidence/Impact.png) · [Lointain](Evidence/Lointain.png) | Vues Blender 1920 × 1080. L'étalon est matérialisé par graduations de 1 m et repères 0, 10, 20 et 30 m. |
| [Prefab Unity](../../../../Assets/_Project/Environment/Waterways/Falls/WAT-057/WAT057-Grande-chute.prefab) · [Scène de validation](../../../../Assets/_Project/Environment/Waterways/Falls/WAT-057/Validation/WAT057-Ravin-laboratoire.unity) | Modules de pose, rendus HDRP et scènes de mesure. Le studio, les repères d'échelle et la forêt de contexte restent hors du prefab. |
| [Manifeste](../../../../ArtSource/Waterways/WAT-057/Manifest.json) · [Profil](../../../../ArtSource/Waterways/WAT-057/ModuleProfile.json) · [Paramètres](../../../../ArtSource/Waterways/WAT-057/Design.json) | Périmètre, données SI, chemins, provenance et statuts. |

## Calage et limites en SI

Le pivot est à l'aplomb de la lèvre, sur le plan d'eau de réception. Unity utilise X transversal, Y vertical et +Z aval. Blender utilise X transversal, Z vertical et +Y aval. Poser avec une échelle unitaire et maintenir 30 m à ±0,05 m entre lèvre et plan d'eau.

| Grandeur | Valeur de la démo |
| --- | --- |
| Hauteur libre | 30,00 m, contrôles analytiques à 24, 30 et 36 m |
| Approche | 12 m de longueur utile, 3,80 m de largeur, 3,00 m/s à débit nominal |
| Débit | 7,60 m³/s, impulsion de +14 % pendant 0,65 s à partir de 0,80 s |
| Lèvre | 0,6667 m de lame, nombre de Froude 1,173 |
| Début de fragmentation | À 8 m sous la lèvre sur les bords, puis déchirement et gouttes à partir de 20 m |
| Cœur à l'impact | Centre à 7,4193 m en aval, vitesse totale idéale de 24,45 m/s, épaisseur de calcul de 0,064 m |
| Bassin | Ellipse de demi-axes 11,8 × 10,45 m en surface et 7,2 × 5,8 m au fond, 3,20 m de profondeur et 793,89 m³ au niveau nominal |
| Exutoire | Largeur 6,50 m, seuil à −0,7948 m, charge nominale 0,7948 m |

La largeur de lèvre et sa vitesse donnent une lame initiale suffisamment épaisse pour garder un cœur continu à mi-hauteur. Le régime légèrement supercritique donne une condition de sortie à surface libre. La cuvette place l'impact 2,93 m en amont de son centre pour réserver du volume en aval. Le bilan représente le stockage moyen sous l'impulsion de revue. Les efforts, la cote d'affouillement, la distribution réelle de bulles et la submersion restent à calibrer pour un autre usage.

La paroi est en retrait sous le seuil pour ventiler le rideau. Le plus petit dégagement mesuré vaut 0,515 m sur 18 rayons tracés de 0,8 à 28 m sous la lèvre. Les volumes locaux en mètres sont de 6,2 × 3,8 × 2,4 à la lèvre et 14 × 6,6 × 11 à la réception, exprimés en X/Y/Z Unity. La brume est bornée de −6,60 à 6,60 m en X, de −0,50 à 4,80 m en Y et de 4,90 à 13,60 m en Z. Les cartes s'atténuent et se réduisent près des bords. Examiner les parois proches de Z = 4,90 m, les premières roches qui pénètrent la boîte et le trajet caméra au ras du bassin. Vent de base (0,80, 0, 0,25) m/s et stress (2,30, 0, 0,58) m/s. [Dégagement mesuré](Evidence/Ventilation.csv)

### Comparaison des domaines et animation

| Zone | Calcul et contrôle | Représentation |
| --- | --- | --- |
| Lèvre | Saint-Venant sur 3 m, 48 et 96 cellules, sortie ouverte, CFL 0,4. Pics de 8,476 et 8,497 m³/s. | Profil d'approche, section éditable et rideau jointif à la cote 30 m. |
| Chute libre | Noyau balistique et deux sensibilités à la traînée après fragmentation. À 30 m, 2,473 s pour le cœur, 2,568 s pour un filament déstabilisé à 8 m et 2,527 s pour une goutte tardive à 20 m. | Lame épaissie par sections, bords déchirés, clés de forme, stries advectées et projections. |
| Réception | Réservoir conservatif comparé à 30, 60 et 120 Hz. Crête du niveau moyen à +0,883 mm à 120 Hz. Résidu de bilan absolu inférieur à 1,5 × 10⁻¹² m³. | Une seule surface d'eau avec écume advectée. Éclaboussures et brume bornées commandées par l'arrivée de l'impulsion. |

La chaîne reproduit un délai et un bilan hydrauliques locaux. La déchirure et l'activation d'air sont des choix d'apparence éclairés par les mesures publiées à plus petite échelle. Blender emploie Geometry Nodes et un volume de réception borné. Dans Unity, les effets passent par un shader HDRP et deux lots de cartes dynamiques. Aucun cache, VFX Graph, domaine FLIP ni volume météo étendu ne sont nécessaires à cette variante. [Relevé des calculs](Evidence/Hydraulique.json) · [Données de sensibilité](Evidence/Retard_hauteur.csv) · [Références et droits](../../../../ArtSource/Waterways/WAT-057/References/README.md)

### Ports et pose

| Port | Position Unity en m | Normale sortante | Largeur | Niveau / fond | Flux nominal sortant |
| --- | --- | --- | --- | --- | --- |
| `IN`, `WAT057_LAB_CREST` | (0, 30, −12) | −Z | 3,80 m | 30,00 / 29,3333 m | −7,60 m³/s |
| `OUT`, `WAT057_LAB_TAIL` | (0, 0, 23) | +Z | 6,50 m | 0,00 / −0,7948 m | +7,60 m³/s |

`PORT_Lip` et `PORT_Impact` guident l'alignement interne. La feuille d'approche se termine sur le premier bord de la lame. Le bassin et la sortie se rejoignent sur un bord de 6,50 m. Les solides du prefab portent les colliders de la paroi, des rives et du fond. Les profils d'approche et aval sont contrôlés aux limites de cette scène. GEO-141, WAT-062, WAT-048 et WAT-122 sont `Planned`. La paroi, la cuvette, les arbres et les effets employés dans les essais ont été générés pour ce lot. [Géométrie et sections](Evidence/Geometrie_Blender.json)

### Matrice de LOD

La distance est prise par rapport à la trajectoire à la hauteur de la caméra. Chaque instance active au plus une lame. L'atténuation du détail commence avant les changements de maillage. Le vent, le délai de la mousse et le mouvement longitudinal continuent avec la même horloge. Les cartes de brume diminuent à l'approche de la limite de visibilité.

| LOD | Distance en m | Atténuation en m | Colonnes × sections | Triangles de lame | Éclaboussures / brume max. |
| --- | --- | --- | --- | --- | --- |
| L0 | 0–44 | 34–44 | 56 × 94 | 21 352 | 240 / 12 |
| L1 | 44–100 | 86–100 | 32 × 56 | 7 476 | 80 / 6 |
| L2 | 100–180 | 160–180 | 20 × 48 | 4 112 | 0 / 2 |

Au-delà de 180 m le rendu de l'eau est coupé dans le laboratoire. Mesure sur 121 coupes. L'écart maximal des bords à L0 vaut 0,148 m pour L1 et 0,122 m pour L2 pour une tolérance de 0,24 m. L2 utilise la lame opaque en exploitation normale. [Coupes de silhouette](Evidence/Silhouettes_lame.csv)

## Acceptation

### T21 · Raccord amont et bassin aval

**Pass dans la démo.** La largeur d'approche mesurée dans le FBX est de 3,800 m, égale à la section à la lèvre. L'écart axial au raccord est nul à la précision du mesh. Le dernier bord du bassin et le premier bord de la sortie ont 6,500 m de largeur. Le bilan du bassin est conservatif et la pleine eau nominale est à Y = 0. Le profil animé cadre l'impact et l'exutoire en régime établi, tandis que le CSV suit l'évolution du débit aval moyen. [Profil animé et impact](Evidence/Profil_Impact.mp4) · [Bilan du bassin](Evidence/Bassin_120Hz.csv) · [Validation de la géométrie](Evidence/Geometrie_Blender.json)

### T36 · Fragmentation, impact et écume

**Pass dans la démo.** L'impulsion de débit commence à 0,800 s à la lèvre. Son front calculé atteint la réception à 3,273 s. Le relevé du moteur à 120 Hz donne 2,467 s de délai entre les deux signaux, à 6,4 ms du calcul pour une tolérance de 35 ms. L'écume, la brume et les projections suivent ce même délai. Les branches avec traînée illustrent une dispersion de 0,054 à 0,095 s autour du cœur. [Montage](Evidence/Profil_Impact.mp4) · [Images de côté](Evidence/Profil_Phases.png) · [Courbes de délai](Evidence/Delais_impact.png) · [Signal Unity](Evidence/Synchronisation.csv)

### T56 · Lecture de cache

`NotTested`, non applicable à ce backend. Les lames FBX et les cartes calculées à l'exécution suffisent à la démo, avec le profil de coût retenu à T61.

### T61 · Transparence, brume et transitions

**Pass dans la livraison de laboratoire.** Une instance proche et trois instances lointaines à 7,60 m³/s par chute. Sur quatre séries, les écarts GPU p95 les plus élevés sont de +0,52 ms en proche et +0,58 ms pour trois chutes lointaines. Le contrôle vérifie aussi le propriétaire unique de la lame et le confinement du panache. Une série du montage initial a dépassé le budget lointain avec +1,64 ms. La scène livrée référence directement les maillages importés du ravin, ce qui retire huit copies générées. Les mesures finales ont été rejouées sur cette scène. [Mesures et verdict](PERFORMANCE.md) · [Mesures du montage initial](Evidence/Trames_avant_reprise.csv)

### T62 · Rendu du ravin forestier

**Pass dans le ravin de laboratoire.** Deux caméras et quatre couches indépendantes. Le profil de contexte associe la lame, le relief, les conifères du laboratoire, trois voiles météo locaux et deux lumières. La vallée de production et le profil HDRP 17.6 restent à qualifier. [Mesures et verdict](PERFORMANCE.md)

## Reproduction

1. Recalculer les profils et les courbes avec [wat057_hydraulics.py](../../../../Tools/Blender/Waterways/wat057_hydraulics.py), Python et Matplotlib.
2. Construire la source avec Blender en arrière-plan et [produce_wat057.py](../../../../Tools/Blender/Waterways/produce_wat057.py). Rouvrir le fichier livré avec [render_wat057.py](../../../../Tools/Blender/Waterways/render_wat057.py), mode `audit` ou `still`. Le contrôle vérifie la scène d'ouverture, les unités, les quatre repères, les clés de forme, les LOD et la présence d'éventuelles dépendances.
3. Ouvrir la scène de validation dans Unity. Le menu `EVORIA/Waterways/Reconstruire le laboratoire WAT-057` reconstruit le prefab et la scène sur place. Pour le Player de mesure, lancer la méthode d'éditeur `Evoria.Waterways.Wat057.Editor.Wat057Laboratory.BuildPlayer` dans une copie avec `-wat057Player <exe>`, puis lancer l'exécutable avec `-force-d3d12 -wat057Evidence <dossier>`.
4. Pour mesurer la file graphique hors écran, compiler en x64 [l'adaptateur de dates D3D12](../../../../Tools/Performance/Wat057GpuTimestamps.cpp) avec MSVC et les en-têtes `Editor/Data/PluginAPI` de Unity. Placer `Wat057Timestamps.dll` dans `Assets/Plugins/x86_64` de la copie avant le build. Le prefab fonctionne indépendamment de ce module de mesure. Le script [summarize_wat057.py](../../../../Tools/Performance/summarize_wat057.py) met en forme les trames et leurs statuts.

Statut du lot `Prototype` pour ce calage et ce laboratoire. Un autre débit, une autre hauteur, un autre support ou un nouveau budget GPU demandent un contrôle de leurs raccords et de leurs effets. [Registre](../../../ASSET_REGISTER.md) · [Statuts détaillés](Evidence/Statuts.json)
