# GEO-081 · Galet à bande de quartz

**Rapport de production et de validation du 1ᵉʳ décembre 2026**<br>
**Statut du catalogue** `VisualReview`

Trois variantes ont été réalisées pour un banc siliceux à apport de filons. La référence associe le remplissage de quartz GEO-059 à un granite à grain moyen de type GEO-001. Son volume roulé reprend le principe de l’ovoïde GEO-079. Le profil garde GEO-037 comme parent possible si la foliation du témoin fluvial l’atteste.

## Échelle et provenance

| Variante | a × b × c réimportés (mm) | Ouverture normale du filon principal dans les coupes numériques (mm) | Contrôle |
|---|---:|---:|---|
| Oblique traversante | 81 × 50 × 36 | 3,17–5,23 | Nappe courbe dissymétrique, sorties sur les deux flancs et sous le pan |
| Bifurcation courte | 77 × 52 × 33 | 3,17–5,50 | Apophyse raccordée à la nappe et affinée à sa terminaison |
| Largeur variable | 85 × 47 × 34 | 2,91–5,64 | Pincement et renflement du filon principal |

Les mesures utilisent X / Y / Z dans Blender et X / Z / Y dans Unity pour a / b / c. Les trois formes appartiennent à la sous-classe Wentworth 32 à <64 mm selon b. Les ouvertures numériques sont relevées entre les deux parois de la nappe et corrigées par sa normale locale. Les 268 coupes ponctuelles documentent les trois variantes. Le profil de la petite branche a sa propre épaisseur décroissante. [Profil](../../../../ArtSource/Geology/GEO-081/AssetProfile.json) · [Relevé de la nappe](../../../../ArtSource/Geology/GEO-081/VeinAudit.json) · [USGS, mesure des axes des clastes](https://pubs.usgs.gov/publication/sir20255083/full)

S339 16 a servi de référence pétrographique pour l’association quartz–feldspaths–biotite. Carbis Bay a fourni un analogue de forme de claste de plage. Les ressources sur les discontinuités et le quartz renseignent le remplissage et l’optique minérale. Les cartes et la géométrie livrées sont des créations EVORIA. [Open University, S339 16 Granite](https://www.virtualmicroscope.org/content/s339-16-granite) · [Open University, Carbis Bay Pebble](https://www.virtualmicroscope.org/content/carbis-bay-pebble) · [BGS, discontinuités et remplissages](https://www.bgs.ac.uk/download/bgs-rock-classification-scheme-discontinuities/) · [Handbook of Mineralogy, quartz](https://www.handbookofmineralogy.org/pdfs/quartz.pdf)

## Source Blender et export Unity

- Le [fichier Blender éditable](../../../../ArtSource/Geology/GEO-081/GEO081_QuartzVeinedPebble.blend) contient trois sculptures de 6 970 sommets, les nappes fermées éditables, leurs intersections booléennes avec les galets, les sections, trois meshes de jeu par variante et le studio. Les neuf images utilisées par les matériaux et sections sont incorporées. Le différentiel d’abrasion reste à mesurer sur un témoin physique. La silhouette d’essai roule en continu sur l’interface quartz–granite.
- L’atlas 2K échantillonne les mêmes positions métriques que la nappe et les sections. Les grains de l’hôte utilisent une maille spatiale de 3,26 mm déformée localement. Le bake conserve leurs dimensions sur le dessus, les côtés et le dessous. Le quartz massif combine des domaines laiteux et des inclusions discrètes. Couleur intrinsèque, normale tangentielle +Y, hauteur 16 bits, roughness, AO et masque de phase sont disponibles en maîtres. Le passage hôte–filon est filtré selon l’emprise du texel, avec une largeur minimale de 0,18 mm. [Bakes maîtres](../../../../ArtSource/Geology/GEO-081/Bakes/)
- Le [FBX](../../../../Assets/_Project/Environment/Geology/RiverStones/GEO081/Models/SM_GEO081_QuartzVeinedPebbles.fbx) contient exactement les neuf meshes de jeu. Les trois variantes importent trois LOD de 1 368, 400 et 168 triangles au même pivot, avec UV, tangentes et bornes concordantes. Le contrôle asymétrique Unity donne 1 000 × 170 × 310 mm selon X / Y / Z. Les GUID ont tenu après réimport. [Inventaire Blender](../../../../ArtSource/Geology/GEO-081/ExportInventory.json) · [Inventaire Unity](UnityInventory.json)
- Les trois prefabs utilisent un slot HDRP/Lit et zéro collider individuel. Ils partagent l’atlas à 1 024 px et les mipmaps filtrés en boîte, BC7 pour la couleur et le masque et BC5 pour les normales. La Mask Map linéaire porte R = 0 métallique, G = AO, B = 0 détail et A = smoothness. Le matériau humide conserve l’atlas et applique un facteur de teinte linéaire de 0,764 et un remappage de smoothness borné. Le Coat vaut zéro. [Manifeste](../../../../ArtSource/Geology/GEO-081/AssetManifest.json) · [Cartes HDRP 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Mask-Map-and-Detail-Map.html)
- La régénération de contrôle a reproduit à l’identique les 18 cartes, vues de coupe et inventaires comparés. Les binaires relèvent des attributs Git LFS du dépôt.

## RG-03 · Continuité du filon

**Réussi sur GEO-081.** Les huit azimuts distants de 45°, les profils et le dessous montrent le filon qui se poursuit sur le pourtour. Les coupes à z = 16 mm et y = 0 mm révèlent la nappe à l’intérieur. Le comparateur avant abrasion isole le principe GEO-059 à partir du même champ géométrique. Les cotes de bloc et les spécimens des scénarios GEO-059 et GEO-071 restent à qualifier. L’audit échantillonne 1 440 points sur le raccord UV de chaque forme. L’accord de la classe quartz/encaissant atteint 99,93 % au minimum, et l’écart p95 au cœur du filon se situe à la précision numérique. [Tour complet et comparaison](RG03_Continuite.png) · [Dessous](Studio/05_Support.png)

## RG-07 · Roche claire et reflets

**Réussi sur le quartz GEO-081.** Le plateau blanc mat produit une ombre de contact réelle. Les quatre vues sèches et humides utilisent un cadre orthographique commun de 136 mm, 1 500 × 1 000 px et une exposition fixe de 0 EV. La clé diffuse de 1,03 W et le remplissage de 0,328 W cèdent à la clé rasante de 0,493 W lors de la comparaison. L’ellipse centrale de 121 347 pixels indique zéro canal écrêté à 255. En diffus, le p95 de luma sRGB vaut 222,63/255 à sec et 198,92/255 à l’état humide. Le Player montre aussi le contraste à exposition fixe de 12,5 EV. [Planche blanche](GEO081_Studio.png) · [Photométrie](Studio/Photometry.json) · [Sec diffus Player](Player/Player_Diffuse_Dry.png) · [Humide diffus Player](Player/Player_Diffuse_Wet.png) · [Humide rasant Player](Player/Player_Raking_Wet.png)

## RG-13 · Appuis sur le banc

**Réussi sur le coupon GEO-081.** Trois galets veinés ponctuent 127 galets simples sur 0,62 × 0,42 m, soit 2,31 % du lot visible en géométrie proche. Les trois sièges dégagent 17 petits clastes complets du banc GEO-077 dans cette scène d’essai. Les normales proviennent du lit existant. L’intersection mesurée atteint 4,08 à 4,95 mm de profondeur par galet et le contrôle trouve de 212 à 227 sommets sous le lit. Les enveloppes horizontales gardent 3,21 à 3,97 mm aux voisins simples. Les sections et le plan rasant montrent les appuis et les interstices. [Coupe d’appui](RG13_SectionsAppui.png) · [Rasant](Player/RG13_Supported_Raking.png) · [Dessus](Player/RG13_Bank_Above.png) · [Profil du banc](../../../../ArtSource/Geology/GEO-081/LaboratoryMapProfile.json)

## RG-24 · Lit sous eau claire

**Réussi au laboratoire.** Le plan commun compare le lit à l’air et à +30 mm d’eau au datum local, puis une prise rasante depuis la rive. Le filon et les formes émergentes restent lisibles. Le volume HDRP de type Pool fournit la réfraction, avec une portée maximale de 0,20 m et une distance d’absorption de 13 m. Les caustiques sont désactivées et le matériau est identique entre les prises du banc. [Lit à l’air](Player/RG24_Bed_Air.png) · [Lit immergé](Player/RG24_Bed_Water.png) · [Rive](Player/RG24_Water_Bank_Angle.png)

## RG-25 · Ligne d’immersion

**Réussi au laboratoire.** La même caméra et les mêmes textures suivent le niveau +10, +30 puis +10 mm sur la référence seule, placée au datum et haute de 36 mm. La ligne optique se déplace sur la bande au niveau haut. Après retrait de l’eau, une wetness résiduelle de 0,55 est injectée pour contrôler la teinte émergée. Le niveau et la rétention du bassin restent à mesurer avant raccord avec les fournisseurs. [Niveau bas](Player/RG25_Low_10mm.png) · [Niveau haut](Player/RG25_High_30mm.png) · [Retour bas](Player/RG25_Return_10mm.png) · [Émersion](Player/RG25_Exposed_Residual.png)

## RG-35 · Lecture du filon aux LOD

Les seuils natifs du `LODGroup` sont 0,075, 0,028 et 0,004, avec fondu spatial. À 1 080 px de haut, ils représentent approximativement 81, 30 et 4 px pour le groupe. Les 255 poses aller-retour sur trois angles suivent des distances de 0,22 à 23 m et un FOV horizontal de 90°. Les compteurs de triangles du rendu diminuent aux changements de maillage. Après la sortie du dernier LOD, les trois angles convergent à 92 triangles pour le dispositif de test. À 2,15 m, la largeur nominale de 4,2 mm correspond à 1,88 px. Les trois rendus forcés de comparaison au même cadre montrent encore le corps clair, filtré par les mips. [Filon aux trois LOD](RG35_FilonLOD.png) · [Relevé des trajets](Player/LodWalk.csv)

## Benchmark Standalone Windows QHD

Player Development Unity 6000.2.13f1, HDRP 17.2.0, Direct3D 12 Split Jobs, qualité Ultra, RTX 5070 Ti Laptop 12 Go, Core Ultra 7 255HX et 32 Go. Format interne et sortie identiques à 2 560 × 1 440 px, SMAA, 12,5 EV, sans upscaling ni VSync. Le trajet aller-retour va de z = −0,8 à −9 m depuis 1,65 m de haut et 90° horizontaux dans une parcelle de laboratoire de 30 × 30 m. Le banc de galets simples sert dans les trois cas. Les populations GEO-081 sont ajoutées par groupes de 0, 10 et 100. Chaque cas comporte trois passages de 150 images après 75 images de chauffe, avec rotation de l’ordre des cas. [Configuration lue dans le Player](Player/LaboratoryRun.txt)

| GEO-081 | Trame p50 / p95 (ms) | CPU principal p50 (ms) | Soumission p50 (ms) | Rendu avec attente GPU p50 / p95 (ms) | Draws / SetPass p50 | Triangles dessinés p50 / p95 |
|---|---:|---:|---:|---:|---:|---:|
| 0, référence | 4,68 / 5,28 | 4,67 | 0,82 | 4,16 / 4,63 | 39 / 27 | 282 260 / 338 140 |
| 10 | 4,67 / 5,18 | 4,67 | 0,85 | 4,15 / 4,59 | 88 / 28 | 290 660 / 358 376 |
| 100 | 4,77 / 5,35 | 4,75 | 0,89 | 4,23 / 4,71 | 537 / 32 | 366 259 / 437 116 |

Les compteurs comprennent les passes HDRP et les ombres. Les groupes de 10 et 100 références partagent 4,13 Mio de textures et 0,21 Mio de meshes GEO-081, selon la taille de mémoire des ressources uniques référencées. Le SRP Batcher est actif. Le Frame Debugger lancé dans la copie en batch a renvoyé zéro événement. La répartition des draws par passe reste à mesurer.

Le délai de lecture GPU est compris dans la colonne de rendu avec attente. Les compteurs de temps GPU isolé et de thread de rendu sont à zéro dans cette configuration de mesure. Le p95 de 5,35 ms à 100 galets s’applique à cette parcelle et à ce trajet. [1 350 trames brutes](Player/FrameSamples.csv) · [Trace Frame Debugger](Player/FrameDebugger.txt)

## Décision et champs à vérifier

**VisualReview.** Le témoin fluvial local doit documenter les cotes a/b/c, l’ouverture normale et la continuité du filon sur plusieurs faces ou par une tranche non destructive. La coupe doit qualifier le parent granite ou gneiss, le différentiel de hauteur quartz–encaissant et le contraste sec/humide au réglet. Sur le bassin, contrôler les zones à filons, leur alimentation du lit, la part locale de clastes veinés, le niveau et la profondeur, ainsi que l’humidité résiduelle en rive.

Le projet de travail est basé sur `5bddc72` avec modifications locales. Son fichier de version indique Unity 6000.2.13f1, le verrou HDRP 17.2.0 et le manifeste une demande de HDRP 17.6.0. Les essais ont été exécutés dans la copie isolée HDRP 17.2.0, avec Water activé pour la scène de laboratoire. L’intégration au bassin réel et la chaîne 17.6 restent à qualifier.

## Reproduction

- Lancer Blender 5.2.1 LTS avec `--python Tools/Blender/Geology/build_geo081.py -- <racine> --render`. La copie de staging doit contenir `ArtSource/Geology/GEO-081/ProductionSettings.json` et le profil d’asset. Le script `make_geo081_proofs.py` assemble les vues et les coupes.
- Dans la copie Unity isolée qui contient GEO-077, lancer `-executeMethod Evoria.Geology.Editor.Geo081LaboratoryBuilder.Create -geo081-inventory <chemin.json>`. Ajouter `-geo081-refresh-lab yes` pour reconstruire explicitement la scène d’essai. Le builder réutilise le lit et les clastes simples GEO-077.
- Compiler la scène avec `-executeMethod Evoria.Geology.Editor.Geo081LaboratoryBuilder.Build -geo081-player <chemin.exe>`. Lancer le Player avec `-force-d3d12 -geo081-run -geo081-output <dossier>`. Les captures et compteurs utilisent une requête caméra HDRP en Standalone.
