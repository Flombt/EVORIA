# Registre des assets

Consulter la [bibliothèque Blender prête](#bibliothèque-blender-prête) pour les chemins canoniques des sources réutilisables.

| Ressource | Source et auteur | Conditions et récupération | Chemin |
|---|---|---|---|
| WAT-058 — Torrent à forte pente | Lit, maillage d’eau et effets locaux originaux EVORIA. Blender 5.2.1 LTS. | Prototype WAT V2 sur banc Laboratory. Référence photo du Rio Cordon consultée, HDRI studio CC0 embarqué et provenance intégrée. | [Source prête](../ASSETS_3D_READY/Water/WAT-058-Torrent-a-forte-pente.blend) |
| WAT-057 — Grande chute verticale | Lame, profils, paroi, cuvette, forêt de laboratoire et effets originaux EVORIA. Blender 5.2.1 LTS et Unity 6000.2.13f1 / HDRP 17.2.0. | Prototype hors V1. Sources visuelles et hydrauliques consultées chez leurs éditeurs. [Rapport, provenance et preuves](art/waterways/WAT-057/RAPPORT.md) | [Source prête](../ASSETS_3D_READY/Water/WAT-057-Grande-chute-verticale.blend) · `ArtSource/Waterways/WAT-057/` · `Assets/_Project/Environment/Waterways/Falls/WAT-057/` |
| GEO-081 — Galet à bande de quartz | Sculptures, nappe de quartz, cartes et LOD originaux EVORIA, Blender 5.2.1. | Open University et BGS consultés pour les formes et les matériaux. Les cartes et meshes sont créés pour EVORIA. [Rapport et provenance](art/geology/GEO-081/RAPPORT.md) | [Source prête](../ASSETS_3D_READY/Rocks/GEO081_QuartzVeinedPebble.blend) · `ArtSource/Geology/GEO-081/`, `Assets/_Project/Environment/Geology/RiverStones/GEO081/` |
| GEO-077 — Petit galet siliceux | Sculptures, bakes et assemblage de banc créés pour EVORIA avec Blender 5.2.1. | Carbis Bay est une référence de forme consultée. Le projet fournit ses propres maillages et cartes. [Rapport et provenance](art/geology/GEO-077/RAPPORT.md) | [Source prête](../ASSETS_3D_READY/Rocks/GEO077_SmallSiliceousPebble.blend) · `ArtSource/Geology/GEO-077/`, `Assets/_Project/Environment/Geology/RiverStones/GEO077/` |
| Scène, réglages et matériaux de la Fondation | Créés pour Evoria avec l’éditeur Unity | Contenu du projet livré dans le dépôt. Les droits de redistribution du projet relèvent de son propriétaire. | `Assets/_Project/Scenes/`, `Settings/`, `Environment/Materials/` |
| Prefabs de caméra et de soleil | Composants Unity et réglages réalisés pour Evoria | Extraits de la scène de Fondation avec l’éditeur Unity. | `Assets/_Project/Resources/ExplorationRig.prefab`, `Assets/_Project/Settings/ValleySun.prefab` |
| Chevreuil articulé et accessoires du laboratoire de faune | Primitives natives Unity assemblées et animées pour Evoria. Teintes HDRP originales. | Géométrie de prototype enregistrée dans la scène. Les chênes réutilisent `TREE_OAK_HERO_01` et ses ressources inscrites ci-dessous. | `Assets/_Project/Scenes/WildlifeLaboratory.unity`, `Assets/_Project/Wildlife/Materials/` |
| Grizzly procédural | Lot fourni par le propriétaire. Le script Blender génère le modèle et ses cartes. | Source de travail Blender. Le lot ne précise pas de licence de redistribution ni les crédits de la planche de référence mentionnée par le script. | [Sources du grizzly](../ArtSource/Wildlife/Grizzly/) |
| Ressources HDRP et shader `HDRP/Lit` | Unity Technologies, HDRP `17.6.0` | Le Package Manager résout le package avec Unity 6000.6.2f1. Les fichiers `LICENSE.md` et `Third Party Notices.md` du package décrivent ses conditions. | `Packages/com.unity.render-pipelines.high-definition` |
| Paramètres globaux et Volume par défaut HDRP | Générés par Unity à partir de HDRP `17.6.0` | Fichiers de configuration du projet, avec références aux ressources du package Unity. | `Assets/HDRPDefaultResources/` |
| Capture de la Fondation | Rendu de la caméra de la scène sous Unity HDRP | Preuve de validation du projet. Elle est versionnée avec la documentation. | `docs/images/prototype-valley.png` |
| Bannière GitHub d’Evoria | Kit média EVORIA fourni par le propriétaire du projet | Publication du JPEG pour la présentation du dépôt autorisée par le propriétaire. | [Bannière du README](media/EVORIA_GitHub_Banner_4x1.jpg) |
| FLORA_MALE_FERN_BLOCKOUT_01 | Couronne adulte de *Dryopteris filix-mas*, maillages et rendus d’étude originaux Evoria sous Blender 5.2.1 | Les photographies et l’illustration de la planche gardent leur attribution et leur licence. [Fiche, preuves et crédits](art/vegetation/FLORA_MALE_FERN_BLOCKOUT_01.md) | ArtSource/Vegetation/Ferns/Dryopteris/filix-mas/ |
| FLORA_WOOD_HORSETAIL_BLOCKOUT_01 | *Equisetum sylvaticum*, courbes et rendus d’étude originaux Evoria sous Blender 5.2.1 | Le sol du laboratoire réutilise Mud Forest, CC0. Les photographies et l’illustration de la planche gardent leur attribution et leur licence. [Planche, contrôles et crédits](art/vegetation/FLORA_WOOD_HORSETAIL_BLOCKOUT_01.md) | [Source prête](../ASSETS_3D_READY/Plants/FLORA_WOOD_HORSETAIL_BLOCKOUT_01.blend) · `ArtSource/Vegetation/Horsetails/Equisetum/sylvaticum/` |
| TREE_OAK_HERO_01 | Modèle, feuilles et microhabitats créés pour Evoria avec Blender 5.2.1 | Source éditable, FBX, atlas et preuves de validation. Les textures tierces intégrées figurent ci-dessous. | [Source prête](../ASSETS_3D_READY/Trees/TREE_OAK_HERO_01.blend) · [Registre des arbres](art/trees/README.md) |
| TREE_WILD_CHERRY_HERO_01, pétale et drupe au sol | Modèles, cartes PBR, bake du collet et matériaux originaux Evoria, Blender 5.2.1 et Unity HDRP 17.6.0 | Photographies botaniques consultées chez leurs auteurs, avec les droits de chaque référence consignés dans la fiche. Le décor du laboratoire réutilise la surface Mud Forest. [Provenance](art/trees/TREE_WILD_CHERRY_HERO_01.md#références-photographiques) | [Source prête](../ASSETS_3D_READY/Trees/TREE_WILD_CHERRY_HERO_01.blend) · `ArtSource/Trees/Rosaceae/Prunus/avium/`, `Assets/_Project/Environment/Trees/Rosaceae/Prunus/avium/` |
| HDRI de revue Blender studio.exr | Blender, d’après Greg Zaal pour Poly Haven | CC0 selon le fichier de licence des environnements Blender. Profil neutre embarqué dans les scènes de revue. [Configurateur d’aperçu](../.agents/skills/evoria-advanced-lighting-engineering/references/blender-asset-preview.md) | [Source prête](../ASSETS_3D_READY/Water/EVORIA_WATERFALL_MEDIUM_TEST_01_PREVIEW.blend) |
| Bark Brown 02 | Rob Tuytel, Poly Haven | CC0. Couleur 4K, normale OpenGL et ARM 2K, déplacement 2K. ARM convertie en Mask Map HDRP. [Texture](https://polyhaven.com/a/bark_brown_02) · [Licence](https://polyhaven.com/license) | `ArtSource/Textures/Trees/T_Oak_Bark_Height.png`, `Assets/_Project/Environment/Trees/Textures/T_Oak_Bark_*` |
| Mud Forest | eye-candy.xyz, Poly Haven | CC0. Couleur 2K, normale OpenGL et ARM 1K. ARM convertie en Mask Map HDRP. [Texture](https://polyhaven.com/a/mud_forest) · [Licence](https://polyhaven.com/license) | `Assets/_Project/Environment/Trees/Textures/T_Lab_Ground_*` |
| TREE_LARCH_HERO_01 et modules de mélèze | Géométrie, matériaux de pousses, aiguilles, cônes et microhabitats créés pour Evoria dans Blender 5.2.1 | Les cartes d’écorce utilisent la photographie enregistrée ci-dessous. Le décor de revue réemploie Mud Forest. [Fiche botanique](art/trees/TREE_LARCH_HERO_01.md) | [Source prête](../ASSETS_3D_READY/Trees/TREE_LARCH_HERO_01.blend) · `ArtSource/Trees/Pinaceae/Larix/decidua/` · `Assets/_Project/Environment/Trees/Pinaceae/Larix/decidua/` |
| EVORIA_Larix_Decidua_HD | Maillage, organes 3D instanciés et matériaux procéduraux EVORIA, Blender 5.2.1 LTS | Les 100 vues de Reference Factory et la photographie de MONGO sont documentées comme références d’observation. [Analyse des références](art/trees/larix-hd/ANALYSE_REFERENCES.md) | [Maître Blender Test 01](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Larix_Decidua_HD.blend>) |
| EVORIA_Pinus_Cembra_HD | Bois, aiguilles et cônes 3D ainsi que matériaux procéduraux de production EVORIA, Blender 5.2.1 LTS | Guides métriques du candidat EVORIA. Corpus de Reference Factory et photographies identifiées consultés comme références. [Analyse et provenance](art/trees/cembra-hd/ANALYSE_REFERENCES.md) | [Maître Blender Test 02](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Pinus_Cembra_HD.blend>) |
| EVORIA_Pinus_Uncinata_HD | Bois, aiguilles par paires, cônes asymétriques et matériaux procéduraux EVORIA, Blender 5.2.1 LTS | Guides métriques du pin à crochets d’EVORIA. Les 100 références de Reference Factory, la vue de terrain et les spécimens du Muséum sont documentés comme références d’observation. [Analyse et provenance](art/trees/uncinata-hd/ANALYSE_REFERENCES.md) | [Maître Blender Arbre 03](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Pinus_Uncinata_HD.blend>) |
| EVORIA_Acer_Pseudoplatanus_HD | Bois, feuilles et pétioles 3D avec matériaux procéduraux EVORIA, Blender 5.2.1 LTS | Guides métriques du sycomore EVORIA. Corpus des 100 références, écorce de Roger Griffith et feuille d’Aethonatic consultés pour observation. [Analyse et provenance](art/trees/sycamore-hd/ANALYSE_REFERENCES.md) | [Maître Blender Arbre 04](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Acer_Pseudoplatanus_HD.blend>) |
| EVORIA_Picea_Abies_HD | Bois, aiguilles isolées et cônes 3D, matières procédurales EVORIA, Blender 5.2.1 LTS | Guides métriques de l’épicéa EVORIA. Corpus Factory, Atlas forestier européen et photographies de MONGO et Magnus Rosendahl consultés pour observation. [Analyse et provenance](art/trees/picea-hd/ANALYSE_REFERENCES.md) | [Maître Blender Arbre 05](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Picea_Abies_HD.blend>) |
| *European Larch (Larix decidua) bark detail* | MONGO, Wikimedia Commons, 9 mai 2009 | Domaine public déclaré par l’auteur. JPEG source SHA-1 `042ed20f3b70bdc8ab543ce2f874c93df38feaba`. Les cartes `T_Larch_Bark_*` dérivent du recadrage filtré. [Photographie et licence](https://commons.wikimedia.org/wiki/File:European_Larch_(Larix_decidua)_bark_detail.jpg) | `ArtSource/Textures/Trees/Larch/Larix_decidua_bark_MONGO.jpg` |
| TREE_CHESTNUT_HERO_01 et organes détachables | Géométrie, atlas et bakes créés pour Evoria sous Blender 5.2.1 | Le micrograin du bois incorpore la hauteur filtrée de Bark Brown 02, CC0. Le sol de revue réemploie Mud Forest. Les photographies botaniques restent en référence documentaire. [Fiche botanique et droits](art/trees/TREE_CHESTNUT_HERO_01.md#planche-de-références) | [Source prête](../ASSETS_3D_READY/Trees/TREE_CHESTNUT_HERO_01.blend) · `ArtSource/Trees/Fagaceae/Castanea/sativa/` et `Assets/_Project/Environment/Trees/Fagaceae/Castanea/sativa/` |
| TREE_BEECH_HERO_01 | Architecture, organes, habitats et cartes créés pour Evoria avec Blender 5.2.1 | Les textures de l’arbre sont dédiées à *Fagus sylvatica*. Le décor du laboratoire utilise Mud Forest. [Fiche botanique](art/trees/TREE_BEECH_HERO_01.md) | [Source prête](../ASSETS_3D_READY/Trees/TREE_BEECH_HERO_01.blend) · [Registre des arbres](art/trees/README.md) |
| `20140212Fagus_sylvatica6.jpg` | AnRo0002, Wikimedia Commons | CC0 1.0. Le recadrage filtré contribue au grain de la Base Color. Le JPEG d’origine est récupérable via la procédure et le SHA-256 documentés. [Photographie et licence](https://commons.wikimedia.org/wiki/File:20140212Fagus_sylvatica6.jpg) · [Reproduction](art/trees/BEECH_PIPELINE.md) | `Assets/_Project/Environment/Trees/Fagaceae/Fagus/sylvatica/Textures/T_Beech_Bark_BaseColor.png` |
| Planches photographiques du hêtre commun | Photographies d’observation et lectotype, crédits par image | Chaque image garde sa licence. Les planches servent de référence documentaire. [Provenance et licences](art/trees/beech-references/README.md) | `docs/art/trees/beech-references/` |
| TREE_SCOTS_PINE_HERO_01 | Modèle, architecture, aiguilles, cônes et autres organes créés pour Evoria avec Blender | Source éditable et FBX animé par poids. Les cartes sont originales ou dérivées du scan CC0 ci-dessous. [Fiche botanique et sources](art/trees/TREE_SCOTS_PINE_HERO_01.md) | [Source prête](../ASSETS_3D_READY/Trees/TREE_SCOTS_PINE_HERO_01.blend) · `ArtSource/Trees/Pinaceae/Pinus/sylvestris/`, `Assets/_Project/Environment/Trees/Pinaceae/Pinus/sylvestris/` |
| Pine Bark | Dimitrios Savva, Poly Haven | CC0. Couleur, normale OpenGL, ARM et déplacement 2K. Déclinaisons grise et rousse pour le pin, bande du fût, masque HDRP et relief. Fichiers d’origine vérifiables par SHA-256. [Texture](https://polyhaven.com/a/pine_bark) · [Licence](https://polyhaven.com/license) · [Reproduction](art/trees/SCOTS_PINE_PIPELINE.md) | `ArtSource/Textures/Trees/Pinaceae/Pinus/sylvestris/`, `Assets/_Project/Environment/Trees/Pinaceae/Pinus/sylvestris/Textures/` |
| Références photographiques du pin sylvestre | Trachemys, Plogi et Laurence Livermore | Domaine public, CC BY-SA 3.0 et CC BY 2.0 selon la photographie. Consultation anatomique. [Crédits et vignettes](art/trees/scots-pine-references/README.md) | `docs/art/trees/scots-pine-references/` |
| TREE_OLIVE_HERO_01 et accessoires d’olivier | Anatomie, textures PBR, cartes de pousses, litière, fruits, noyaux et habitats originaux Evoria produits dans Blender 5.2.1 | La fiche crédite les photographies d’observation. Le décor de test HDRP reprend le sol Mud Forest déjà inscrit. [Références et licences](art/trees/TREE_OLIVE_HERO_01.md#planche-de-références) | [Source prête](../ASSETS_3D_READY/Trees/TREE_OLIVE_HERO_01.blend) · `ArtSource/Trees/Oleaceae/Olea/europaea/` et `Assets/_Project/Environment/Trees/Oleaceae/Olea/europaea/` |
| TREE_GIANT_SEQUOIA_HERO_01 et modules botaniques | Architecture, pousses, atlas et organes 3D créés pour Evoria dans Blender 5.2.1 | Le sol Mud Forest déjà inscrit sert au laboratoire. La fiche crédite les références photographiques. [Fiche botanique](art/trees/TREE_GIANT_SEQUOIA_HERO_01.md) | [Source prête](../ASSETS_3D_READY/Trees/TREE_GIANT_SEQUOIA_HERO_01.blend) · `ArtSource/Trees/Cupressaceae/Sequoiadendron/giganteum/` · `Assets/_Project/Environment/Trees/Cupressaceae/Sequoiadendron/giganteum/` |
| `MammutRinde.jpg` | Ramessos, Wikimedia Commons, décembre 2007 | Domaine public déclaré par l’auteur, avec permission d’usage sans condition si la renonciation est impossible. Le recadrage périodique contribue à la chroma et au relief fin de l’écorce. SHA-1 `78e49c118d35065dbd3da8a121901432abfac6d7`. [Source et droits](https://commons.wikimedia.org/wiki/File:MammutRinde.jpg) | `ArtSource/Textures/Trees/Cupressaceae/Sequoiadendron/giganteum/MammutRinde.jpg` |
| TREE_WHITE_WILLOW_HERO_01, organes mâles et débris de berge | Géométrie, cartes PBR, atlas et habitats originaux Evoria produits dans Blender 5.2.1 | Les références photographiques créditées servent à l’observation. Le sol du laboratoire réutilise Mud Forest. [Fiche botanique et licences](art/trees/TREE_WHITE_WILLOW_HERO_01.md#planche-de-références) | [Source prête](../ASSETS_3D_READY/Trees/TREE_WHITE_WILLOW_HERO_01.blend) · `ArtSource/Trees/Salicaceae/Salix/alba/`, `Assets/_Project/Environment/Trees/Salicaceae/Salix/alba/` |
| Pack de 96 effets sonores WAV | Dossier transmis par le propriétaire du projet. Sons synthétisés selon la notice fournie. | La [notice du pack](../Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/LISEZMOI_LICENCE_CC0.txt) indique un régime équivalent CC0 / domaine public et autorise la redistribution sur GitHub. Récupérer les WAV avec Git LFS. | `Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/` |
| Pack de 44 respirations WAV | Dossier `Pack_Sons_Respiration_Personnage_CC0` fourni par le propriétaire. Synthèse acoustique, mono 44,1 kHz, 16 bits. | La [notice fournie](../Assets/_Project/Audio/Pack_Sons_Respiration_Personnage_CC0/LISEZMOI_RESPIRATION_CC0.txt) annonce CC0 / domaine public et autorise la publication sur GitHub. Le jeu utilise le souffle calme, l’effort, la récupération, l’inspiration avant plongée et la reprise d’air. | [Bibliothèque de respiration](../Assets/_Project/Audio/Pack_Sons_Respiration_Personnage_CC0) |
| Pack de 63 modèles procéduraux | `EVORIA_Assets_3D_Blender_Unity`, fourni par le propriétaire du projet | Le [guide fourni](../ArtSource/EVORIA_Assets_3D_Blender_Unity/README.md#licence) indique CC0 / domaine public pour les maillages et scripts. Git LFS fournit les FBX et les formats sources. | [FBX Unity](../Assets/_Project/Environment/AssetPack/Models), [sources](../ArtSource/EVORIA_Assets_3D_Blender_Unity) |
| Ruisseaux, rivières et cascades 69 à 76 | Maillages, matériaux, LOD, rendus de référence et boucles WAV originaux Evoria, générés sous Blender 5.3 par `EVORIA_construire_eau_rivieres_cascades.py` | Aucune ressource tierce : géométrie et bruit procéduraux Blender, sons synthétisés par le script. Contenu du projet dont les droits de redistribution relèvent de son propriétaire. Git LFS fournit les `.blend`, `.fbx`, `.glb`, `.png` et `.wav`. Dans Unity, le menu `EVORIA/Water` copie les FBX et les sons, puis génère les textures procédurales (normales de courant, écume, gouttes, masque de brume) et les matériaux HDRP. Les matériaux de roche et de sol réemploient les cartes de The First Valley inscrites plus bas. [Guide du pack](../ArtSource/EVORIA_Assets_3D_LOD0_68/README.md#ruisseaux-rivières-et-cascades-69-à-76) | `ArtSource/EVORIA_Assets_3D_LOD0_68/06_Eau_Rivieres_et_Cascades/`, `Assets/_Project/Environment/Water/`, `Assets/_Project/Audio/Water/` |

Les matériaux de test sont des teintes opaques éditables. Les meshes, textures, sons et animations externes seront ajoutés lors des jalons qui en ont besoin, après vérification de l’auteur, de la version, de la licence et du droit de placer le fichier source sur GitHub. Les assets soumis à une restriction de redistribution devront être référencés ici avec leur procédure d’acquisition et d’import.

## Bibliothèque Blender prête

Les chemins des modèles terminés sont relatifs au dépôt actif. Les entrées du pack historique gardent leur numéro d’origine, leurs géométries et leur version Blender 5.3. Les sources de lots et les documents de provenance restent dans leurs emplacements de production ou dans les révisions citées. Voir le [standard commun](art/ASSET_PRODUCTION_STANDARD.md#bibliothèque-centrale-des-modèles-3d).

| Identifiant | Famille | Source Blender | Provenance |
|---|---|---|---|
| EVORIA_FALLEN_OAK_01 | Deadwood | [EVORIA_FALLEN_OAK_01.blend](../ASSETS_3D_READY/Deadwood/EVORIA_FALLEN_OAK_01.blend) | Source de production du dépôt actif |
| Pack 3D 20 | Deadwood | [arbre_mort_perchoir.blend](../ASSETS_3D_READY/Deadwood/arbre_mort_perchoir.blend) | Pack 3D original, entrée 20, Git c4a0c38 |
| Pack 3D 21 | Deadwood | [tronc_arbre_coupe.blend](../ASSETS_3D_READY/Deadwood/tronc_arbre_coupe.blend) | Pack 3D original, entrée 21, Git c4a0c38 |
| Pack 3D 23 | Deadwood | [souche_arbre_rejets.blend](../ASSETS_3D_READY/Deadwood/souche_arbre_rejets.blend) | Pack 3D original, entrée 23, Git c4a0c38 |
| Pack 3D 24 | Deadwood | [branche_bois_mort.blend](../ASSETS_3D_READY/Deadwood/branche_bois_mort.blend) | Pack 3D original, entrée 24, Git c4a0c38 |
| Pack 3D 26 | Deadwood | [fagot_brindilles.blend](../ASSETS_3D_READY/Deadwood/fagot_brindilles.blend) | Pack 3D original, entrée 26, Git c4a0c38 |
| Pack 3D 27 | Deadwood | [bois_flotte_branches_seches.blend](../ASSETS_3D_READY/Deadwood/bois_flotte_branches_seches.blend) | Pack 3D original, entrée 27, Git c4a0c38 |
| Pack 3D 44 | Deadwood | [tronc_mort_champignons.blend](../ASSETS_3D_READY/Deadwood/tronc_mort_champignons.blend) | Pack 3D original, entrée 44, Git c4a0c38 |
| FLORA_BOLETUS_EDULIS_BLOCKOUT_01 | Fungi | [FLORA_BOLETUS_EDULIS_BLOCKOUT_01.blend](../ASSETS_3D_READY/Fungi/FLORA_BOLETUS_EDULIS_BLOCKOUT_01.blend) | Cèpe de Bordeaux · source EVORIA reprise, adulte, jeune, coupe et groupe multiâge |
| FLORA_CANTHARELLUS_CIBARIUS_01 | Fungi | [FLORA_CANTHARELLUS_CIBARIUS_01.blend](../ASSETS_3D_READY/Fungi/FLORA_CANTHARELLUS_CIBARIUS_01.blend) | Girolle · création EVORIA, adulte, jeune et groupe multiâge |
| FLORA_AMANITA_MUSCARIA_01 | Fungi | [FLORA_AMANITA_MUSCARIA_01.blend](../ASSETS_3D_READY/Fungi/Amanita_Muscaria_Set/FLORA_AMANITA_MUSCARIA_01.blend) | Amanite tue-mouches · création EVORIA, adulte, jeune et voile réduit |
| FLORA_AMANITA_MUSCARIA_02 | Fungi | [FLORA_AMANITA_MUSCARIA_02.blend](../ASSETS_3D_READY/Fungi/Amanita_Muscaria_Set/FLORA_AMANITA_MUSCARIA_02.blend) | Amanite tue-mouches · bouton au voile tendu · création EVORIA |
| FLORA_AMANITA_MUSCARIA_03 | Fungi | [FLORA_AMANITA_MUSCARIA_03.blend](../ASSETS_3D_READY/Fungi/Amanita_Muscaria_Set/FLORA_AMANITA_MUSCARIA_03.blend) | Amanite tue-mouches · mature étalée · création EVORIA |
| FLORA_AMANITA_MUSCARIA_04 | Fungi | [FLORA_AMANITA_MUSCARIA_04.blend](../ASSETS_3D_READY/Fungi/Amanita_Muscaria_Set/FLORA_AMANITA_MUSCARIA_04.blend) | Amanite tue-mouches · trapue cuivrée · création EVORIA |
| FLORA_AMANITA_MUSCARIA_05 | Fungi | [FLORA_AMANITA_MUSCARIA_05.blend](../ASSETS_3D_READY/Fungi/Amanita_Muscaria_Set/FLORA_AMANITA_MUSCARIA_05.blend) | Amanite tue-mouches · élancée inclinée · création EVORIA |
| FLORA_AMANITA_MUSCARIA_06 | Fungi | [FLORA_AMANITA_MUSCARIA_06.blend](../ASSETS_3D_READY/Fungi/Amanita_Muscaria_Set/FLORA_AMANITA_MUSCARIA_06.blend) | Amanite tue-mouches · vieillie dissymétrique · création EVORIA |
| FLORA_FOMES_FOMENTARIUS_01 | Fungi | [FLORA_FOMES_FOMENTARIUS_01.blend](../ASSETS_3D_READY/Fungi/FLORA_FOMES_FOMENTARIUS_01.blend) | Amadouvier · création EVORIA, console mature et jeune |
| FLORA_TRAMETES_VERSICOLOR_01 | Fungi | [FLORA_TRAMETES_VERSICOLOR_01.blend](../ASSETS_3D_READY/Fungi/FLORA_TRAMETES_VERSICOLOR_01.blend) | Tramète versicolore · création EVORIA, colonie et éventail isolé |
| FLORA_HERICIUM_ERINACEUS_01 | Fungi | [FLORA_HERICIUM_ERINACEUS_01.blend](../ASSETS_3D_READY/Fungi/FLORA_HERICIUM_ERINACEUS_01.blend) | Hydne hérisson · création EVORIA, adulte, jeune et vieilli |
| Pack 3D 42 | Fungi | [champignon_cepe.blend](../ASSETS_3D_READY/Fungi/champignon_cepe.blend) | Pack 3D original, entrée 42, Git c4a0c38 |
| Pack 3D 43 | Fungi | [groupe_cepes_girolles.blend](../ASSETS_3D_READY/Fungi/groupe_cepes_girolles.blend) | Pack 3D original, entrée 43, Git c4a0c38 |
| EVORIA_ADVANCED_GRASS_LIBRARY_MASTER_01 | Grass | [EVORIA_ADVANCED_GRASS_LIBRARY_MASTER_01.blend](../ASSETS_3D_READY/Grass/EVORIA_ADVANCED_GRASS_LIBRARY_MASTER_01.blend) | Source de production du dépôt actif |
| EVORIA_ADVANCED_WILDFLOWER_MEADOW_MASTER | Grass | [EVORIA_ADVANCED_WILDFLOWER_MEADOW_MASTER.blend](../ASSETS_3D_READY/Grass/EVORIA_ADVANCED_WILDFLOWER_MEADOW_MASTER.blend) | Assemblage EVORIA de 50 × 50 m, modules MEADOW-001 à MEADOW-020, organes du maître d’herbes et flore du catalogue |
| EVORIA_ULTRA_DENSE_GRASS_FLOWER_SOIL_TEST_V2 | Grass | [Parcelle V2](../ASSETS_3D_READY/Grass/EVORIA_ULTRA_DENSE_GRASS_FLOWER_SOIL_TEST_V2.blend) | Référence graphique active pour le couvert dense sur sol. La V2 fait foi pour l’apparence, la densité et le vent. [V4 Blender avec cache exact du relief](../ASSETS_3D_READY/Grass/EVORIA_ULTRA_DENSE_GRASS_FLOWER_SOIL_TEST_V4_SAFE_OPTIMIZED.blend). |
| FLORA_BRACHYPODIUM_SYLVATICUM_BLOCKOUT_01 | Grass | [FLORA_BRACHYPODIUM_SYLVATICUM_BLOCKOUT_01.blend](../ASSETS_3D_READY/Grass/FLORA_BRACHYPODIUM_SYLVATICUM_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_DESCHAMPSIA_CESPITOSA_BLOCKOUT_01 | Grass | [FLORA_DESCHAMPSIA_CESPITOSA_BLOCKOUT_01.blend](../ASSETS_3D_READY/Grass/FLORA_DESCHAMPSIA_CESPITOSA_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| Pack 3D 33 | Grass | [touffe_herbe_racines.blend](../ASSETS_3D_READY/Grass/touffe_herbe_racines.blend) | Pack 3D original, entrée 33, Git c4a0c38 |
| EVORIA_FORET_ALPINE_10x10_INTEGRATION_V01 | Scène de test Blender | [Forêt alpine 10 × 10 m](../ENVIRONMENT_PROTOTYPES/EVORIA_FORET_ALPINE_10x10_INTEGRATION_V01.blend) | Parcelle MODEL_ONLY à hauteur humaine. Cinq maîtres HD réemployés à l’échelle adulte, variantes locales de collet, appuis NAT-12, substrat Soil V2 et lumière environnementale. [Rapport d’intégration](validation/EVORIA_FORET_ALPINE_10x10_INTEGRATION_V01.md) |
| EVORIA_RIPARIAN_LIGHTING_STUDY_12X12_01 | Ground | [EVORIA_RIPARIAN_LIGHTING_STUDY_12X12_01.blend](../ASSETS_3D_READY/Ground/EVORIA_RIPARIAN_LIGHTING_STUDY_12X12_01.blend) | Étude de lumière de 12 × 12 m en MODEL_ONLY, ouverte à midi. Relief Soil V2, composants TRL-070, mare WAT-070 et nénuphars jaunes. Couvert dense V2, galets enchâssés et litière GEO au pied de l’aulne. Sources et réglages dans le .blend. |
| EVORIA_RIPARIAN_LIGHTING_STUDY_12X12_02 | Ground | [EVORIA_RIPARIAN_LIGHTING_STUDY_12X12_02.blend](../ASSETS_3D_READY/Ground/EVORIA_RIPARIAN_LIGHTING_STUDY_12X12_02.blend) | Scène de 12 × 12 m en MODEL_ONLY. Relief géométrique de l’aulne, racine latérale reconnectée sous le passage et sentier forestier avec appuis réévalués. Lumière de midi, source Cycles et deux caméras de détail. |
| EVORIA_12X12_M01_IMPLANTATION_NATURELLE | Ground | [EVORIA_12X12_M01_IMPLANTATION_NATURELLE.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_M01_IMPLANTATION_NATURELLE.blend) | Candidate MODEL_ONLY de la parcelle 12 × 12 m. Collets de fougères, racines sur relief, contacts des autres plantes et débris repris. Contrat NAT-12 sur sol évalué. |
| EVORIA_12X12_M02_TRANSITIONS_ECOLOGIQUES | Ground | [EVORIA_12X12_M02_TRANSITIONS_ECOLOGIQUES.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_M02_TRANSITIONS_ECOLOGIQUES.blend) | Candidate MODEL_ONLY de la parcelle 12 × 12 m sur la V02. Profil de terre tassée et franges asymétriques, couvert bas et débris ancrés sur SOIL-049. Profils TRL-037-V2, TRL-048-V2 et TRL-013-V2. |
| EVORIA_12X12_M03_IMPERFECTIONS_ORGANIQUES | Ground | [EVORIA_12X12_M03_IMPERFECTIONS_ORGANIQUES.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_M03_IMPERFECTIONS_ORGANIQUES.blend) | Candidate MODEL_ONLY de la parcelle 12 × 12 m sur la V02. Litière étagée GEO-103 et GEO-105, creux localisés et appuis réévalués sur SOIL-049. Fragments ligneux GEO-150 et TRL-070. |
| EVORIA_12X12_M04_ECORCES_TRONCS | Ground | [EVORIA_12X12_M04_ECORCES_TRONCS.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_M04_ECORCES_TRONCS.blend) | Candidate MODEL_ONLY de la parcelle 12 × 12 m sur la V02. Quatre aulnes secondaires à fissures sculptées et trois bouleaux à relief papyracé dans deux variantes locales éditables. |
| EVORIA_12X12_M05_DIVERSITE_VEGETALE | Ground | [EVORIA_12X12_M05_DIVERSITE_VEGETALE.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_M05_DIVERSITE_VEGETALE.blend) | Candidate MODEL_ONLY de la parcelle 12 × 12 m sur la V02. Couverts et groupes floraux étagés, 234 597 bases d’herbes de la source, stades de la bibliothèque et ancrages végétaux issus de M01. |
| EVORIA_12X12_M06_BERGES_ET_MARE | Ground | [EVORIA_12X12_M06_BERGES_ET_MARE.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_M06_BERGES_ET_MARE.blend) | Candidate MODEL_ONLY de la parcelle 12 × 12 m sur la V02. Profil et humidité de rive, fond et appuis WAT-070 contrôlés. Onze groupes de nénuphars jaunes et animation de l’eau conservés. |
| EVORIA_12X12_M07_VIEILLISSEMENT_DES_SURFACES | Ground | [EVORIA_12X12_M07_VIEILLISSEMENT_DES_SURFACES.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_M07_VIEILLISSEMENT_DES_SURFACES.blend) | Candidate MODEL_ONLY de la parcelle 12 × 12 m sur la V02. États PBR locaux des roches et de leurs appuis, lichens GEO-148 et pousses Hypnum projetés sur les surfaces évaluées. |
| EVORIA_12X12_M08_ECLAIRAGE_ATMOSPHERE | Ground | [EVORIA_12X12_M08_ECLAIRAGE_ATMOSPHERE.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_M08_ECLAIRAGE_ATMOSPHERE.blend) | Candidate MODEL_ONLY de la parcelle 12 × 12 m sur la V02. Brume allégée, ciel physique aligné sur le soleil de midi et éclairage environnemental séparé des profils de contrôle. |
| EVORIA_12X12_VALIDATION_SCENE_02 | Ground | [EVORIA_12X12_VALIDATION_SCENE_02.blend](../ASSETS_3D_READY/Ground/EVORIA_12X12_VALIDATION_SCENE_02.blend) | Candidate MODEL_ONLY de validation globale, Le pli des hêtres. Passage forestier oblique, suintement sur schistes, hêtres et érables ancrés, flore de printemps et lumière de fin d’après-midi. |
| sentier_courbe_montee | Ground | [sentier_courbe_montee.blend](../ASSETS_3D_READY/Ground/sentier_courbe_montee.blend) | Module de sentier de 7,6 m, forme et dénivelé propres |
| sentier_plat | Ground | [sentier_plat.blend](../ASSETS_3D_READY/Ground/sentier_plat.blend) | Module de sentier de 7,6 m, forme et dénivelé propres |
| Pack 3D 22 | Ground | [racines_arbre_entrelacees.blend](../ASSETS_3D_READY/Ground/racines_arbre_entrelacees.blend) | Pack 3D original, entrée 22, Git c4a0c38 |
| Pack 3D 53 | Ground | [plaque_terre_cailloux.blend](../ASSETS_3D_READY/Ground/plaque_terre_cailloux.blend) | Pack 3D original, entrée 53, Git c4a0c38 |
| Pack 3D 56 | Ground | [terrier_blaireau_champignons.blend](../ASSETS_3D_READY/Ground/terrier_blaireau_champignons.blend) | Pack 3D original, entrée 56, Git c4a0c38 |
| Pack 3D 25 | Moss_Lichen | [branche_chene_lichen.blend](../ASSETS_3D_READY/Moss_Lichen/branche_chene_lichen.blend) | Pack 3D original, entrée 25, Git c4a0c38 |
| Pack 3D 34 | Moss_Lichen | [touffe_mousse_ecorce.blend](../ASSETS_3D_READY/Moss_Lichen/touffe_mousse_ecorce.blend) | Pack 3D original, entrée 34, Git c4a0c38 |
| Pack 3D 36 | Natural_Details | [feuille_erable.blend](../ASSETS_3D_READY/Natural_Details/feuille_erable.blend) | Pack 3D original, entrée 36, Git c4a0c38 |
| Pack 3D 37 | Natural_Details | [feuille_chene.blend](../ASSETS_3D_READY/Natural_Details/feuille_chene.blend) | Pack 3D original, entrée 37, Git c4a0c38 |
| Pack 3D 38 | Natural_Details | [rameau_eucalyptus.blend](../ASSETS_3D_READY/Natural_Details/rameau_eucalyptus.blend) | Pack 3D original, entrée 38, Git c4a0c38 |
| Pack 3D 39 | Natural_Details | [pomme_de_pin.blend](../ASSETS_3D_READY/Natural_Details/pomme_de_pin.blend) | Pack 3D original, entrée 39, Git c4a0c38 |
| Pack 3D 40 | Natural_Details | [gland_chene.blend](../ASSETS_3D_READY/Natural_Details/gland_chene.blend) | Pack 3D original, entrée 40, Git c4a0c38 |
| Pack 3D 41 | Natural_Details | [baie_cynorhodon.blend](../ASSETS_3D_READY/Natural_Details/baie_cynorhodon.blend) | Pack 3D original, entrée 41, Git c4a0c38 |
| Pack 3D 54 | Natural_Details | [coquillage_saint_jacques.blend](../ASSETS_3D_READY/Natural_Details/coquillage_saint_jacques.blend) | Pack 3D original, entrée 54, Git c4a0c38 |
| EVORIA_ADVANCED_FERN_ECOSYSTEM_TEST_01 | Plants | [EVORIA_ADVANCED_FERN_ECOSYSTEM_TEST_01.blend](../ASSETS_3D_READY/Plants/EVORIA_ADVANCED_FERN_ECOSYSTEM_TEST_01.blend) | Source de production du dépôt actif |
| FLORA_ANGELICA_SYLVESTRIS_BLOCKOUT_01 | Plants | [FLORA_ANGELICA_SYLVESTRIS_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_ANGELICA_SYLVESTRIS_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_CAMPANULA_TRACHELIUM_01 | Plants | [FLORA_CAMPANULA_TRACHELIUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CAMPANULA_TRACHELIUM_01.blend) | Campanule gantelée, création EVORIA. Fiche du catalogue flora-campanula-trachelium et références botaniques Info Flora |
| FLORA_CENTAUREA_JACEA_01 | Plants | [FLORA_CENTAUREA_JACEA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CENTAUREA_JACEA_01.blend) | Centaurée jacée, création EVORIA. Fiche du catalogue flora-centaurea-jacea et références botaniques Info Flora |
| FLORA_CORYLUS_AVELLANA_BLOCKOUT_01 | Plants | [FLORA_CORYLUS_AVELLANA_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/FLORA_CORYLUS_AVELLANA_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_LEUCANTHEMUM_VULGARE_01 | Plants | [FLORA_LEUCANTHEMUM_VULGARE_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LEUCANTHEMUM_VULGARE_01.blend) | Marguerite commune, création EVORIA. Fiche du catalogue flora-leucanthemum-vulgare et références botaniques Info Flora |
| FLORA_LOTUS_CORNICULATUS_01 | Plants | [FLORA_LOTUS_CORNICULATUS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LOTUS_CORNICULATUS_01.blend) | Lotier corniculé, création EVORIA. Fiche du catalogue flora-lotus-corniculatus et références botaniques Info Flora |
| FLORA_NUPHAR_LUTEA_BLOCKOUT_01 | Plants | [FLORA_NUPHAR_LUTEA_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_NUPHAR_LUTEA_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_POTAMOGETON_NATANS_BLOCKOUT_01 | Plants | [FLORA_POTAMOGETON_NATANS_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_POTAMOGETON_NATANS_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_RUBUS_IDAEUS_BLOCKOUT_01 | Plants | [FLORA_RUBUS_IDAEUS_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/FLORA_RUBUS_IDAEUS_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_RUMEX_ACETOSA_BLOCKOUT_01 | Plants | [FLORA_RUMEX_ACETOSA_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_RUMEX_ACETOSA_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_TRIFOLIUM_PRATENSE_01 | Plants | [FLORA_TRIFOLIUM_PRATENSE_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_TRIFOLIUM_PRATENSE_01.blend) | Trèfle des prés, création EVORIA. Fiche du catalogue flora-trifolium-pratense et références botaniques Info Flora |
| FLORA_URTICA_DIOICA_BLOCKOUT_01 | Plants | [FLORA_URTICA_DIOICA_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_URTICA_DIOICA_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_VACCINIUM_MYRTILLUS_BLOCKOUT_01 | Plants | [FLORA_VACCINIUM_MYRTILLUS_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/FLORA_VACCINIUM_MYRTILLUS_BLOCKOUT_01.blend) | Source FLORA publiée avec contrôles historiques |
| FLORA_WOOD_HORSETAIL_BLOCKOUT_01 | Plants | [FLORA_WOOD_HORSETAIL_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/FLORA_WOOD_HORSETAIL_BLOCKOUT_01.blend) | Source de production du dépôt actif |
| Pack 3D 19 | Plants | [buisson_vert.blend](../ASSETS_3D_READY/Plants/buisson_vert.blend) | Pack 3D original, entrée 19, Git c4a0c38 |
| Pack 3D 28 | Plants | [motte_fleurs_sauvages.blend](../ASSETS_3D_READY/Plants/motte_fleurs_sauvages.blend) | Pack 3D original, entrée 28, Git c4a0c38 |
| Pack 3D 29 | Plants | [parterre_fleurs_prairie.blend](../ASSETS_3D_READY/Plants/parterre_fleurs_prairie.blend) | Pack 3D original, entrée 29, Git c4a0c38 |
| Pack 3D 30 | Plants | [massif_fougeres_rochers.blend](../ASSETS_3D_READY/Plants/massif_fougeres_rochers.blend) | Pack 3D original, entrée 30, Git c4a0c38 |
| Pack 3D 31 | Plants | [buisson_fougeres_dense.blend](../ASSETS_3D_READY/Plants/buisson_fougeres_dense.blend) | Pack 3D original, entrée 31, Git c4a0c38 |
| Pack 3D 32 | Plants | [fronde_fougere.blend](../ASSETS_3D_READY/Plants/fronde_fougere.blend) | Pack 3D original, entrée 32, Git c4a0c38 |
| Pack 3D 35 | Plants | [plantes_carnivores_sarracenie.blend](../ASSETS_3D_READY/Plants/plantes_carnivores_sarracenie.blend) | Pack 3D original, entrée 35, Git c4a0c38 |
| GEO-077 | Rocks | [GEO077_SmallSiliceousPebble.blend](../ASSETS_3D_READY/Rocks/GEO077_SmallSiliceousPebble.blend) | Source de production du dépôt actif |
| GEO-081 | Rocks | [GEO081_QuartzVeinedPebble.blend](../ASSETS_3D_READY/Rocks/GEO081_QuartzVeinedPebble.blend) | Source de production du dépôt actif |
| Pack 3D 45 | Rocks | [rocher_sombre_moussu.blend](../ASSETS_3D_READY/Rocks/rocher_sombre_moussu.blend) | Pack 3D original, entrée 45, Git c4a0c38 |
| Pack 3D 46 | Rocks | [rocher_fissure_moussu.blend](../ASSETS_3D_READY/Rocks/rocher_fissure_moussu.blend) | Pack 3D original, entrée 46, Git c4a0c38 |
| Pack 3D 47 | Rocks | [affleurement_rocheux_moussu.blend](../ASSETS_3D_READY/Rocks/affleurement_rocheux_moussu.blend) | Pack 3D original, entrée 47, Git c4a0c38 |
| Pack 3D 48 | Rocks | [amas_rochers_clairs.blend](../ASSETS_3D_READY/Rocks/amas_rochers_clairs.blend) | Pack 3D original, entrée 48, Git c4a0c38 |
| Pack 3D 49 | Rocks | [roche_volcanique_poreuse.blend](../ASSETS_3D_READY/Rocks/roche_volcanique_poreuse.blend) | Pack 3D original, entrée 49, Git c4a0c38 |
| Pack 3D 50 | Rocks | [galets_riviere.blend](../ASSETS_3D_READY/Rocks/galets_riviere.blend) | Pack 3D original, entrée 50, Git c4a0c38 |
| Pack 3D 51 | Rocks | [galets_clairs.blend](../ASSETS_3D_READY/Rocks/galets_clairs.blend) | Pack 3D original, entrée 51, Git c4a0c38 |
| Pack 3D 52 | Rocks | [cairn_pierres_empilees.blend](../ASSETS_3D_READY/Rocks/cairn_pierres_empilees.blend) | Pack 3D original, entrée 52, Git c4a0c38 |
| Pack 3D 57 | Structures | [pilier_pierre_lierre.blend](../ASSETS_3D_READY/Structures/pilier_pierre_lierre.blend) | Pack 3D original, entrée 57, Git c4a0c38 |
| Pack 3D 58 | Structures | [arche_pierre_ruine_lierre.blend](../ASSETS_3D_READY/Structures/arche_pierre_ruine_lierre.blend) | Pack 3D original, entrée 58, Git c4a0c38 |
| Pack 3D 59 | Structures | [mur_briques_ruine_lierre.blend](../ASSETS_3D_READY/Structures/mur_briques_ruine_lierre.blend) | Pack 3D original, entrée 59, Git c4a0c38 |
| Pack 3D 60 | Structures | [pont_suspendu_bois_cordes.blend](../ASSETS_3D_READY/Structures/pont_suspendu_bois_cordes.blend) | Pack 3D original, entrée 60, Git c4a0c38 |
| Pack 3D 61 | Structures | [wagonnet_mine_rouille_rails.blend](../ASSETS_3D_READY/Structures/wagonnet_mine_rouille_rails.blend) | Pack 3D original, entrée 61, Git c4a0c38 |
| Pack 3D 62 | Structures | [pot_terre_cuite_casse_succulentes.blend](../ASSETS_3D_READY/Structures/pot_terre_cuite_casse_succulentes.blend) | Pack 3D original, entrée 62, Git c4a0c38 |
| Pack 3D 63 | Structures | [croix_celtique_pierre.blend](../ASSETS_3D_READY/Structures/croix_celtique_pierre.blend) | Pack 3D original, entrée 63, Git c4a0c38 |
| TREE_BANYAN_HERO_01 | Trees | [TREE_BANYAN_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_BANYAN_HERO_01.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_BAOBAB_HERO_01 | Trees | [TREE_BAOBAB_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_BAOBAB_HERO_01.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_BEECH_HERO_01 | Trees | [TREE_BEECH_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_BEECH_HERO_01.blend) | Source de production du dépôt actif |
| TREE_BIRCH_HERO_01 | Trees | [Birch_Mission.blend](../ASSETS_3D_READY/Trees/Birch_Mission.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_BLACK_ALDER_HERO_01 | Trees | [TREE_BLACK_ALDER_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_BLACK_ALDER_HERO_01.blend) | Source reconstruite à partir du dossier de production, vérifiée en MODEL_ONLY |
| TREE_CHESTNUT_HERO_01 | Trees | [TREE_CHESTNUT_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_CHESTNUT_HERO_01.blend) | Source de production du dépôt actif |
| TREE_CORK_OAK_HERO_01 | Trees | [TREE_CORK_OAK_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_CORK_OAK_HERO_01.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_GIANT_SEQUOIA_HERO_01 | Trees | [TREE_GIANT_SEQUOIA_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_GIANT_SEQUOIA_HERO_01.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_KAPOK_HERO_01 | Trees | [TREE_KAPOK_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_KAPOK_HERO_01.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_LARCH_HERO_01 | Trees | [TREE_LARCH_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_LARCH_HERO_01.blend) | Source de production du dépôt actif |
| EVORIA_Larix_Decidua_HD | Trees | [EVORIA_Larix_Decidua_HD.blend](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Larix_Decidua_HD.blend>) | Maître éditable MODEL_ONLY, Test 01 en revue visuelle. [Contrôle qualité](validation/trees/EVORIA_Larix_Decidua_HD.md) |
| EVORIA_Larix_Decidua_HD_V2_Dense | Trees | [EVORIA_Larix_Decidua_HD_V2_Dense.blend](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Larix_Decidua_HD_V2_Dense.blend>) | Variante d’été dense du Test 01, MODEL_ONLY. Pousses, aiguilles et cônes 3D créés pour EVORIA et contrôlés dans Blender. |
| TREE_MOUNTAIN_PINE_HERO_01 | Trees | [TREE_MOUNTAIN_PINE_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_MOUNTAIN_PINE_HERO_01.blend) | Source créée en MODEL_ONLY pour un candidat alpin |
| EVORIA_Pinus_Uncinata_HD | Trees | [EVORIA_Pinus_Uncinata_HD.blend](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Pinus_Uncinata_HD.blend>) | Arbre 03 MODEL_ONLY. Contrôles Blender du pin à crochets adulte. [Contrôle qualité](validation/trees/EVORIA_Pinus_Uncinata_HD.md) |
| TREE_NORWAY_SPRUCE_HERO_01 | Trees | [TREE_NORWAY_SPRUCE_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_NORWAY_SPRUCE_HERO_01.blend) | Source créée en MODEL_ONLY pour un candidat alpin |
| TREE_OAK_HERO_01 | Trees | [TREE_OAK_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_OAK_HERO_01.blend) | Source de production du dépôt actif |
| TREE_OLIVE_HERO_01 | Trees | [TREE_OLIVE_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_OLIVE_HERO_01.blend) | Source de production du dépôt actif |
| TREE_RED_MANGROVE_HERO_01 | Trees | [TREE_RED_MANGROVE_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_RED_MANGROVE_HERO_01.blend) | Source reconstruite à partir du dossier de production, vérifiée en MODEL_ONLY |
| TREE_SCOTS_PINE_HERO_01 | Trees | [TREE_SCOTS_PINE_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_SCOTS_PINE_HERO_01.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_SILVER_FIR_HERO_01 | Trees | [TREE_SILVER_FIR_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_SILVER_FIR_HERO_01.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_SWISS_STONE_PINE_HERO_01 | Trees | [TREE_SWISS_STONE_PINE_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_SWISS_STONE_PINE_HERO_01.blend) | Source créée en MODEL_ONLY pour un candidat alpin |
| EVORIA_Pinus_Cembra_HD | Trees | [EVORIA_Pinus_Cembra_HD.blend](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Pinus_Cembra_HD.blend>) | Test 02 MODEL_ONLY. Densité du feuillage validée par l’utilisateur. [Contrôle qualité](validation/trees/EVORIA_Pinus_Cembra_HD.md) |
| TREE_SYCAMORE_MAPLE_HERO_01 | Trees | [TREE_SYCAMORE_MAPLE_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_SYCAMORE_MAPLE_HERO_01.blend) | Source de production du dépôt actif |
| EVORIA_Acer_Pseudoplatanus_HD | Trees | [EVORIA_Acer_Pseudoplatanus_HD.blend](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Acer_Pseudoplatanus_HD.blend>) | Arbre 04 MODEL_ONLY. Canopée de début d’été et écorce procédurale exfoliée. [Contrôle qualité](validation/trees/EVORIA_Acer_Pseudoplatanus_HD.md) |
| EVORIA_Picea_Abies_HD | Trees | [EVORIA_Picea_Abies_HD.blend](<../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Picea_Abies_HD.blend>) | Arbre 05 MODEL_ONLY. Couronne dense, pousses terminales réglables et écorce écailleuse. [Contrôle qualité](validation/trees/EVORIA_Picea_Abies_HD.md) |
| TREE_WHITE_WILLOW_HERO_01 | Trees | [TREE_WHITE_WILLOW_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_WHITE_WILLOW_HERO_01.blend) | Source éditable de production retrouvée, contrôles et exports existants |
| TREE_WILD_CHERRY_HERO_01 | Trees | [TREE_WILD_CHERRY_HERO_01.blend](../ASSETS_3D_READY/Trees/TREE_WILD_CHERRY_HERO_01.blend) | Source de production du dépôt actif |
| Pack 3D 18 | Trees | [arbre_feuillu.blend](../ASSETS_3D_READY/Trees/arbre_feuillu.blend) | Pack 3D original, entrée 18, Git c4a0c38 |
| WAT-015 | Water | [EVORIA_SMALL_STREAM_TEST_01.blend](../ASSETS_3D_READY/Water/EVORIA_SMALL_STREAM_TEST_01.blend) | Source de production du dépôt actif |
| WAT-033 | Water | [EVORIA_BROAD_FOREST_RIVER_WAT033_01.blend](../ASSETS_3D_READY/Water/EVORIA_BROAD_FOREST_RIVER_WAT033_01.blend) | Source de production du dépôt actif |
| WAT-047 | Water | [WAT-047.blend](../ASSETS_3D_READY/Water/WAT-047.blend) | Source de production du dépôt actif |
| WAT-048 | Water | [EVORIA_WATERFALL_MEDIUM_TEST_01_PREVIEW.blend](../ASSETS_3D_READY/Water/EVORIA_WATERFALL_MEDIUM_TEST_01_PREVIEW.blend) | Aperçu EVORIA et scène source éditable dans la même livraison |
| WAT-057 | Water | [WAT-057-Grande-chute-verticale.blend](../ASSETS_3D_READY/Water/WAT-057-Grande-chute-verticale.blend) | Source de production du dépôt actif |
| WAT-058 | Water | [WAT-058-Torrent-a-forte-pente.blend](../ASSETS_3D_READY/Water/WAT-058-Torrent-a-forte-pente.blend) | Source de production du dépôt actif |
| WAT-070 | Water | [EVORIA_FOREST_POND_WAT070_01.blend](../ASSETS_3D_READY/Water/EVORIA_FOREST_POND_WAT070_01.blend) | Source de production du dépôt actif |
| Pack 3D 55 | Water | [mare_eau_berge_moussue.blend](../ASSETS_3D_READY/Water/mare_eau_berge_moussue.blend) | Pack 3D original, entrée 55, Git c4a0c38 |
| Pack 3D 69 | Water | [ruisseau_troncon_droit.blend](../ASSETS_3D_READY/Water/ruisseau_troncon_droit.blend) | Modules hydrologiques historiques, entrée 69, Git d12cd55 |
| Pack 3D 70 | Water | [ruisseau_troncon_courbe.blend](../ASSETS_3D_READY/Water/ruisseau_troncon_courbe.blend) | Modules hydrologiques historiques, entrée 70, Git d12cd55 |
| Pack 3D 71 | Water | [ruisseau_rapide_galets.blend](../ASSETS_3D_READY/Water/ruisseau_rapide_galets.blend) | Modules hydrologiques historiques, entrée 71, Git d12cd55 |
| Pack 3D 72 | Water | [ruisseau_remous_bloc.blend](../ASSETS_3D_READY/Water/ruisseau_remous_bloc.blend) | Modules hydrologiques historiques, entrée 72, Git d12cd55 |
| Pack 3D 73 | Water | [cascade_haute_4m.blend](../ASSETS_3D_READY/Water/cascade_haute_4m.blend) | Modules hydrologiques historiques, entrée 73, Git d12cd55 |
| Pack 3D 74 | Water | [cascade_en_gradins.blend](../ASSETS_3D_READY/Water/cascade_en_gradins.blend) | Modules hydrologiques historiques, entrée 74, Git d12cd55 |
| Pack 3D 75 | Water | [bassin_calme_reception.blend](../ASSETS_3D_READY/Water/bassin_calme_reception.blend) | Modules hydrologiques historiques, entrée 75, Git d12cd55 |
| Pack 3D 76 | Water | [section_ruisseau_cascade_bassin.blend](../ASSETS_3D_READY/Water/section_ruisseau_cascade_bassin.blend) | Modules hydrologiques historiques, entrée 76, Git d12cd55 |
| Pack 3D 01 | Wildlife | [ours_brun.blend](../ASSETS_3D_READY/Wildlife/ours_brun.blend) | Pack 3D original, entrée 01, Git c4a0c38 |
| Pack 3D 02 | Wildlife | [bison_europe.blend](../ASSETS_3D_READY/Wildlife/bison_europe.blend) | Pack 3D original, entrée 02, Git c4a0c38 |
| Pack 3D 03 | Wildlife | [cerf_elaphe.blend](../ASSETS_3D_READY/Wildlife/cerf_elaphe.blend) | Pack 3D original, entrée 03, Git c4a0c38 |
| Pack 3D 04 | Wildlife | [biche_chevreuil.blend](../ASSETS_3D_READY/Wildlife/biche_chevreuil.blend) | Pack 3D original, entrée 04, Git c4a0c38 |
| Pack 3D 05 | Wildlife | [loup_gris.blend](../ASSETS_3D_READY/Wildlife/loup_gris.blend) | Pack 3D original, entrée 05, Git c4a0c38 |
| Pack 3D 06 | Wildlife | [sanglier.blend](../ASSETS_3D_READY/Wildlife/sanglier.blend) | Pack 3D original, entrée 06, Git c4a0c38 |
| Pack 3D 07 | Wildlife | [renard_roux.blend](../ASSETS_3D_READY/Wildlife/renard_roux.blend) | Pack 3D original, entrée 07, Git c4a0c38 |
| Pack 3D 08 | Wildlife | [blaireau.blend](../ASSETS_3D_READY/Wildlife/blaireau.blend) | Pack 3D original, entrée 08, Git c4a0c38 |
| Pack 3D 09 | Wildlife | [loutre.blend](../ASSETS_3D_READY/Wildlife/loutre.blend) | Pack 3D original, entrée 09, Git c4a0c38 |
| Pack 3D 10 | Wildlife | [castor.blend](../ASSETS_3D_READY/Wildlife/castor.blend) | Pack 3D original, entrée 10, Git c4a0c38 |
| Pack 3D 11 | Wildlife | [chat_forestier.blend](../ASSETS_3D_READY/Wildlife/chat_forestier.blend) | Pack 3D original, entrée 11, Git c4a0c38 |
| Pack 3D 12 | Wildlife | [martre_des_pins.blend](../ASSETS_3D_READY/Wildlife/martre_des_pins.blend) | Pack 3D original, entrée 12, Git c4a0c38 |
| Pack 3D 13 | Wildlife | [lievre.blend](../ASSETS_3D_READY/Wildlife/lievre.blend) | Pack 3D original, entrée 13, Git c4a0c38 |
| Pack 3D 14 | Wildlife | [ecureuil_roux.blend](../ASSETS_3D_READY/Wildlife/ecureuil_roux.blend) | Pack 3D original, entrée 14, Git c4a0c38 |
| Pack 3D 15 | Wildlife | [herisson.blend](../ASSETS_3D_READY/Wildlife/herisson.blend) | Pack 3D original, entrée 15, Git c4a0c38 |
| Pack 3D 16 | Wildlife | [chouette_hulotte.blend](../ASSETS_3D_READY/Wildlife/chouette_hulotte.blend) | Pack 3D original, entrée 16, Git c4a0c38 |
| Pack 3D 17 | Wildlife | [chouette_effraie.blend](../ASSETS_3D_READY/Wildlife/chouette_effraie.blend) | Pack 3D original, entrée 17, Git c4a0c38 |

La source initiale de fougère mâle, le témoin WAT-048 antérieur à l’aperçu, les bakes et les études de vallée restent dans leurs emplacements historiques. Le grizzly récupéré dans Git LFS attend le contrôle de ses relations de simulation dans sa version Blender.

## Bibliothèque florale Blender

La bibliothèque réunit 68 taxons au stade fleuri. Les sources sont autonomes et chaque fichier contient un modèle à instancier depuis le navigateur d’assets Blender. Les modèles s’ouvrent sur EVORIA_PREVIEW.

Le périmètre couvre les 30 entrées du [catalogue Fleurs](art/vegetation/PROMPTS_FLORE_EVORIA/fleurs/README.md), les couvre-sols, les autres herbacées à floraison documentée et les fleurs de berge ou aquatiques examinées au stade fleuri. Les [fiches botaniques](../.agents/skills/evoria-advanced-forest-flora-engineering/references/catalog-index.md) gardent les références et les inconnues de terrain.

Les géométries et matières ajoutées à cette bibliothèque sont des créations EVORIA. Le HDRI de revue studio.exr livré avec Blender est emballé dans les nouveaux modèles. Les photographies botaniques restent des références de consultation.

### Fleurs du catalogue principal

| Taxon | Source Blender | États et fiche botanique |
| --- | --- | --- |
| Anémone sylvie (*Anemone nemorosa*) | [FLORA_ANEMONE_NEMOROSA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_ANEMONE_NEMOROSA_01.blend) | Floraison, bouton. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-anemone-nemorosa.md) |
| Violette des bois (*Viola reichenbachiana*) | [FLORA_VIOLA_REICHENBACHIANA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_VIOLA_REICHENBACHIANA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-viola-reichenbachiana.md) |
| Violette odorante (*Viola odorata*) | [FLORA_VIOLA_ODORATA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_VIOLA_ODORATA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-viola-odorata.md) |
| Jacinthe des bois (*Hyacinthoides non-scripta*) | [FLORA_HYACINTHOIDES_NON_SCRIPTA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_HYACINTHOIDES_NON_SCRIPTA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-hyacinthoides-non-scripta.md) |
| Muguet (*Convallaria majalis*) | [FLORA_CONVALLARIA_MAJALIS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CONVALLARIA_MAJALIS_01.blend) | Floraison, fructification. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-convallaria-majalis.md) |
| Ail des ours (*Allium ursinum*) | [FLORA_ALLIUM_URSINUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_ALLIUM_URSINUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-allium-ursinum.md) |
| Primevère élevée (*Primula elatior*) | [FLORA_PRIMULA_ELATIOR_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_PRIMULA_ELATIOR_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-primula-elatior.md) |
| Primevère acaule (*Primula vulgaris*) | [FLORA_PRIMULA_VULGARIS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_PRIMULA_VULGARIS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-primula-vulgaris.md) |
| Circée de Paris (*Circaea lutetiana*) | [FLORA_CIRCAEA_LUTETIANA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CIRCAEA_LUTETIANA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-circaea-lutetiana.md) |
| Lamier jaune (*Lamium galeobdolon*) | [FLORA_LAMIUM_GALEOBDOLON_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LAMIUM_GALEOBDOLON_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-lamium-galeobdolon.md) |
| Stellaire holostée (*Stellaria holostea*) | [FLORA_STELLARIA_HOLOSTEA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_STELLARIA_HOLOSTEA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-stellaria-holostea.md) |
| Épipactis à larges feuilles (*Epipactis helleborine*) | [FLORA_EPIPACTIS_HELLEBORINE_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_EPIPACTIS_HELLEBORINE_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-epipactis-helleborine.md) |
| Néottie nid-d’oiseau (*Neottia nidus-avis*) | [FLORA_NEOTTIA_NIDUS_AVIS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_NEOTTIA_NIDUS_AVIS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-neottia-nidus-avis.md) |
| Digitale pourpre (*Digitalis purpurea*) | [FLORA_DIGITALIS_PURPUREA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_DIGITALIS_PURPUREA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-digitalis-purpurea.md) |
| Épilobe en épi (*Chamaenerion angustifolium*) | [FLORA_CHAMAENERION_ANGUSTIFOLIUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CHAMAENERION_ANGUSTIFOLIUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-chamaenerion-angustifolium.md) |
| Compagnon rouge (*Silene dioica*) | [FLORA_SILENE_DIOICA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_SILENE_DIOICA_01.blend) | Floraison, fructification. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-silene-dioica.md) |
| Marguerite commune (*Leucanthemum vulgare*) | [FLORA_LEUCANTHEMUM_VULGARE_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LEUCANTHEMUM_VULGARE_01.blend) | Végétatif, bouton, floraison, état tardif. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-leucanthemum-vulgare.md) |
| Achillée millefeuille (*Achillea millefolium*) | [FLORA_ACHILLEA_MILLEFOLIUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_ACHILLEA_MILLEFOLIUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-achillea-millefolium.md) |
| Centaurée jacée (*Centaurea jacea*) | [FLORA_CENTAUREA_JACEA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CENTAUREA_JACEA_01.blend) | Végétatif, bouton, floraison, état tardif. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-centaurea-jacea.md) |
| Trèfle des prés (*Trifolium pratense*) | [FLORA_TRIFOLIUM_PRATENSE_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_TRIFOLIUM_PRATENSE_01.blend) | Végétatif, bouton, floraison, état tardif. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-trifolium-pratense.md) |
| Trèfle blanc (*Trifolium repens*) | [FLORA_TRIFOLIUM_REPENS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_TRIFOLIUM_REPENS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-trifolium-repens.md) |
| Lotier corniculé (*Lotus corniculatus*) | [FLORA_LOTUS_CORNICULATUS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LOTUS_CORNICULATUS_01.blend) | Végétatif, bouton, floraison, état tardif. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-lotus-corniculatus.md) |
| Campanule à feuilles d’ortie (*Campanula trachelium*) | [FLORA_CAMPANULA_TRACHELIUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CAMPANULA_TRACHELIUM_01.blend) | Végétatif, bouton, floraison, état tardif. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-campanula-trachelium.md) |
| Millepertuis perforé (*Hypericum perforatum*) | [FLORA_HYPERICUM_PERFORATUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_HYPERICUM_PERFORATUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-hypericum-perforatum.md) |
| Géranium herbe-à-Robert (*Geranium robertianum*) | [FLORA_GERANIUM_ROBERTIANUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_GERANIUM_ROBERTIANUM_01.blend) | Floraison, fructification. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-geranium-robertianum.md) |
| Pissenlit (complexe) (*Taraxacum officinale agg.*) | [FLORA_TARAXACUM_OFFICINALE_AGG_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_TARAXACUM_OFFICINALE_AGG_01.blend) | Floraison, bouton, aigrettes. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-taraxacum-officinale-agg.md) |
| Centaurée noire (*Centaurea nigra*) | [FLORA_CENTAUREA_NIGRA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CENTAUREA_NIGRA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-centaurea-nigra.md) |
| Saxifrage granulée (*Saxifraga granulata*) | [FLORA_SAXIFRAGA_GRANULATA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_SAXIFRAGA_GRANULATA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-saxifraga-granulata.md) |
| Brunelle commune (*Prunella vulgaris*) | [FLORA_PRUNELLA_VULGARIS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_PRUNELLA_VULGARIS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-prunella-vulgaris.md) |
| Centaurée scabieuse (*Centaurea scabiosa*) | [FLORA_CENTAUREA_SCABIOSA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CENTAUREA_SCABIOSA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-centaurea-scabiosa.md) |

### Plantes basses et couvre-sols

| Taxon | Source Blender | États et fiche botanique |
| --- | --- | --- |
| Oxalide petite-oseille (*Oxalis acetosella*) | [FLORA_OXALIS_ACETOSELLA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_OXALIS_ACETOSELLA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-oxalis-acetosella.md) |
| Gaillet odorant (*Galium odoratum*) | [FLORA_GALIUM_ODORATUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_GALIUM_ODORATUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-galium-odoratum.md) |
| Parisette à quatre feuilles (*Paris quadrifolia*) | [FLORA_PARIS_QUADRIFOLIA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_PARIS_QUADRIFOLIA_01.blend) | Floraison, fructification. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-paris-quadrifolia.md) |
| Bugle rampante (*Ajuga reptans*) | [FLORA_AJUGA_REPTANS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_AJUGA_REPTANS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-ajuga-reptans.md) |
| Lysimaque des bois (*Lysimachia nemorum*) | [FLORA_LYSIMACHIA_NEMORUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LYSIMACHIA_NEMORUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-lysimachia-nemorum.md) |
| Fraisier des bois (*Fragaria vesca*) | [FLORA_FRAGARIA_VESCA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_FRAGARIA_VESCA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-fragaria-vesca.md) |
| Petite pervenche (*Vinca minor*) | [FLORA_VINCA_MINOR_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_VINCA_MINOR_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/05-climbers-creepers/flora-vinca-minor.md) |
| Lierre terrestre (*Glechoma hederacea*) | [FLORA_GLECHOMA_HEDERACEA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_GLECHOMA_HEDERACEA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/05-climbers-creepers/flora-glechoma-hederacea.md) |
| Orpin blanc (*Sedum album*) | [FLORA_SEDUM_ALBUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_SEDUM_ALBUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-sedum-album.md) |
| Orpin âcre (*Sedum acre*) | [FLORA_SEDUM_ACRE_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_SEDUM_ACRE_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-sedum-acre.md) |
| Joubarbe des toits (*Sempervivum tectorum*) | [FLORA_SEMPERVIVUM_TECTORUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_SEMPERVIVUM_TECTORUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-sempervivum-tectorum.md) |
| Thym faux pouliot (*Thymus pulegioides*) | [FLORA_THYMUS_PULEGIOIDES_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_THYMUS_PULEGIOIDES_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-thymus-pulegioides.md) |
| Petite oseille (*Rumex acetosella*) | [FLORA_RUMEX_ACETOSELLA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_RUMEX_ACETOSELLA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-rumex-acetosella.md) |
| Épervière piloselle (*Pilosella officinarum*) | [FLORA_PILOSELLA_OFFICINARUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_PILOSELLA_OFFICINARUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/09-rock-summit-plants/flora-pilosella-officinarum.md) |

### Autres herbacées en floraison

| Taxon | Source Blender | États et fiche botanique |
| --- | --- | --- |
| Sceau-de-Salomon multiflore (*Polygonatum multiflorum*) | [FLORA_POLYGONATUM_MULTIFLORUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_POLYGONATUM_MULTIFLORUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/02-forest-herbs/flora-polygonatum-multiflorum.md) |
| Ortie dioïque (*Urtica dioica*) | [FLORA_URTICA_DIOICA_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_URTICA_DIOICA_BLOCKOUT_01.blend) | Floraison femelle. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-urtica-dioica.md) |
| Grande oseille (*Rumex acetosa*) | [FLORA_RUMEX_ACETOSA_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_RUMEX_ACETOSA_BLOCKOUT_01.blend) | Rosette, floraison femelle, valves mûres. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/06-meadow-edge-flowers/flora-rumex-acetosa.md) |

### Berges et plantes aquatiques

| Taxon | Source Blender | États et fiche botanique |
| --- | --- | --- |
| Iris des marais (*Iris pseudacorus*) | [FLORA_IRIS_PSEUDACORUS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_IRIS_PSEUDACORUS_01.blend) | Floraison, bouton. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-iris-pseudacorus.md) |
| Populage des marais (*Caltha palustris*) | [FLORA_CALTHA_PALUSTRIS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CALTHA_PALUSTRIS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-caltha-palustris.md) |
| Reine-des-prés (*Filipendula ulmaria*) | [FLORA_FILIPENDULA_ULMARIA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_FILIPENDULA_ULMARIA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-filipendula-ulmaria.md) |
| Menthe aquatique (*Mentha aquatica*) | [FLORA_MENTHA_AQUATICA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_MENTHA_AQUATICA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-mentha-aquatica.md) |
| Myosotis des marais (*Myosotis scorpioides*) | [FLORA_MYOSOTIS_SCORPIOIDES_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_MYOSOTIS_SCORPIOIDES_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-myosotis-scorpioides.md) |
| Salicaire commune (*Lythrum salicaria*) | [FLORA_LYTHRUM_SALICARIA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LYTHRUM_SALICARIA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-lythrum-salicaria.md) |
| Eupatoire chanvrine (*Eupatorium cannabinum*) | [FLORA_EUPATORIUM_CANNABINUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_EUPATORIUM_CANNABINUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-eupatorium-cannabinum.md) |
| Angélique des bois (*Angelica sylvestris*) | [FLORA_ANGELICA_SYLVESTRIS_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_ANGELICA_SYLVESTRIS_BLOCKOUT_01.blend) | Jeune feuillé, floraison, fructification partielle. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-angelica-sylvestris.md) |
| Épilobe hirsute (*Epilobium hirsutum*) | [FLORA_EPILOBIUM_HIRSUTUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_EPILOBIUM_HIRSUTUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-epilobium-hirsutum.md) |
| Lysimaque commune (*Lysimachia vulgaris*) | [FLORA_LYSIMACHIA_VULGARIS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LYSIMACHIA_VULGARIS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-lysimachia-vulgaris.md) |
| Lysimaque nummulaire (*Lysimachia nummularia*) | [FLORA_LYSIMACHIA_NUMMULARIA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_LYSIMACHIA_NUMMULARIA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-lysimachia-nummularia.md) |
| Cardamine amère (*Cardamine amara*) | [FLORA_CARDAMINE_AMARA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CARDAMINE_AMARA_01.blend) | Floraison, fructification. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-cardamine-amara.md) |
| Cresson de fontaine (*Nasturtium officinale*) | [FLORA_NASTURTIUM_OFFICINALE_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_NASTURTIUM_OFFICINALE_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/07-riparian-wetlands/flora-nasturtium-officinale.md) |
| Sagittaire à feuilles en flèche (*Sagittaria sagittifolia*) | [FLORA_SAGITTARIA_SAGITTIFOLIA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_SAGITTARIA_SAGITTIFOLIA_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-sagittaria-sagittifolia.md) |
| Nénuphar blanc (*Nymphaea alba*) | [FLORA_NYMPHAEA_ALBA_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_NYMPHAEA_ALBA_01.blend) | Floraison, semi-ouverte. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-nymphaea-alba.md) |
| Nénuphar jaune (*Nuphar lutea*) | [FLORA_NUPHAR_LUTEA_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_NUPHAR_LUTEA_BLOCKOUT_01.blend) | Floraison adulte et vues d’inspection. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-nuphar-lutea.md) |
| Potamot nageant (*Potamogeton natans*) | [FLORA_POTAMOGETON_NATANS_BLOCKOUT_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_POTAMOGETON_NATANS_BLOCKOUT_01.blend) | Jeune immergé, boutons, floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-potamogeton-natans.md) |
| Renoncule flottante (*Ranunculus fluitans*) | [FLORA_RANUNCULUS_FLUITANS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_RANUNCULUS_FLUITANS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-ranunculus-fluitans.md) |
| Potamot crépu (*Potamogeton crispus*) | [FLORA_POTAMOGETON_CRISPUS_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_POTAMOGETON_CRISPUS_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-potamogeton-crispus.md) |
| Myriophylle en épi (*Myriophyllum spicatum*) | [FLORA_MYRIOPHYLLUM_SPICATUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_MYRIOPHYLLUM_SPICATUM_01.blend) | Floraison. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-myriophyllum-spicatum.md) |
| Cornifle immergé (*Ceratophyllum demersum*) | [FLORA_CERATOPHYLLUM_DEMERSUM_01.blend](../ASSETS_3D_READY/Plants/Fleurs/FLORA_CERATOPHYLLUM_DEMERSUM_01.blend) | Floraison, fructification. [Fiche](../.agents/skills/evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-ceratophyllum-demersum.md) |

## Bibliothèque géologique Blender

Les 152 références du [catalogue](../EVORIA_CATALOGUE_GEOLOGIE_152.md) disposent chacune d’une source Blender autonome en `MODEL_ONLY`. Les fichiers s’ouvrent sur `EVORIA_PREVIEW`. La collection d’asset contient le modèle, ses matériaux et ses composants réutilisables.

Les nouvelles sculptures et matières procédurales sont des créations EVORIA. Le studio de revue utilise une carte CC0 de Blender. Les modèles et variantes de GEO-077 et GEO-081 sont repris des sources EVORIA existantes. Les végétaux de GEO-149 et GEO-152 proviennent de la [bibliothèque florale Blender](#bibliothèque-florale-blender).

### Roches magmatiques

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-001 — Granite à grain moyen | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-001-medium-grained-granite.blend) | Coupe fraîche | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-001-medium-grained-granite/README.md) |
| GEO-002 — Granite à gros grains | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-002-coarse-grained-granite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-002-coarse-grained-granite/README.md) |
| GEO-003 — Granite rose | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-003-pink-granite.blend) | Cortex plus altéré | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-003-pink-granite/README.md) |
| GEO-004 — Granodiorite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-004-granodiorite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-004-granodiorite/README.md) |
| GEO-005 — Diorite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-005-diorite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-005-diorite/README.md) |
| GEO-006 — Gabbro | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-006-gabbro.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-006-gabbro/README.md) |
| GEO-007 — Tonalite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-007-tonalite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-007-tonalite/README.md) |
| GEO-008 — Pegmatite granitique | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-008-granitic-pegmatite.blend) | Coupe du filon | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-008-granitic-pegmatite/README.md) |
| GEO-009 — Aplite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-009-aplite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-009-aplite/README.md) |
| GEO-010 — Basalte compact | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-010-compact-basalt.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-010-compact-basalt/README.md) |
| GEO-011 — Basalte vacuolaire | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-011-vesicular-basalt.blend) | Vésicules plus denses | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-011-vesicular-basalt/README.md) |
| GEO-012 — Andésite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-012-andesite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-012-andesite/README.md) |
| GEO-013 — Dacite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-013-dacite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-013-dacite/README.md) |
| GEO-014 — Rhyolite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-014-rhyolite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-014-rhyolite/README.md) |
| GEO-015 — Dolérite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-015-dolerite-diabase.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-015-dolerite-diabase/README.md) |
| GEO-016 — Obsidienne | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-016-obsidian.blend) | Éclat conchoïdal | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-016-obsidian/README.md) |
| GEO-017 — Pierre ponce | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-017-pumice.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-017-pumice/README.md) |
| GEO-018 — Scorie volcanique | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-018-volcanic-scoria.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/01-igneous/GEO-018-volcanic-scoria/README.md) |

