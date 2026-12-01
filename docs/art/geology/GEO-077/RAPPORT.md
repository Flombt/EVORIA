# GEO-077 · Petit galet siliceux

**Rapport de production et de validation du 1ᵉʳ décembre 2026**<br>
**Statut du catalogue** `VisualReview`

Trois silhouettes en quartz laiteux GEO-051 et un banc de 0,62 × 0,42 m ont été réalisés pour un dépôt siliceux de laboratoire. Le choix de quartz de filon est une hypothèse artistique pour un banc de type `valley-granitic`. Le profil garde GEO-001 comme alternative si l’échantillon local présente une texture polyminérale.

## Échelle et provenance

| Variante | a × b × c (mm) | b / a | c / b | Lecture |
|---|---:|---:|---:|---|
| Subarrondi avec pan | 38 × 25 × 17 | 0,66 | 0,68 | Bombement dissymétrique, pan irrégulier, court reste de cassure, creux peu profonds |
| Trapu usé | 34 × 28 × 21 | 0,82 | 0,75 | Silhouette plus compacte, talon plus large |
| Quartzifère | 41 × 26 × 17 | 0,63 | 0,65 | Silhouette oblongue, domaines plus laiteux |

Les cotes sont des choix de production mesurés entre les extrémités selon les axes orthogonaux des maillages réimportés. Blender utilise X / Y / Z pour a / b / c. Unity utilise X / Z / Y. Wentworth classe ces témoins dans les galets de 4 à moins de 64 mm. Le banc d’essai utilise la sous-classe de 16 à moins de 32 mm selon b. [USGS, classification Wentworth](https://pubs.usgs.gov/of/1995/0305/report.pdf#page=30) · [USGS, méthode des axes](https://pubs.usgs.gov/publication/sir20255083/full)

Carbis Bay documente la forme d’un claste de plage. La notice situe le claste à Carbis Bay. Le parent GEO-051 et la provenance fluviale restent à établir sur un autre témoin. Le contraste avec GEO-083 repose sur le parent carbonaté et ses creux de dissolution possibles, comparés ici à un parent siliceux trouble et à des creux d’usure localisés. Le diagnostic s’appuie sur la composition et les formes d’usure. Les médias consultés servent à l’observation. Les maillages, cartes et bakes sont des créations EVORIA. [Open University, Carbis Bay Pebble](https://www.virtualmicroscope.org/content/carbis-bay-pebble) · [Smithsonian NMNH, All Sorts of Quartz](https://naturalhistory.si.edu/education/teaching-resources/featured-collections/all-sorts-of-quartz)

## Source et import

- [Blender 5.2.1 LTS](../../../../ArtSource/Geology/GEO-077/GEO077_SmallSiliceousPebble.blend) contient deux scènes et trois sculptures de 5 570 sommets. Les collections séparent sculptures, exports, banc et studio. Les sept images utilisées par les matériaux sont incorporées. [Profil](../../../../ArtSource/Geology/GEO-077/AssetProfile.json) · [Planche blanche](GEO077_Studio.png)
- Les deux FBX ont été rouverts dans Blender et importés dans Unity. Le FBX de clastes contient trois meshes de 440 triangles. Celui du banc contient le lit et trois agrégats. Les pivots, UV et tangentes passent l’audit d’import. Le témoin asymétrique de 1 m a suivi le même preset et reste hors des deux FBX de jeu. [Inventaire Blender](../../../../ArtSource/Geology/GEO-077/ExportInventory.json) · [Inventaire Unity et GUID](UnityInventory.json)
- Le prefab `P_GEO077_BankPatch` porte quatre renderers au LOD0, dont le lit, et un renderer au LOD1. Il totalise 64 768 triangles au LOD0 et 1 408 au LOD1. Il utilise cinq matériaux HDRP/Lit et zéro collider. La scène de laboratoire fournit un collider pour le lit et un pour l’aire de test. [Prefab](../../../../Assets/_Project/Environment/Geology/RiverStones/GEO077/P_GEO077_BankPatch.prefab) · [Manifeste](../../../../ArtSource/Geology/GEO-077/AssetManifest.json)
- Les cartes maîtres incluent couleur intrinsèque sRGB, normale tangentielle +Y, roughness, AO et hauteur 16 bits. Le bake de couleur échantillonne une matière 3D sans contribution d’éclairage. Les îlots séparent le dessus et le dessous. Le Player utilise des textures à 512 px avec mipmaps, BC7 pour la couleur et le masque, BC5 pour les normales. Le masque HDRP est linéaire et encode métallique à 0, AO, détail à 0 et smoothness. Le mouillage réduit la teinte et la roughness, avec un Coat à 0. [Cartes maîtres](../../../../ArtSource/Geology/GEO-077/Bakes/) · [Cartes Unity](../../../../Assets/_Project/Environment/Geology/RiverStones/GEO077/Textures/) · [Unity, encodage HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Mask-Map-and-Detail-Map.html)
- Le rebuild isolé a reproduit à l’identique les 19 cartes et relevés comparés. L’audit du prefab exclut les éléments de studio. Git attribue LFS aux binaires livrés.

## Placement et fournisseurs

Le PNG RGBA de laboratoire fournit courant normalisé en R, dépôt en G, humidité en B et masque d’implantation en A. Un candidat est accepté selon `A × G^1,32 × (1 − 0,73 × R)`. Au sol, le pan suit la pente locale et une partie de chaque galet s’enfonce dans la matrice. Le lot emploie trois états d’humidité (68 secs, 22 intermédiaires, 54 mouillés). La projection du maillage couvre 28,1 % du coupon et ménage des plages de matrice entre les groupes. [Profil de carte](../../../../ArtSource/Geology/GEO-077/LaboratoryMapProfile.json) · [Carte injectée](../../../../ArtSource/Geology/GEO-077/LaboratoryFields.png) · [Placement](../../../../ArtSource/Geology/GEO-077/PatchPlacement.json)

Le changement de LOD utilise une borne de projection de b pour le plus grand galet du patch, à partir de la profondeur du bord proche et de la hauteur utile de la caméra. Le LOD1 projette les triangles et leurs UV dans la carte de relief, à laquelle le shader applique l’éclairage. La valeur de repli du `LODGroup` dans l’éditeur est 0,118618 pour la bascule au relief.

## RG-08 · Grain et mouillage

**Réussi en essai GEO-077.** La comparaison fixe le cadrage, l’exposition et le fond entre états d’humidité, puis déplace la clé pour la lumière rasante. Dans la zone centrale du galet Blender, la luma médiane passe de 170 à 153/255 en diffus et de 130 à 117/255 en rasant. Aucun canal de la zone mesurée n’atteint 255. Le relief et la patine restent lisibles. Le Player à 12,5 EV confirme l’écart entre sec et humide au cadre commun. [Sec diffus Player](Player/RG08_Diffuse_Dry.png) · [Humide diffus Player](Player/RG08_Diffuse_Wet.png) · [Sec rasant Player](Player/RG08_Raking_Dry.png) · [Humide rasant Player](Player/RG08_Raking_Wet.png)

GEO-084 était prévu au catalogue et sa comparaison est à exécuter quand il sera disponible.

Le studio applique LGT-035 et LGT-036. Sortie 1 400 × 950, projection orthographique de 68 mm pour le cadre commun, exposition 0 EV, transformation Standard. La clé diffuse est de 0,235 W et le remplissage de 0,068 W. La clé rasante est de 0,093 W. [Sec diffus](Studio/01_Studio_Dry.png) · [Humide diffus](Studio/11_Diffuse_Wet.png) · [Sec rasant](Studio/12_Raking_Dry.png) · [Humide rasant](Studio/13_Raking_Wet.png) · [Cadrages](Studio/StudioCameras.json)

## RG-11 · Échelle et axe intermédiaire

**Réussi en essai GEO-077.** L’import Unity relève b = 25,00 mm sur la référence et confirme les deux autres axes. Le témoin asymétrique importé mesure 1 000 × 170 × 310 mm selon X / Y / Z. Le banc contient 144 galets dont b va de 17,50 à 29,04 mm, avec une médiane à 21,15 mm. Distribution par classes de b en mm de 16 à <20 (50), de 20 à <24 (74), de 24 à <28 (17) et de 28 à <32 (3). Le plan au mètre et la macro au réglet utilisent le galet de ce dossier. GEO-091/092 et GEO-063 restent les comparateurs du scénario complet. [Plan au mètre](Player/RG11_Meter.png) · [Macro](Player/RG11_Macro.png) · [Projection a/b](Studio/02_Profile_Top.png) · [Projection a/c](Studio/03_Profile_Front.png)

## RG-13 · Appuis et interstices

**Réussi en essai GEO-077.** La coupe croise 17 contours du maillage exporté et montre la pénétration des pans dans le lit. Certains flancs coupés ont leur appui hors de la coupe. Le contrôle 3D compare tous les sommets des clastes au lit triangulé. Les 144 galets présentent une pénétration maximale locale de 1,70 à 4,42 mm et au moins 72 sommets sous le lit. Le test d’écart horizontal sur enveloppes séparées conserve au moins 0,65 mm entre candidats voisins. La vue rasante permet de suivre le contact et les vides. GEO-089 et GEO-090 restent à comparer lorsqu’ils seront produits. [Coupe](RG13_SupportSection.png) · [Vue rasante Player](Player/RG13_Contact.png)

## RG-24 · Lit sous eau claire

**Réussi sur le dispositif HDRP de laboratoire.** Le cadre plongeant est conservé pendant les prises du lit sans eau et aux niveaux injectés de +11 et +29 mm par rapport au plan local. Une vue de rive complète le passage. Le reflet se déplace avec la vue, les galets restent reconnaissables et les caustiques sont désactivées. Le matériau des galets conserve la même humidité dans les trois prises pour isoler l’effet de l’eau. La scène emploie `WaterSurface` HDRP de type Pool sur quad, avec 13 m d’absorption et une distance maximale de réfraction de 0,20 m. GEO-090 et GEO-086 restent les comparateurs du scénario complet. [Lit](Player/RG24_Bed.png) · [Niveau +11 mm](Player/RG24_Water_11mm.png) · [Niveau +29 mm](Player/RG24_Water_29mm.png) · [Vue de rive](Player/RG24_Water_BankAngle.png)

## Traversée du seuil de LOD

La dernière image 3D et la première en relief à 1 080 px de haut sont observées à 6,03 et 5,92 px pour la borne de b, à 4,85 et 4,94 m du centre. À 720 px, le même passage survient entre 6,07 et 5,92 px, à 3,29 et 3,37 m. La texture maintient la forme générale du banc et ses zones de densité quand le contour individuel se perd. [Trajet](Player/LodWalk.csv) · [Géométrie](Player/LOD_Geometry_LastFrame.png) · [Relief](Player/LOD_Relief_FirstFrame.png)

## Benchmark Standalone Windows

Build Development Unity 6000.2.13f1, HDRP 17.2.0, Direct3D 12, qualité Ultra, RTX 5070 Ti Laptop 12 Go avec pilote 621.24, Core Ultra 7 255HX et 32 Go. Le rendu hors écran sort à 2 560 × 1 440 avec la même résolution interne, SMAA, 12,5 EV fixes, sans upscaling ni VSync. Le trajet aller-retour sur une aire de 30 × 30 m va de z = −0,68 à −8,50 m, à 1,65 m de haut et 90° horizontaux. Les sept emplacements de la matrice restent identiques. Chaque cas comporte trois passages de 180 images après 90 images de chauffe par passage. [Configuration lue dans le Player](Player/LaboratoryRun.txt)

| Cas | Trame p50 / p95 (ms) | CPU principal p50 (ms) | Soumission p50 (ms) | Rendu + attente GPU p50 / p95 (ms) | Draws / SetPass p50 | Triangles dessinés p50 / p95 | Textures / meshes (Mio) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Matrice seule | 8,87 / 11,13 | 8,86 | 1,95 | 7,61 / 9,63 | 32 / 20 | 19 752 / 19 752 | 1,13 / 0,03 |
| 1 patch, 144 galets | 9,37 / 12,86 | 9,35 | 2,13 | 8,00 / 11,08 | 51 / 27 | 336 556 / 399 916 | 3,38 / 1,47 |
| 7 patches, 1 008 galets | 8,89 / 12,05 | 8,87 | 2,05 | 7,56 / 10,28 | 126 / 27 | 1 920 556 / 2 680 876 | 3,38 / 1,47 |

Les comptes de rendu incluent les passes HDRP et les ombres. Les empreintes textures et meshes dédupliquent les ressources référencées par les renderers actifs du dispositif. Les patches partagent les mêmes cartes et les mêmes meshes. Le SRP Batcher est actif et le GPU Resident Drawer est désactivé dans le profil lu. Le Frame Debugger de la copie en batch n’a capturé aucun événement. L’attribution des draws aux passes reste à confirmer.

Le p95 atteint 12,86 ms au maximum sur ces cas. La synchro de lecture GPU et la variabilité des passages font partie des temps mesurés. Les compteurs de temps GPU isolé et de thread de rendu renvoient zéro en mode Split Jobs et lors du contrôle Direct. Ces deux métriques restent à relever avec une capture GPU dédiée. [Échantillons Split Jobs](Player/FrameSamples.csv) · [Contrôle Direct](Player/FrameSamples_GfxDirect.csv) · [Documentation Unity sur le profilage GPU](https://docs.unity3d.com/6000.2/Documentation/Manual/ProfilerGPU.html)

## Décision et champs à vérifier

Le lot est en revue visuelle. Le témoin fluvial local reste à qualifier avec deux projections au réglet, l’axe b, le relevé de tailles du banc, une identification pétrographique et une palette sèche/humide calibrée. La densité et la porosité du matériau sont à relever si un système les consomme. Le terrain cible doit fournir les hauteurs, normales, exclusions et tags du lit. Les fluides doivent fournir le vecteur courant, le dépôt, le niveau et la profondeur au datum du bassin. La météo doit fournir wetness, rétention et cadence de séchage. Le coupon emploie ses données injectées et sa matrice locale.

Le projet de travail `D:/EVORIA` était à la base `5bddc72` avec modifications locales. Son `ProjectVersion.txt` fixe Unity `6000.2.13f1`, son verrou indique HDRP `17.2.0` et le manifeste demande `17.6.0`. La validation a utilisé une copie isolée ramenée à HDRP `17.2.0` avec le réglage Water activé pour l’essai. L’implantation dans la vallée et la chaîne HDRP 17.6 restent à qualifier.

## Reproduction

- Lancer Blender 5.2.1 LTS en tâche de fond sur `Tools/Blender/Geology/build_geo077.py` en passant le chemin de la copie de staging après `--` et `--render` pour les prises studio. Préparer `ArtSource/Geology/GEO-077/AssetProfile.json` et `ProductionSettings.json` dans la copie. Le script de planche `make_geo077_proofs.py` assemble les vues et la coupe.
- Dans la copie Unity `6000.2.13f1` avec HDRP 17.2 et le support Water activé, lancer `-executeMethod Evoria.Geology.Editor.Geo077LaboratoryBuilder.Create -geo077-inventory <fichier>`. L’option `-geo077-refresh-scene yes` régénère explicitement la scène d’essai. Le builder préserve les GUID par réimport.
- Compiler la scène avec `-executeMethod Evoria.Geology.Editor.Geo077LaboratoryBuilder.Build -geo077-player <chemin.exe>`. Lancer le Player avec `-force-d3d12 -geo077-run -geo077-output <dossier>`. Les captures et mesures proviennent des requêtes caméra HDRP en Standalone.