### Roches sédimentaires

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-019 — Calcaire compact | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-019-compact-limestone.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-019-compact-limestone/README.md) |
| GEO-020 — Calcaire oolithique | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-020-oolitic-limestone.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-020-oolitic-limestone/README.md) |
| GEO-021 — Calcaire coquillier | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-021-shelly-limestone.blend) | Coupe bioclastique | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-021-shelly-limestone/README.md) |
| GEO-022 — Calcaire dolomitique | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-022-dolomitic-limestone.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-022-dolomitic-limestone/README.md) |
| GEO-023 — Dolomie | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-023-dolostone-dolomite-rock.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-023-dolostone-dolomite-rock/README.md) |
| GEO-024 — Craie | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-024-chalk.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-024-chalk/README.md) |
| GEO-025 — Marne | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-025-marl.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-025-marl/README.md) |
| GEO-026 — Grès quartzique | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-026-quartz-sandstone.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-026-quartz-sandstone/README.md) |
| GEO-027 — Grès ferrugineux | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-027-ferruginous-sandstone.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-027-ferruginous-sandstone/README.md) |
| GEO-028 — Grès arkosique | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-028-arkosic-sandstone.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-028-arkosic-sandstone/README.md) |
| GEO-029 — Grès à stratification oblique | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-029-cross-bedded-sandstone.blend) | Coupe des lits obliques | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-029-cross-bedded-sandstone/README.md) |
| GEO-030 — Conglomérat à galets | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-030-pebble-conglomerate.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-030-pebble-conglomerate/README.md) |
| GEO-031 — Brèche sédimentaire | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-031-sedimentary-breccia.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-031-sedimentary-breccia/README.md) |
| GEO-032 — Siltite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-032-siltstone.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-032-siltstone/README.md) |
| GEO-033 — Argilite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-033-argillite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-033-argillite/README.md) |
| GEO-034 — Silex | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-034-flint.blend) | Cassure fraîche | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-034-flint/README.md) |
| GEO-035 — Tuf calcaire | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-035-calcareous-tufa.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-035-calcareous-tufa/README.md) |
| GEO-036 — Travertin | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-036-travertine.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/02-sedimentary/GEO-036-travertine/README.md) |

### Roches métamorphiques

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-037 — Gneiss rubané | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-037-banded-gneiss.blend) | Coupe de la foliation | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-037-banded-gneiss/README.md) |
| GEO-038 — Orthogneiss | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-038-orthogneiss.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-038-orthogneiss/README.md) |
| GEO-039 — Gneiss œillé | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-039-augen-gneiss.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-039-augen-gneiss/README.md) |
| GEO-040 — Migmatite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-040-migmatite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-040-migmatite/README.md) |
| GEO-041 — Micaschiste | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-041-mica-schist.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-041-mica-schist/README.md) |
| GEO-042 — Schiste chloriteux | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-042-chlorite-schist.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-042-chlorite-schist/README.md) |
| GEO-043 — Schiste ardoisier | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-043-slate.blend) | Plaquette clivée | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-043-slate/README.md) |
| GEO-044 — Phyllade | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-044-phyllite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-044-phyllite/README.md) |
| GEO-045 — Quartzite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-045-quartzite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-045-quartzite/README.md) |
| GEO-046 — Marbre | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-046-marble.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-046-marble/README.md) |
| GEO-047 — Amphibolite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-047-amphibolite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-047-amphibolite/README.md) |
| GEO-048 — Serpentinite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-048-serpentinite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-048-serpentinite/README.md) |
| GEO-049 — Cornéenne | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-049-hornfels.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-049-hornfels/README.md) |
| GEO-050 — Métaconglomérat | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-050-metaconglomerate.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/03-metamorphic/GEO-050-metaconglomerate/README.md) |

### Minéraux, filons et concrétions

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-051 — Quartz laiteux | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-051-milky-quartz.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-051-milky-quartz/README.md) |
| GEO-052 — Quartz translucide | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-052-translucent-quartz.blend) | Éclat mince | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-052-translucent-quartz/README.md) |
| GEO-053 — Quartz fumé | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-053-smoky-quartz.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-053-smoky-quartz/README.md) |
| GEO-054 — Feldspath potassique | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-054-potassium-feldspar-k-feldspar.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-054-potassium-feldspar-k-feldspar/README.md) |
| GEO-055 — Plagioclase | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-055-plagioclase.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-055-plagioclase/README.md) |
| GEO-056 — Muscovite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-056-muscovite.blend) | Feuillets superposés | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-056-muscovite/README.md) |
| GEO-057 — Biotite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-057-biotite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-057-biotite/README.md) |
| GEO-058 — Calcite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-058-calcite.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-058-calcite/README.md) |
| GEO-059 — Veine de quartz | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-059-quartz-vein.blend) | Coupe du filon | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-059-quartz-vein/README.md) |
| GEO-060 — Veine de calcite | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-060-calcite-vein.blend) | Coupe du filon | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-060-calcite-vein/README.md) |
| GEO-061 — Concrétion ferrugineuse | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-061-ferruginous-concretion.blend) | Coupe du nodule | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-061-ferruginous-concretion/README.md) |
| GEO-062 — Nodule de silex à cortex | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-062-cortex-bearing-flint-nodule.blend) | Coupe du cortex | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/04-minerals-veins/GEO-062-cortex-bearing-flint-nodule/README.md) |

### Blocs forestiers et morphologies

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-063 — Bloc anguleux isolé | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-063-isolated-angular-block.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-063-isolated-angular-block/README.md) |
| GEO-064 — Bloc subanguleux | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-064-subangular-block.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-064-subangular-block/README.md) |
| GEO-065 — Bloc subarrondi | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-065-subrounded-block.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-065-subrounded-block/README.md) |
| GEO-066 — Bloc arrondi d'altération | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-066-spheroidally-weathered-corestone.blend) | Coupe de l’écorce d’altération | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-066-spheroidally-weathered-corestone/README.md) |
| GEO-067 — Bloc tabulaire | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-067-tabular-block.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-067-tabular-block/README.md) |
| GEO-068 — Bloc allongé | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-068-elongated-block.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-068-elongated-block/README.md) |
| GEO-069 — Bloc fendu en deux | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-069-split-boulder.blend) | Diaclase resserrée | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-069-split-boulder/README.md) |
| GEO-070 — Bloc à fissures profondes | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-070-deeply-fissured-boulder.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-070-deeply-fissured-boulder/README.md) |
| GEO-071 — Bloc à veine traversante | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-071-cross-veined-block.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-071-cross-veined-block/README.md) |
| GEO-072 — Bloc à patine altérée | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-072-weathering-rind-block.blend) | Cassure fraîche | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-072-weathering-rind-block/README.md) |
| GEO-073 — Bloc semi-enterré | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-073-partly-buried-block.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-073-partly-buried-block/README.md) |
| GEO-074 — Bloc sous racines | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-074-root-contact-boulder.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-074-root-contact-boulder/README.md) |
| GEO-075 — Amas de blocs imbriqués | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-075-interlocking-boulder-cluster.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-075-interlocking-boulder-cluster/README.md) |
| GEO-076 — Rocher repère monumental | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-076-monumental-landmark-rock.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/05-forest-boulders/GEO-076-monumental-landmark-rock/README.md) |

### Galets, cailloux et lits de rivière

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-077 — Petit galet siliceux | [.blend](../ASSETS_3D_READY/Rocks/GEO077_SmallSiliceousPebble.blend) | Trois formes d’origine (subarrondi avec pan, trapu usé, quartzifère) | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-077-small-siliceous-pebble/README.md) |
| GEO-078 — Galet moyen aplati | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-078-medium-flattened-pebble.blend) | Forme plus aplatie | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-078-medium-flattened-pebble/README.md) |
| GEO-079 — Galet ovoïde | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-079-ovoid-pebble.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-079-ovoid-pebble/README.md) |
| GEO-080 — Galet allongé | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-080-elongated-pebble.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-080-elongated-pebble/README.md) |
| GEO-081 — Galet à bande de quartz | [.blend](../ASSETS_3D_READY/Rocks/GEO081_QuartzVeinedPebble.blend) | Trois filons d’origine (oblique, bifurqué, largeur variable) | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-081-quartz-veined-pebble/README.md) |
| GEO-082 — Galet gneissique rubané | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-082-banded-gneiss-pebble.blend) | Cassure fraîche | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-082-banded-gneiss-pebble/README.md) |
| GEO-083 — Galet calcaire clair | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-083-pale-limestone-pebble.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-083-pale-limestone-pebble/README.md) |
| GEO-084 — Galet sombre compact | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-084-compact-dark-pebble.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-084-compact-dark-pebble/README.md) |
| GEO-085 — Gros caillou de torrent | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-085-coarse-torrent-cobble.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-085-coarse-torrent-cobble/README.md) |
| GEO-086 — Bloc de rivière émoussé | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-086-rounded-river-boulder.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-086-rounded-river-boulder/README.md) |
| GEO-087 — Pierre de gué | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-087-natural-ford-stepping-stone.blend) | Galet plus émergent | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-087-natural-ford-stepping-stone/README.md) |
| GEO-088 — Galet fracturé | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-088-fractured-pebble.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-088-fractured-pebble/README.md) |
| GEO-089 — Groupe de galets imbriqués | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-089-imbricated-pebble-group.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-089-imbricated-pebble-group/README.md) |
| GEO-090 — Lit de galets enchâssés | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-090-embedded-pebble-bed.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-090-embedded-pebble-bed/README.md) |

### Graviers, gravillons et grains

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-091 — Granules 2–4 mm | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-091-granules-2-4-mm.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-091-granules-2-4-mm/README.md) |
| GEO-092 — Gravillon fin 4–8 mm | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-092-fine-gravel-4-8-mm.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-092-fine-gravel-4-8-mm/README.md) |
| GEO-093 — Gravillon moyen 8–16 mm | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-093-medium-gravel-8-16-mm.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-093-medium-gravel-8-16-mm/README.md) |
| GEO-094 — Gravier grossier 16–32 mm | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-094-coarse-gravel-16-32-mm.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md) |
| GEO-095 — Gravier très grossier 32–64 mm | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-095-very-coarse-gravel-32-64-mm.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-095-very-coarse-gravel-32-64-mm/README.md) |
| GEO-096 — Gravier anguleux local | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-096-local-angular-gravel.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-096-local-angular-gravel/README.md) |
| GEO-097 — Gravier subarrondi | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-097-subrounded-gravel.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-097-subrounded-gravel/README.md) |
| GEO-098 — Gravier mélangé à terre | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-098-gravel-mixed-with-soil.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-098-gravel-mixed-with-soil/README.md) |
| GEO-099 — Gravier mêlé au sable | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-099-sand-matrix-gravel.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-099-sand-matrix-gravel/README.md) |
| GEO-100 — Gravier à fines argileuses | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-100-clayey-matrix-gravel.blend) | Matrice humide | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-100-clayey-matrix-gravel/README.md) |
| GEO-101 — Éclats de schiste | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-101-slate-chips.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-101-slate-chips/README.md) |
| GEO-102 — Arène granitique graveleuse | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-102-gravelly-granitic-grus.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/07-gravel/GEO-102-gravelly-granitic-grus/README.md) |

### Sols forestiers et horizons

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-103 — Litière feuillue fraîche | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-103-fresh-broadleaf-litter.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-103-fresh-broadleaf-litter/README.md) |
| GEO-104 — Litière d'aiguilles | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-104-conifer-needle-litter.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-104-conifer-needle-litter/README.md) |
| GEO-105 — Litière fragmentée | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-105-fragmented-forest-litter.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-105-fragmented-forest-litter/README.md) |
| GEO-106 — Humus forestier sombre | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-106-dark-forest-humus-rich-surface.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md) |
| GEO-107 — Sol à humus de type mull | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-107-mull-humus-form.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-107-mull-humus-form/README.md) |
| GEO-108 — Sol à humus de type moder | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-108-moder-humus-form.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-108-moder-humus-form/README.md) |
| GEO-109 — Sol à humus de type mor | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-109-mor-humus-form.blend) | Couche organique épaissie | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-109-mor-humus-form/README.md) |
| GEO-110 — Horizon A organo-minéral | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-110-organo-mineral-a-horizon.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) |
| GEO-111 — Horizon E éluvial | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-111-eluvial-e-horizon.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-111-eluvial-e-horizon/README.md) |
| GEO-112 — Horizon B d'accumulation ou transformation | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-112-b-horizon-of-accumulation-or-alteration.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-112-b-horizon-of-accumulation-or-alteration/README.md) |
| GEO-113 — Horizon C altéré | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-113-weathered-c-horizon.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-113-weathered-c-horizon/README.md) |
| GEO-114 — Sol sableux forestier | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-114-sandy-forest-soil.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-114-sandy-forest-soil/README.md) |
| GEO-115 — Sol limoneux forestier | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-115-silty-forest-soil.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-115-silty-forest-soil/README.md) |
| GEO-116 — Sol argileux forestier | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-116-clayey-forest-soil.blend) | Argile plus sèche | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/08-forest-soils/GEO-116-clayey-forest-soil/README.md) |

### Sentiers et surfaces de transition

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-117 — Sentier de terre tassée | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-117-compacted-earth-trail.blend) | Passage humide | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-117-compacted-earth-trail/README.md) |
| GEO-118 — Sentier de terre meuble | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-118-loose-earth-trail.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-118-loose-earth-trail/README.md) |
| GEO-119 — Sentier caillouteux naturel | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-119-natural-stony-trail.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-119-natural-stony-trail/README.md) |
| GEO-120 — Sentier de gravier diffus | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-120-diffuse-gravel-trail.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-120-diffuse-gravel-trail/README.md) |
| GEO-121 — Sentier à racines apparentes | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-121-trail-with-exposed-roots.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-121-trail-with-exposed-roots/README.md) |
| GEO-122 — Sentier à dalle affleurante | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-122-trail-over-exposed-bedrock-slab.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-122-trail-over-exposed-bedrock-slab/README.md) |
| GEO-123 — Sentier à ornière de ruissellement | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-123-runoff-rilled-trail.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-123-runoff-rilled-trail/README.md) |
| GEO-124 — Sentier boueux | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-124-muddy-trail.blend) | Surface plus sèche | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-124-muddy-trail/README.md) |
| GEO-125 — Sentier à empreintes anciennes | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-125-trail-with-weathered-footprints.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-125-trail-with-weathered-footprints/README.md) |
| GEO-126 — Bord de sentier herbe-terre | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-126-grass-to-earth-trail-edge.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-126-grass-to-earth-trail-edge/README.md) |
| GEO-127 — Bord de sentier gravier-litière | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-127-gravel-to-litter-trail-edge.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-127-gravel-to-litter-trail-edge/README.md) |
| GEO-128 — Raccourci roche-terre érodé | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-128-eroded-rock-to-soil-shortcut.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-128-eroded-rock-to-soil-shortcut/README.md) |

### Dépôts meubles, boues et sédiments

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-129 — Sable grossier | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-129-coarse-sand.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-129-coarse-sand/README.md) |
| GEO-130 — Sable fin | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-130-fine-sand.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-130-fine-sand/README.md) |
| GEO-131 — Limon alluvial | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-131-alluvial-silt-deposit.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-131-alluvial-silt-deposit/README.md) |
| GEO-132 — Vase organique | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-132-organic-mud.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-132-organic-mud/README.md) |
| GEO-133 — Boue argileuse | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-133-clay-rich-mud.blend) | Boue humide | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-133-clay-rich-mud/README.md) |
| GEO-134 — Dépôt mixte sable-gravier | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-134-mixed-sand-and-gravel-deposit.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md) |
| GEO-135 — Dépôt colluvial | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-135-colluvial-deposit.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-135-colluvial-deposit/README.md) |
| GEO-136 — Éboulis grossier | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-136-coarse-talus-scree.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-136-coarse-talus-scree/README.md) |
| GEO-137 — Dépôt de crue à débris | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-137-flood-debris-deposit.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-137-flood-debris-deposit/README.md) |
| GEO-138 — Tourbe | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-138-peat.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-138-peat/README.md) |

### Affleurements et reliefs modulaires

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-139 — Affleurement rocheux fracturé | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-139-jointed-bedrock-outcrop.blend) | Raccord de bord | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) |
| GEO-140 — Dalle de roche mère | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-140-exposed-bedrock-slab.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-140-exposed-bedrock-slab/README.md) |
| GEO-141 — Paroi de ravin | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-141-ravine-wall-kit.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-141-ravine-wall-kit/README.md) |
| GEO-142 — Corniche naturelle | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-142-natural-rock-overhang.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-142-natural-rock-overhang/README.md) |
| GEO-143 — Ledge de cascade (ressaut rocheux) | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-143-waterfall-bedrock-step.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) |
| GEO-144 — Fissure de résurgence | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-144-spring-emergence-fissure.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-144-spring-emergence-fissure/README.md) |
| GEO-145 — Berge érodée en coupe | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-145-cutbank-section.blend) | Pied de berge éboulé | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-145-cutbank-section/README.md) |
| GEO-146 — Talus rocheux de transition | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-146-rock-slope-transition-kit.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-146-rock-slope-transition-kit/README.md) |

### Interfaces naturelles et microhabitats

| Référence | Source Blender | Variante ou état complémentaire | Fiche |
|---|---|---|---|
| GEO-147 — Pierre à mousse en plaques | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-147-rock-with-patchy-moss.blend) | Couverture de mousse réduite | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-147-rock-with-patchy-moss/README.md) |
| GEO-148 — Pierre à lichens crustacés | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-148-rock-with-crustose-lichens.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-148-rock-with-crustose-lichens/README.md) |
| GEO-149 — Roche à végétation de fissure | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-149-rock-with-fissure-vegetation.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-149-rock-with-fissure-vegetation/README.md) |
| GEO-150 — Sol mêlé de brindilles et fragments d'écorce | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-150-forest-floor-with-twigs-and-bark-fragments.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-150-forest-floor-with-twigs-and-bark-fragments/README.md) |
| GEO-151 — Roche à dépôts minéraux de ruissellement | [.blend](../ASSETS_3D_READY/Rocks/Geologie/GEO-151-rock-with-mineral-runoff-deposits.blend) | — | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-151-rock-with-mineral-runoff-deposits/README.md) |
| GEO-152 — Patch de rive roche-gravier-végétation | [.blend](../ASSETS_3D_READY/Ground/Geologie/GEO-152-riparian-rock-gravel-vegetation-patch.blend) | Clastes plus enfouis | [Fiche](../.agents/skills/evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-152-riparian-rock-gravel-vegetation-patch/README.md) |

## Bibliothèque des sentiers naturels TRL

Les 152 modules de cette bibliothèque possèdent une source Blender éditable en MODEL_ONLY, un aperçu PREVIEW_SOIL, un axe métrique et les ports propres à leur géométrie. Les références TRL-001 à TRL-072 suivent le [catalogue TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/index.md). TRL-073 à TRL-152 constituent l’extension de production. Les références et les variantes de terrain se trouvent dans des fichiers distincts. Pour un placement, comparer les sections des ports et reprojeter les appuis après une retouche du relief.

TRL-058 présente un état statique de flaque avec une cote d’eau. TRL-070 livre la berge et le raccord terrestre. TRL-071 conserve le gué fermé jusqu’à la qualification WAT de la profondeur et du courant.

### Tracés et géométries · TRL-001 à TRL-012

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-001 — Sentier forestier ordinaire | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-001-forest-footpath.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-001/README.md) |
| TRL-002 — Trace pédestre étroite | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-002-narrow-foot-trace.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-002/README.md) |
| TRL-003 — Sentier de clairière | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-003-glade-trail.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-003/README.md) |
| TRL-004 — Chemin de sous-bois dense | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-004-deep-forest-track.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-004/README.md) |
| TRL-005 — Courbe gauche naturelle | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-005-natural-left-curve.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-005/README.md) |
| TRL-006 — Courbe droite naturelle | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-006-natural-right-curve.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-006/README.md) |
| TRL-007 — Sentier sinueux en S | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-007-s-shaped-trail.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-007/README.md) |
| TRL-008 — Montée douce forestière | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-008-gentle-forest-ascent.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-008/README.md) |
| TRL-009 — Montée en lacet | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-009-uphill-switchback.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-009/README.md) |
| TRL-010 — Contournement d'un arbre | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-010-tree-root-detour.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-010/README.md) |
| TRL-011 — Contournement d'un bloc rocheux | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-011-boulder-detour.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-011/README.md) |
| TRL-012 — Passage entre deux obstacles | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-012-pinched-obstacle-passage.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/01-layout/TRL-012/README.md) |

### Substrats et états · TRL-013 à TRL-024

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-013 — Terre brune tassée | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-013-compacted-brown-earth.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-013/README.md) |
| TRL-014 — Terre meuble friable | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-014-loose-friable-earth.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-014/README.md) |
| TRL-015 — Humus forestier sombre | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-015-dark-forest-humus.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-015/README.md) |
| TRL-016 — Terre sablo-limoneuse | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-016-sandy-silt-tread.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-016/README.md) |
| TRL-017 — Arène granitique | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-017-granitic-grus-trail.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-017/README.md) |
| TRL-018 — Terre limoneuse compacte | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-018-firm-silt-tread.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-018/README.md) |
| TRL-019 — Terre argileuse humide | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-019-moist-clay-tread.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-019/README.md) |
| TRL-020 — Sentier caillouteux naturel | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-020-naturally-stony-trail.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-020/README.md) |
| TRL-021 — Gravier diffus mêlé à la terre | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-021-diffuse-gravel-in-earth.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-021/README.md) |
| TRL-022 — Sentier à dalle affleurante | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-022-exposed-bedrock-crossing.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-022/README.md) |
| TRL-023 — Sol humide non saturé | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-023-moist-unsaturated-soil.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-023/README.md) |
| TRL-024 — Sentier boueux localisé | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-024-localized-trail-mud.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/02-substrates/TRL-024/README.md) |

### Granulats, racines et microdétails · TRL-025 à TRL-036

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-025 — Microagrégats de passage | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-025-tread-microaggregates.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-025/README.md) |
| TRL-026 — Grains minéraux fins | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-026-fine-mineral-grains.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-026/README.md) |
| TRL-027 — Petits gravillons enchâssés | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-027-embedded-fine-gravel.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-027/README.md) |
| TRL-028 — Mélange de gravillons moyens | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-028-mixed-medium-gravel.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-028/README.md) |
| TRL-029 — Pierres saillantes isolées | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-029-isolated-protruding-stones.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-029/README.md) |
| TRL-030 — Petits fragments rocheux anguleux | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-030-angular-rock-fragments.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-030/README.md) |
| TRL-031 — Radicelles superficielles | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-031-surface-rootlets.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-031/README.md) |
| TRL-032 — Racine apparente traversante | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-032-exposed-crossing-root.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-032/README.md) |
| TRL-033 — Réseau de racines partiellement enfouies | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-033-intermittent-root-network.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-033/README.md) |
| TRL-034 — Fragment d'écorce incorporé | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-034-embedded-bark-fragments.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-034/README.md) |
| TRL-035 — Brindilles fines de lisière | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-035-glade-edge-twigs.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-035/README.md) |
| TRL-036 — Litière piétinée et décomposée | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-036-trampled-decaying-litter.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/03-micro-details/TRL-036/README.md) |

### Bordures et transitions · TRL-037 à TRL-048

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-037 — Bord herbe-terre progressif | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-037-graded-grass-earth-shoulder.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-037/README.md) |
| TRL-038 — Bord gravier-litière | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-038-gravel-to-litter-border.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-038/README.md) |
| TRL-039 — Lisière d'herbe très dense | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-039-dense-grass-edge.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-039/README.md) |
| TRL-040 — Lisière de hautes herbes | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-040-tall-grass-edge.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-040/README.md) |
| TRL-041 — Bordure de fougères | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-041-fern-shoulder.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-041/README.md) |
| TRL-042 — Bordure fleurie naturelle | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-042-natural-flowering-edge.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-042/README.md) |
| TRL-043 — Bordure de mousse sur pierres | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-043-mossy-rock-shoulder.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-043/README.md) |
| TRL-044 — Bordure de bois mort | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-044-deadwood-shoulder.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-044/README.md) |
| TRL-045 — Bordure au pied d'un tronc | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-045-trunk-foot-shoulder.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-045/README.md) |
| TRL-046 — Bordure sur talus doux | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-046-gentle-bank-shoulder.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-046/README.md) |
| TRL-047 — Transition de clairière à sous-bois | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-047-clearing-to-woodland.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-047/README.md) |
| TRL-048 — Épaule irrégulière avec végétation résiduelle | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-048-irregular-residual-shoulder.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/04-edges/TRL-048/README.md) |

### Usure et drainage · TRL-049 à TRL-060

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-049 — Passage rare | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-049-rare-footfall.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-049/README.md) |
| TRL-050 — Passage régulier | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-050-regular-footfall.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-050/README.md) |
| TRL-051 — Passage fréquent | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-051-frequent-footfall.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-051/README.md) |
| TRL-052 — Sentier ancien en recolonisation | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-052-recolonizing-old-path.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-052/README.md) |
| TRL-053 — Empreintes anciennes discrètes | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-053-faded-footprints.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-053/README.md) |
| TRL-054 — Petite rigole longitudinale | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-054-longitudinal-drainage-rill.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-054/README.md) |
| TRL-055 — Ruissellement transversal | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-055-cross-slope-runoff.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-055/README.md) |
| TRL-056 — Dépôt derrière une pierre ou racine | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-056-lee-deposit-behind-stone.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-056/README.md) |
| TRL-057 — Microdépression humide | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-057-moist-microdepression.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-057/README.md) |
| TRL-058 — Flaque peu profonde sur chemin | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-058-shallow-puddle-interface.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-058/README.md) |
| TRL-059 — Raccourci roche-terre érodé | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-059-eroded-rock-earth-shortcut.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-059/README.md) |
| TRL-060 — État saisonnier froid | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-060-cold-season-trail.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/05-wear-drainage/TRL-060/README.md) |

### Raccords et assemblages · TRL-061 à TRL-072

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-061 — Raccord de deux tronçons droits | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-061-straight-to-straight-coupler.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-061/README.md) |
| TRL-062 — Raccord droit-courbe | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-062-straight-to-curve-coupler.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-062/README.md) |
| TRL-063 — Transition de largeur | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-063-walkable-width-transition.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-063/README.md) |
| TRL-064 — Transition de pente | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-064-grade-transition.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-064/README.md) |
| TRL-065 — Transition terre-gravier | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-065-soil-to-gravel-transition.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-065/README.md) |
| TRL-066 — Transition sec-humide | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-066-dry-to-moist-transition.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-066/README.md) |
| TRL-067 — Bifurcation en Y | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-067-natural-y-fork.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-067/README.md) |
| TRL-068 — Jonction latérale en T | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-068-lateral-t-junction.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-068/README.md) |
| TRL-069 — Élargissement naturel de passage | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-069-natural-passing-bay.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-069/README.md) |
| TRL-070 — Sentier au bord d'un ruisseau | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-070-streamside-trail.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-070/README.md) |
| TRL-071 — Interface de gué naturel | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-071-natural-ford-interface.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-071/README.md) |
| TRL-072 — Tronçon forestier maître | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-072-forest-trail-master.blend) | [Fiche TRL](../.agents/skills/evoria-advanced-natural-trails-engineering/references/catalog/06-connections/TRL-072/README.md) |

### Traces peu marquées · TRL-073 à TRL-080

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-073 — Trace effacée sur humus | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-073-erased-humus-trace.blend) | Extension de production |
| TRL-074 — Trace rase en prairie | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-074-short-meadow-trace.blend) | Extension de production |
| TRL-075 — Passage intermittent en arène granitique | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-075-intermittent-grus-trace.blend) | Extension de production |
| TRL-076 — Trace estompée sous les aiguilles | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-076-faded-needle-trace.blend) | Extension de production |
| TRL-077 — Couloir étroit entre coussins moussus | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-077-mossy-narrow-corridor.blend) | Extension de production |
| TRL-078 — Trace oblique en lisière broussailleuse | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-078-scrub-edge-trace.blend) | Extension de production |
| TRL-079 — Trace à peine marquée sur plateau meuble | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-079-loose-plateau-trace.blend) | Extension de production |
| TRL-080 — Trace discontinue à entrée humifère | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-080-intermittent-humus-coupler.blend) | Extension de production |

### Chemins marqués et larges · TRL-081 à TRL-088

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-081 — Sentier droit ocre compacté | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-081-straight-ochre-compaction.blend) | Extension de production |
| TRL-082 — Sentier droit brun sombre | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-082-dark-brown-straight-track.blend) | Extension de production |
| TRL-083 — Passage net sur sable froid | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-083-firm-cool-sand-track.blend) | Extension de production |
| TRL-084 — Passage tassé à épaule latérale | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-084-compacted-side-bench.blend) | Extension de production |
| TRL-085 — Chemin large de lisière | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-085-broad-glade-edge-track.blend) | Extension de production |
| TRL-086 — Chemin large sur terrasse alluviale | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-086-broad-alluvial-terrace.blend) | Extension de production |
| TRL-087 — Palier de croisement pédestre | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-087-walking-passing-pad.blend) | Extension de production |
| TRL-088 — Banquette caillouteuse élargie | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-088-broad-stony-bench.blend) | Extension de production |

### Courbes et virages · TRL-089 à TRL-096

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-089 — Courbe gauche ouverte de clairière | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-089-open-glade-left-curve.blend) | Extension de production |
| TRL-090 — Courbe droite à éclats micacés | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-090-mica-chip-right-curve.blend) | Extension de production |
| TRL-091 — Double courbe en sous-bois feuillu | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-091-deciduous-double-curve.blend) | Extension de production |
| TRL-092 — Double courbe minérale de versant | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-092-mineral-double-curve.blend) | Extension de production |
| TRL-093 — Virage serré sur crête | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-093-sharp-ridge-bend.blend) | Extension de production |
| TRL-094 — Courbe contournant une bosse herbeuse | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-094-meadow-hummock-detour.blend) | Extension de production |
| TRL-095 — Virage sur affleurement mouillé | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-095-wet-bedrock-bend.blend) | Extension de production |
| TRL-096 — Coude au pied d’un talus meuble | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-096-lower-bank-bend.blend) | Extension de production |

### Montées · TRL-097 à TRL-104

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-097 — Montée douce sableuse | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-097-fine-sand-ascent.blend) | Extension de production |
| TRL-098 — Montée douce sous litière feuillue | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-098-leafy-gentle-ascent.blend) | Extension de production |
| TRL-099 — Montée à appuis granitiques | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-099-granite-foothold-ascent.blend) | Extension de production |
| TRL-100 — Montée argileuse à rigole | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-100-rilled-clay-ascent.blend) | Extension de production |
| TRL-101 — Replat se prolongeant en montée | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-101-flat-to-ascent.blend) | Extension de production |
| TRL-102 — Montée marquée à dévers | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-102-steep-cambered-ascent.blend) | Extension de production |
| TRL-103 — Montée avec deux appuis racinaires | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-103-double-root-ascent.blend) | Extension de production |
| TRL-104 — Lacet montant à écoulement latéral | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-104-drained-uphill-switchback.blend) | Extension de production |

### Descentes · TRL-105 à TRL-112

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-105 — Descente douce en lisière herbeuse | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-105-grassy-gentle-descent.blend) | Extension de production |
| TRL-106 — Descente douce sur humus frais | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-106-cool-humus-descent.blend) | Extension de production |
| TRL-107 — Descente minérale de talweg | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-107-mineral-drainage-descent.blend) | Extension de production |
| TRL-108 — Descente marquée sur schiste | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-108-shale-steep-descent.blend) | Extension de production |
| TRL-109 — Descente limoneuse à dépôt de fines | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-109-silt-deposit-descent.blend) | Extension de production |
| TRL-110 — Descente rocheuse avec retour en replat | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-110-bedrock-to-flat-descent.blend) | Extension de production |
| TRL-111 — Descente boisée bordée de menus débris | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-111-deadwood-edge-descent.blend) | Extension de production |
| TRL-112 — Lacet descendant caillouteux | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-112-stony-downhill-switchback.blend) | Extension de production |

### Graviers et pierres · TRL-113 à TRL-120

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-113 — Sentier de gravillon calcaire fin | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-113-fine-limestone-gravel.blend) | Extension de production |
| TRL-114 — Sentier de gravier gris diffus | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-114-diffuse-grey-gravel.blend) | Extension de production |
| TRL-115 — Gravillons ocres et quartz dans la terre | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-115-ochre-quartz-gravel.blend) | Extension de production |
| TRL-116 — Chemin à cailloux roulés de rive | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-116-rounded-riverbank-pebbles.blend) | Extension de production |
| TRL-117 — Sentier à éclats de schiste | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-117-shale-chip-trail.blend) | Extension de production |
| TRL-118 — Gravier grossier scellé dans l’argile | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-118-clay-set-coarse-gravel.blend) | Extension de production |
| TRL-119 — Pierres moyennes en poches discontinues | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-119-patchy-medium-stones.blend) | Extension de production |
| TRL-120 — Épaules à fractions minérales asymétriques | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-120-asymmetric-mineral-shoulders.blend) | Extension de production |

### Litières et racines · TRL-121 à TRL-128

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-121 — Sentier aux aiguilles et pommes de pin | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-121-pine-needles-and-cones.blend) | Extension de production |
| TRL-122 — Sentier à feuilles sèches de chêne | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-122-dry-oak-leaf-litter.blend) | Extension de production |
| TRL-123 — Sentier aux glands et débris fins | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-123-acorns-and-fine-litter.blend) | Extension de production |
| TRL-124 — Sentier à brindilles partiellement enfouies | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-124-embedded-twigs.blend) | Extension de production |
| TRL-125 — Bordure de bois décomposé | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-125-decayed-wood-edge.blend) | Extension de production |
| TRL-126 — Radicelles de talus bas | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-126-fine-bank-rootlets.blend) | Extension de production |
| TRL-127 — Sentier humifère à racines traversantes | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-127-crossing-roots-in-humus.blend) | Extension de production |
| TRL-128 — Lit mixte d’aiguilles et de fragments foliaires | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-128-mixed-needle-leaf-litter.blend) | Extension de production |

### Usure, humidité et drainage · TRL-129 à TRL-136

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-129 — Terre sèche à microfentes | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-129-dry-earth-fissures.blend) | Extension de production |
| TRL-130 — Sentier à dépressions alternées de tassement | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-130-alternating-compacted-hollows.blend) | Extension de production |
| TRL-131 — Passage frais sans eau libre | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-131-cool-dry-footing.blend) | Extension de production |
| TRL-132 — Boue argileuse localisée sur une épaule | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-132-muddy-side-pocket.blend) | Extension de production |
| TRL-133 — Rigole sinueuse de versant | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-133-winding-slope-rill.blend) | Extension de production |
| TRL-134 — Sentier entaillé par un ruissellement oblique | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-134-diagonal-runoff.blend) | Extension de production |
| TRL-135 — Passage froid à givre ponctuel | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-135-patchy-shaded-frost.blend) | Extension de production |
| TRL-136 — Cuvette de chemin et surverse terreuse | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-136-dry-overflow-basin.blend) | Extension de production |

### Bordures · TRL-137 à TRL-144

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-137 — Bordure basse de canche | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-137-low-tufted-grass-edge.blend) | Extension de production |
| TRL-138 — Bordure d’herbes hautes dissymétriques | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-138-asymmetric-tall-grass-edge.blend) | Extension de production |
| TRL-139 — Ourlet de fougères sur humus | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-139-fern-humus-margin.blend) | Extension de production |
| TRL-140 — Ourlet fleuri sur terre sableuse | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-140-flowering-sandy-margin.blend) | Extension de production |
| TRL-141 — Bordure rocheuse de sous-bois | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-141-woodland-boulder-edge.blend) | Extension de production |
| TRL-142 — Épaule sèche et schisteuse | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-142-dry-shale-shoulder.blend) | Extension de production |
| TRL-143 — Lisière en reprise de graminées | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-143-grassland-recovery-edge.blend) | Extension de production |
| TRL-144 — Bordure basse riparienne | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-144-low-riparian-margin.blend) | Extension de production |

### Raccords et jonctions · TRL-145 à TRL-152

| Référence | Source Blender | Fiche ou statut |
|---|---|---|
| TRL-145 — Raccord d’une trace fine à un chemin large | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-145-narrow-to-wide-coupler.blend) | Extension de production |
| TRL-146 — Raccord d’un chemin large à une trace fine | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-146-wide-to-narrow-coupler.blend) | Extension de production |
| TRL-147 — Transition sable et humus en lisière | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-147-sand-to-humus-transition.blend) | Extension de production |
| TRL-148 — Transition humus et arène granitique | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-148-humus-to-grus-transition.blend) | Extension de production |
| TRL-149 — Bifurcation en Y de lisière | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-149-glade-y-fork.blend) | Extension de production |
| TRL-150 — Jonction en T d’un chemin et d’une trace | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-150-track-and-trace-t-junction.blend) | Extension de production |
| TRL-151 — Coude de raccord sur palier perché | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-151-upper-landing-curve.blend) | Extension de production |
| TRL-152 — Raccord doux de deux terrasses | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-152-twin-terrace-coupler.blend) | Extension de production |

## Sentiers naturels V2

Variantes Blender en MODEL_ONLY pour passages étroits, sols tassés et états humides. La largeur indique la trace utile. Le fichier contient l’axe, le profil évalué et les coupes d’entrée et de sortie. Les flaques ont un niveau horizontal propre et un seuil mesuré, et les films de rigole restent séparés de l’eau stagnante. Chaque variante conserve son ID TRL et son lien au maître historique.

### Traces et sentiers étroits

| Variante | Largeur de trace | État local | Original | Blender V2 |
|---|---:|---|---|---|
| TRL-002-V2 — Trace de pieds sous les feuilles | 21.3–26.4 cm | Terre mate | [TRL-002](../ASSETS_3D_READY/Ground/Sentiers/TRL-002-narrow-foot-trace.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-002-narrow-foot-trace-v2-leaf-veiled-trace.blend) |
| TRL-005-V2 — Courbe étroite sous les feuillus | 38.6–46.4 cm | Terre mate | [TRL-005](../ASSETS_3D_READY/Ground/Sentiers/TRL-005-natural-left-curve.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-005-natural-left-curve-v2-slender-left-bend.blend) |
| TRL-006-V2 — Coude individuel de versant | 52.1–65.2 cm | Terre mate | [TRL-006](../ASSETS_3D_READY/Ground/Sentiers/TRL-006-natural-right-curve.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-006-natural-right-curve-v2-sidehill-right-footpath.blend) |
| TRL-007-V2 — Trace en S sur tapis humifère | 37.4–46.2 cm | Terre mate | [TRL-007](../ASSETS_3D_READY/Ground/Sentiers/TRL-007-s-shaped-trail.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-007-s-shaped-trail-v2-slender-humus-s.blend) |
| TRL-008-V2 — Montée individuelle sur terre dure | 59.7–74.4 cm | Terre mate | [TRL-008](../ASSETS_3D_READY/Ground/Sentiers/TRL-008-gentle-forest-ascent.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-008-gentle-forest-ascent-v2-packed-single-ascent.blend) |
| TRL-009-V2 — Lacet forestier pour une personne | 75.3–93.4 cm | Terre mate | [TRL-009](../ASSETS_3D_READY/Ground/Sentiers/TRL-009-uphill-switchback.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-009-uphill-switchback-v2-single-track-switchback.blend) |
| TRL-010-V2 — Passage filant près d’une souche | 41–52.7 cm | Terre mate | [TRL-010](../ASSETS_3D_READY/Ground/Sentiers/TRL-010-tree-root-detour.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-010-tree-root-detour-v2-slender-stump-detour.blend) |
| TRL-011-V2 — Détour individuel le long d’un bloc | 58–73.9 cm | Terre mate | [TRL-011](../ASSETS_3D_READY/Ground/Sentiers/TRL-011-boulder-detour.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-011-boulder-detour-v2-narrow-boulder-detour.blend) |
| TRL-012-V2 — Goulot entre deux pierres | 28.7–42.8 cm | Terre mate | [TRL-012](../ASSETS_3D_READY/Ground/Sentiers/TRL-012-pinched-obstacle-passage.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-012-pinched-obstacle-passage-v2-pinched-stony-passage.blend) |
| TRL-037-V2 — Petit ourlet herbe-terre | 48.1–60.2 cm | Terre mate | [TRL-037](../ASSETS_3D_READY/Ground/Sentiers/TRL-037-graded-grass-earth-shoulder.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-037-graded-grass-earth-shoulder-v2-small-earth-grass-verge.blend) |
| TRL-040-V2 — Trace à demi masquée par les herbes | 29–35.4 cm | Terre mate | [TRL-040](../ASSETS_3D_READY/Ground/Sentiers/TRL-040-tall-grass-edge.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-040-tall-grass-edge-v2-tall-grass-foot-trace.blend) |
| TRL-047-V2 — Passage individuel de clairière en sous-bois | 73.6–88.3 cm | Terre mate | [TRL-047](../ASSETS_3D_READY/Ground/Sentiers/TRL-047-clearing-to-woodland.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-047-clearing-to-woodland-v2-narrow-glade-woodland-transition.blend) |
| TRL-048-V2 — Épaule étroite à repousses irrégulières | 39.3–49.3 cm | Terre mate | [TRL-048](../ASSETS_3D_READY/Ground/Sentiers/TRL-048-irregular-residual-shoulder.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-048-irregular-residual-shoulder-v2-pinched-recolonized-verge.blend) |
| TRL-049-V2 — Trace rare dans les débris fins | 24.4–30 cm | Terre mate | [TRL-049](../ASSETS_3D_READY/Ground/Sentiers/TRL-049-rare-footfall.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-049-rare-footfall-v2-faint-detritus-footmark.blend) |
| TRL-052-V2 — Vieux passage repris par les graminées | 24.7–31.7 cm | Terre mate | [TRL-052](../ASSETS_3D_READY/Ground/Sentiers/TRL-052-recolonizing-old-path.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-052-recolonizing-old-path-v2-reclaimed-old-foot-trace.blend) |
| TRL-063-V2 — Transition d’une trace fine à un sentier individuel | 34.5–75 cm | Terre mate | [TRL-063](../ASSETS_3D_READY/Ground/Sentiers/TRL-063-walkable-width-transition.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-063-walkable-width-transition-v2-thin-to-single-width-coupler.blend) |
| TRL-069-V2 — Petit élargissement de croisement | 75.9–105.4 cm | Terre mate | [TRL-069](../ASSETS_3D_READY/Ground/Sentiers/TRL-069-natural-passing-bay.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-069-natural-passing-bay-v2-single-file-passing-niche.blend) |
| TRL-073-V2 — Trace effacée de sous-bois ombragé | 19.6–25.1 cm | Terre mate | [TRL-073](../ASSETS_3D_READY/Ground/Sentiers/TRL-073-erased-humus-trace.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-073-erased-humus-trace-v2-almost-erased-shaded-trace.blend) |
| TRL-074-V2 — Trace rase qui descend dans la prairie | 28.7–36.5 cm | Terre mate | [TRL-074](../ASSETS_3D_READY/Ground/Sentiers/TRL-074-short-meadow-trace.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-074-short-meadow-trace-v2-hairline-meadow-descent.blend) |
| TRL-075-V2 — Trace interrompue en terrain granitique | 36.5–44.7 cm | Terre mate | [TRL-075](../ASSETS_3D_READY/Ground/Sentiers/TRL-075-intermittent-grus-trace.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-075-intermittent-grus-trace-v2-broken-grus-footline.blend) |
| TRL-076-V2 — Trace étroite sous aiguilles et cônes | 28.9–35.4 cm | Terre mate | [TRL-076](../ASSETS_3D_READY/Ground/Sentiers/TRL-076-faded-needle-trace.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-076-faded-needle-trace-v2-needle-veiled-pine-path.blend) |
| TRL-077-V2 — Couloir individuel de mousse | 64.3–82.8 cm | Terre fraîche | [TRL-077](../ASSETS_3D_READY/Ground/Sentiers/TRL-077-mossy-narrow-corridor.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-077-mossy-narrow-corridor-v2-mossed-individual-passage.blend) |
| TRL-078-V2 — Petit coude de lisière broussailleuse | 39–48.8 cm | Terre mate | [TRL-078](../ASSETS_3D_READY/Ground/Sentiers/TRL-078-scrub-edge-trace.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-078-scrub-edge-trace-v2-scrub-shoulder-bend.blend) |
| TRL-079-V2 — Sentier discret de plateau tassé | 57.9–72.5 cm | Terre mate | [TRL-079](../ASSETS_3D_READY/Ground/Sentiers/TRL-079-loose-plateau-trace.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-079-loose-plateau-trace-v2-slender-firm-plateau.blend) |
| TRL-080-V2 — Cheminement de litière à dévers | 72.5–92.9 cm | Terre mate | [TRL-080](../ASSETS_3D_READY/Ground/Sentiers/TRL-080-intermittent-humus-coupler.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-080-intermittent-humus-coupler-v2-litter-trace-crossfall.blend) |

### États humides et ruissellement

| Variante | Largeur de trace | État local | Original | Blender V2 |
|---|---:|---|---|---|
| TRL-019-V2 — Argile tassée, flaque en seuil latéral | 66.3–80.8 cm | 1 flaque | [TRL-019](../ASSETS_3D_READY/Ground/Sentiers/TRL-019-moist-clay-tread.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-019-moist-clay-tread-v2-clay-side-puddle.blend) |
| TRL-021-V2 — Gravillons visibles sous une eau claire | 67.1–86 cm | 1 flaque | [TRL-021](../ASSETS_3D_READY/Ground/Sentiers/TRL-021-diffuse-gravel-in-earth.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-021-diffuse-gravel-in-earth-v2-clear-gravel-pocket.blend) |
| TRL-023-V2 — Sous-bois frais en cours de séchage | 70.2–86.9 cm | En séchage | [TRL-023](../ASSETS_3D_READY/Ground/Sentiers/TRL-023-moist-unsaturated-soil.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-023-moist-unsaturated-soil-v2-drying-humus-tread.blend) |
| TRL-024-V2 — Boue locale après pluie forte | 70.5–90 cm | 1 flaque | [TRL-024](../ASSETS_3D_READY/Ground/Sentiers/TRL-024-localized-trail-mud.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-024-localized-trail-mud-v2-rain-clay-low-pool.blend) |
| TRL-046-V2 — Flaque dissymétrique sous le talus | 68.2–86.5 cm | 1 flaque et film de rigole | [TRL-046](../ASSETS_3D_READY/Ground/Sentiers/TRL-046-gentle-bank-shoulder.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-046-gentle-bank-shoulder-v2-bank-fed-puddle.blend) |
| TRL-053-V2 — Pas anciens et creux d’empreintes mouillés | 62.7–79.8 cm | 2 flaques | [TRL-053](../ASSETS_3D_READY/Ground/Sentiers/TRL-053-faded-footprints.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-053-faded-footprints-v2-faded-footprint-pockets.blend) |
| TRL-054-V2 — Rigole et petites retenues en file | 73.8–90.5 cm | 2 flaques et film de rigole | [TRL-054](../ASSETS_3D_READY/Ground/Sentiers/TRL-054-longitudinal-drainage-rill.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-054-longitudinal-drainage-rill-v2-longitudinal-runoff-pockets.blend) |
| TRL-055-V2 — Arrivée d’un ruissellement oblique | 72.9–89.1 cm | 1 flaque et film de rigole | [TRL-055](../ASSETS_3D_READY/Ground/Sentiers/TRL-055-cross-slope-runoff.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-055-cross-slope-runoff-v2-oblique-runoff-basin.blend) |
| TRL-056-V2 — Sédiments et retenue à l’abri d’une pierre | 77.7–100 cm | 1 flaque | [TRL-056](../ASSETS_3D_READY/Ground/Sentiers/TRL-056-lee-deposit-behind-stone.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-056-lee-deposit-behind-stone-v2-silt-in-boulder-lee.blend) |
| TRL-057-V2 — Microdépression à mince nappe d’eau | 67.7–84.7 cm | 1 flaque | [TRL-057](../ASSETS_3D_READY/Ground/Sentiers/TRL-057-moist-microdepression.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-057-moist-microdepression-v2-thin-microbasin-water.blend) |
| TRL-058-V2 — Petite flaque forestière à bord irrégulier | 75.3–94.3 cm | 1 flaque | [TRL-058](../ASSETS_3D_READY/Ground/Sentiers/TRL-058-shallow-puddle-interface.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-058-shallow-puddle-interface-v2-level-forest-puddle.blend) |
| TRL-065-V2 — Transition terre-gravier après l’averse | 73.2–90.3 cm | 1 flaque | [TRL-065](../ASSETS_3D_READY/Ground/Sentiers/TRL-065-soil-to-gravel-transition.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-065-soil-to-gravel-transition-v2-rained-on-gravel-transition.blend) |
| TRL-066-V2 — Transition d’une croûte sèche à la terre humide | 75.6–96.5 cm | 1 flaque | [TRL-066](../ASSETS_3D_READY/Ground/Sentiers/TRL-066-dry-to-moist-transition.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-066-dry-to-moist-transition-v2-dry-to-wet-compact-coupler.blend) |
| TRL-070-V2 — Microflaques sur replat de berge | 72.9–90.1 cm | 2 flaques | [TRL-070](../ASSETS_3D_READY/Ground/Sentiers/TRL-070-streamside-trail.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-070-streamside-trail-v2-riparian-bench-puddles.blend) |
| TRL-095-V2 — Flaque sur matrice schisteuse au débouché du virage | 71.9–91.4 cm | 1 flaque | [TRL-095](../ASSETS_3D_READY/Ground/Sentiers/TRL-095-wet-bedrock-bend.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-095-wet-bedrock-bend-v2-shale-bend-pool.blend) |
| TRL-106-V2 — Descente humide avec taches en séchage | 64.1–79.2 cm | En séchage | [TRL-106](../ASSETS_3D_READY/Ground/Sentiers/TRL-106-cool-humus-descent.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-106-cool-humus-descent-v2-draining-downhill-humus.blend) |
| TRL-107-V2 — Chapelet de poches de talweg | 70.9–87.1 cm | 2 flaques et film de rigole | [TRL-107](../ASSETS_3D_READY/Ground/Sentiers/TRL-107-mineral-drainage-descent.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-107-mineral-drainage-descent-v2-mineral-thalweg-pockets.blend) |
| TRL-118-V2 — Gravier enchâssé sous l’eau chargée d’argile | 79.9–98.1 cm | 1 flaque | [TRL-118](../ASSETS_3D_READY/Ground/Sentiers/TRL-118-clay-set-coarse-gravel.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-118-clay-set-coarse-gravel-v2-turbid-clay-set-gravel.blend) |
| TRL-131-V2 — Eau fraîche à bordure de feuilles trempées | 68.3–82.7 cm | 1 flaque | [TRL-131](../ASSETS_3D_READY/Ground/Sentiers/TRL-131-cool-dry-footing.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-131-cool-dry-footing-v2-leaf-litter-shore.blend) |
| TRL-136-V2 — Retenue profonde avec départ de surverse | 73.2–93.1 cm | 1 flaque et film de rigole | [TRL-136](../ASSETS_3D_READY/Ground/Sentiers/TRL-136-dry-overflow-basin.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-136-dry-overflow-basin-v2-contained-overflow-basin.blend) |

### Terres dures et compactées

| Variante | Largeur de trace | État local | Original | Blender V2 |
|---|---:|---|---|---|
| TRL-001-V2 — Sol forestier dur de passage régulier | 95.5–117.9 cm | Terre mate | [TRL-001](../ASSETS_3D_READY/Ground/Sentiers/TRL-001-forest-footpath.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-001-forest-footpath-v2-hard-forest-tread.blend) |
| TRL-013-V2 — Terre brune durcie à grains incrustés | 86.8–106.2 cm | Terre mate | [TRL-013](../ASSETS_3D_READY/Ground/Sentiers/TRL-013-compacted-brown-earth.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-013-compacted-brown-earth-v2-hard-brown-earth-crust.blend) |
| TRL-018-V2 — Limon tassé en plaques usées | 89.3–109 cm | Terre mate | [TRL-018](../ASSETS_3D_READY/Ground/Sentiers/TRL-018-firm-silt-tread.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-018-firm-silt-tread-v2-dense-silt-plates.blend) |
| TRL-031-V2 — Terre ferme à radicelles superficielles | 71.7–92.1 cm | Terre mate | [TRL-031](../ASSETS_3D_READY/Ground/Sentiers/TRL-031-surface-rootlets.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-031-surface-rootlets-v2-firm-rootlet-humus.blend) |
| TRL-032-V2 — Terre compacte traversée par une racine | 85.8–109.2 cm | Terre mate | [TRL-032](../ASSETS_3D_READY/Ground/Sentiers/TRL-032-exposed-crossing-root.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-032-exposed-crossing-root-v2-hard-cross-root-tread.blend) |
| TRL-050-V2 — Terre légèrement humide et régulièrement piétinée | 92.2–115.4 cm | Terre fraîche | [TRL-050](../ASSETS_3D_READY/Ground/Sentiers/TRL-050-regular-footfall.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-050-regular-footfall-v2-frequent-damp-firm-tread.blend) |
| TRL-051-V2 — Trace fortement tassée à minéraux fins | 105–130.1 cm | Terre mate | [TRL-051](../ASSETS_3D_READY/Ground/Sentiers/TRL-051-frequent-footfall.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-051-frequent-footfall-v2-dense-footfall-minerals.blend) |
| TRL-059-V2 — Croûte dure érodée au contact du schiste | 67–86 cm | Terre mate | [TRL-059](../ASSETS_3D_READY/Ground/Sentiers/TRL-059-eroded-rock-earth-shortcut.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-059-eroded-rock-earth-shortcut-v2-hard-eroded-shale-shortcut.blend) |
| TRL-081-V2 — Croûte ocre sèche de passage marqué | 97.2–119.4 cm | Terre mate | [TRL-081](../ASSETS_3D_READY/Ground/Sentiers/TRL-081-straight-ochre-compaction.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-081-straight-ochre-compaction-v2-sun-dried-ochre-crust.blend) |
| TRL-129-V2 — Croûte compacte à microfissures rétractiles | 77.8–99.5 cm | Terre mate | [TRL-129](../ASSETS_3D_READY/Ground/Sentiers/TRL-129-dry-earth-fissures.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-129-dry-earth-fissures-v2-compacted-desiccation-fissures.blend) |

### Passages étroits, humides et compactés

| Variante | Largeur de trace | État local | Original | Blender V2 |
|---|---:|---|---|---|
| TRL-100-V2 — Montée argileuse étroite à rigole et racines | 44.8–56.1 cm | 1 flaque et film de rigole | [TRL-100](../ASSETS_3D_READY/Ground/Sentiers/TRL-100-rilled-clay-ascent.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-100-rilled-clay-ascent-v2-narrow-wet-clay-ascent.blend) |
| TRL-103-V2 — Montée compacte avec racines et retenue amont | 60.2–74 cm | 1 flaque et film de rigole | [TRL-103](../ASSETS_3D_READY/Ground/Sentiers/TRL-103-double-root-ascent.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-103-double-root-ascent-v2-rooted-ascent-held-water.blend) |
| TRL-127-V2 — Trace humifère sur terre dure et flaque sous racines | 44–54.4 cm | 1 flaque | [TRL-127](../ASSETS_3D_READY/Ground/Sentiers/TRL-127-crossing-roots-in-humus.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-127-crossing-roots-in-humus-v2-narrow-humus-root-pool.blend) |
| TRL-132-V2 — Sentier sinueux de 35 cm à gravillons et brindille | 30.1–37.8 cm | 1 flaque | [TRL-132](../ASSETS_3D_READY/Ground/Sentiers/TRL-132-muddy-side-pocket.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-132-muddy-side-pocket-v2-35cm-hard-wet-winding-trace.blend) |
| TRL-133-V2 — Rigole de versant sur terre dure et étroite | 53.8–67 cm | 1 flaque et film de rigole | [TRL-133](../ASSETS_3D_READY/Ground/Sentiers/TRL-133-winding-slope-rill.blend) | [.blend](../ASSETS_3D_READY/Ground/Sentiers/TRL-133-winding-slope-rill-v2-narrow-compact-runoff-track.blend) |

## Révisions exclues du placement procédural

Le placement utilise la révision approuvée dans la bibliothèque. Vérifier le statut même si un autre fichier existe dans le même dossier.

| Révision conservée | Statut | Référence à utiliser |
|---|---|---|
| [Parcelle V3 optimisée](../ASSETS_3D_READY/Grass/EVORIA_ULTRA_DENSE_GRASS_FLOWER_SOIL_TEST_V3_OPTIMIZED.blend) | `REJECTED` · exclue de la génération et de l’assemblage de production | [Parcelle V2](../ASSETS_3D_READY/Grass/EVORIA_ULTRA_DENSE_GRASS_FLOWER_SOIL_TEST_V2.blend) |

## The First Valley

Bibliothèque originale pour la vallée tempérée de 256 × 256 m. Les fichiers FBX utilisent des unités métriques. La [composition Blender](../tools/first-valley/FirstValley.blend) contient les objets réutilisables et leur mise en scène, et le [rendu de la vallée](../tools/first-valley/first-valley-preview.jpg) montre le résultat dans Cycles.

| Famille | Contenu | Emplacement |
| --- | --- | --- |
| Relief et sol | Maillage du vallon, crêtes lointaines, blocs de granite, rochers moussus, affleurement de schiste, galets, tronc au sol et souche | [Environments](../Assets/_Project/Environment/FirstValley/Environments) |
| Végétation | Pins, bouleaux, chênes, noisetiers, fougères, touffes d’herbe, joncs, fleurs sauvages blanches et violettes, champignons | [Vegetation](../Assets/_Project/Environment/FirstValley/Vegetation) |
| Eau | Surfaces du ruisseau et du bassin, filets d’écume | [Water](../Assets/_Project/Environment/FirstValley/Water) |
| Faune | Cerf, martin-pêcheur et petite tortue. Maillages en pose fixe | [Wildlife](../Assets/_Project/Environment/FirstValley/Wildlife) |
| Surfaces | Huit jeux de textures répétables (couleur, normale, masque), couleur du terrain assemblé et normale de l’eau | [Materials](../Assets/_Project/Environment/FirstValley/Materials) |
| Ambiances | Vent dans la canopée, ruisseau et chants d’oiseaux. Boucles synthétiques de 16 s, WAV mono 44,1 kHz, 16 bits | [Audio](../Assets/_Project/Audio/FirstValley) |
| Assemblage | Relief, eau et placements exportés ensemble dans un seul FBX | [FirstValleyAssembly.fbx](../Assets/_Project/Environment/FirstValley/FirstValleyAssembly.fbx) |

Les maillages, textures, sons et illustrations 3D ont été créés pour EVORIA avec Blender 4.5 LTS et les [sources de génération](../tools/first-valley/). Aucun pack ou enregistrement tiers n’est requis. Les conditions de redistribution restent celles que définira le propriétaire d’EVORIA.

### Importer dans Unity 6.6

1. Récupérer les binaires avec `git lfs pull`. Le dossier `Assets/_Project/` et les fichiers `.meta` correspondants rejoignent le projet Unity ensemble.
2. Dans le projet HDRP, placer `FirstValleyAssembly.fbx` dans une scène de présentation ou sélectionner les modèles individuels dans le panneau **Project**. Le FBX assemblé permet de reprendre les placements complets. Pour les scènes de jeu, utiliser les modèles individuels pour contrôler le chargement et l’optimisation.
3. Créer les matériaux HDRP Lit en associant les textures suffixées `_BaseColor`, `_Normal` et `_Mask` aux champs correspondants. Le masque assemble métal, occlusion ambiante, masque de détail et lissage dans les canaux RGBA. Pour le relief, appliquer `ValleyTerrain_BaseColor` au matériau `Terrain` avec un tiling de `1 × 1`. Activer **Double-Sided** sur les matériaux des feuilles, herbes et ailes.
4. Pour l’eau, utiliser les surfaces incluses avec un matériau HDRP dédié ou les reprendre comme repères pour **HDRP Water**. Associer les WAV aux sources audio de la scène selon les zones.

Les maillages de faune et les surfaces d’eau sont des bases statiques. Les arbres détaillés comptent environ 85 000 sommets chacun. Prévoir des niveaux de détail avant d’utiliser leur distribution complète dans une scène de jeu. Les animations, collisions du joueur et performances Mac et Windows restent à valider dans Unity. [Documentation des masques HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.0/manual/Mask-Map-and-Detail-Map.html)

### Reproduction

Depuis la racine du dépôt, avec Blender 4.5 accessible en ligne de commande.

```sh
blender -b --python-exit-code 1 --python tools/first-valley/build_nature.py
blender -b --python-exit-code 1 --python tools/first-valley/build_surfaces.py
```

Les scripts recréent les FBX, la scène Blender, les textures et les WAV. Le [plan de placement](../tools/first-valley/layout.json) généré utilise le repère Blender avec Z vers le haut et Y positif vers l’amont.

### Ciel HDRI et intégration Unity

Le [panorama RGBE linéaire](../Assets/_Project/Environment/FirstValley/Sky/FirstValleyLateAfternoon.hdr) est un ciel de fin d’après-midi original de 2 048 × 1 024 px, calculé avec [le générateur de ciel](../tools/first-valley/build_sky.py) et NumPy. Son [aperçu compressé pour l’écran](../tools/first-valley/first-valley-sky-preview.png) donne une indication de la couleur et des nuages. Le soleil directionnel de la scène fournit les ombres. Le HDRI fournit le ciel visible, l’ambiance et les reflets du ciel.

Dans Unity `6000.6.2f1` avec HDRP `17.6.0`, récupérer les binaires avec `git lfs pull`, puis choisir **EVORIA → First Valley → Create or open HDRP scene**. Le menu assemble le FBX et crée `Assets/_Project/Scenes/L_FirstValley.unity`. Il reprend la caméra d’exploration, copie le profil de Volume de la Fondation et lui assigne la cubemap HDRI. Il crée aussi les matériaux PBR, les collisions du terrain et des obstacles, le mouvement de surface de l’eau, deux niveaux de détail allégés pour les arbres et les trois sources audio.

Les matériaux, le Volume et les maillages de LOD générés se trouvent sous `Assets/_Project/Environment/FirstValley/Unity/`. Le menu complète aussi une vallée déjà enregistrée. Le profil HDRP et la scène de la Fondation servent de références pour la vallée.

Les brins de l’herbe interactive sont des maillages originaux générés dans Unity à partir du [code de la vallée](../Assets/_Project/Environment/FirstValley/Editor/FirstValleyGrassMesh.cs). Le [Shader Graph HDRP](../Assets/_Project/Environment/FirstValley/Vegetation/FirstValleyGrass.shadergraph) utilise leurs attributs de sommet pour la teinte, la nervure et la flexion. Le menu de création de la vallée écrit le matériau, les maillages dérivés et les placements de couverture sous `FirstValley/Unity/Meadow/`. Le fichier binaire de placements `ValleyMeadowLayout.asset` est généré par Unity à partir du relief et des masques de la scène.

Pour régler la lumière, ajuster la rotation et le multiplicateur de l’override **HDRI Sky**, puis aligner le soleil directionnel sur la zone lumineuse. L’eau utilise un matériau HDRP Lit transparent à normale animée. La simulation HDRP Water et les animations de faune restent des étapes ultérieures. [Ciels HDRI dans HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.0/manual/Override-HDRI-Sky.html)

Le cycle météo reprend la [boucle de pluie WAV](../Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/07_Ambiances_et_Faune/ambiance_pluie_boucle.wav) et sa [notice de licence](../Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/LISEZMOI_LICENCE_CC0.txt) du [pack fourni du projet](https://github.com/Flombt/EVORIA/pull/4). La couche de nuages utilise la texture livrée avec HDRP et le masque des particules de pluie est créé par l’outil Unity.

### Pack de modèles fourni

L’import Unity utilise les 63 FBX avec les couleurs et matériaux décrits par leurs exports. La scène place 17 animaux en pose fixe, 10 arbres et bois morts, 17 plantes et champignons, 12 éléments de roche ou de sol et 7 ruines et structures. Dans la hiérarchie, les instances sont réunies sous **First Valley supplied assets**. Les positions déjà réglées dans ce groupe sont conservées à la réouverture par le menu.

Les fichiers Blender, GLB, OBJ, MTL et les scripts fournis sont archivés hors du dossier Unity. Les vignettes de référence n’ont pas été publiées, leur droit de redistribution n’étant pas précisé par la notice. Les FBX reprennent le numéro de leur dossier source dans le nom de fichier. [Préparer la scène](SETUP.md#ouvrir-et-jouer-dans-unity)
