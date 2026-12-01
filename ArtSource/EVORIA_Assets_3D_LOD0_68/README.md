# EVORIA — Pack Maître 3D Unifié (76 Assets + Faune LOD0) — Blender & Unity

Pack complet regroupant les **76 éléments 3D individuels** d'**EVORIA** (`Windows` & `macOS`, compatible **Unity 6 `6000.6.2f1`**), incluant désormais **les 17 espèces animales passées en haute définition `LOD0`** (mèches de fourrure/plumage 3D, griffes, sabots fendus, bois ramifiés), **8 modules de ruisseaux, rivières et cascades** (69 à 76) ainsi que la génération automatique `LOD0 / LOD1 / LOD2` pour le composant `LODGroup` de Unity.

---

## Arborescence (76 dossiers individuels)

- **`00_Outils_Unity_et_GitHub/`** :
  - `EVORIA_UnityAssetPostprocessor.cs` : Import automatique échelle `1:1` et création des 76 *Prefabs* avec `Collider` en 1 clic (`EVORIA > Generer tous les Prefabs 3D`).
  - `EVORIA_AnimalWanderAI.cs` : Script C# d'IA de déplacement autonome en forêt à glisser sur vos animaux dans Unity.
  - `EVORIA_construire_eau_rivieres_cascades.py` : Générateur Blender procédural des assets 69 à 76 (`.glb`, scripts `creer_*`, `.blend`, `.fbx`, LOD, rendus et sons).
  - `gitattributes_EVORIA_exemple.txt` : Configuration **Git LFS** prête pour `Flombt/EVORIA`.
- **`01_Animaux_Foret_LOD0/` (01 à 17)** : Les 17 animaux forestiers en haute définition `LOD0` (12 000 à 33 000 triangles).
- **`02_Arbres_Coniferes_et_Bois/` (18 à 27 + 64 à 66)** : 13 arbres feuillus, sapins conifères, arbustes, souches, racines et bois morts.
- **`03_Plantes_Feuilles_et_Champignons/` (28 à 44 + 67)** : 18 parterres fleuris, fougères, herbes, feuilles, tapis d'humus et champignons.
- **`04_Rochers_Sols_et_Nature/` (45 à 56 + 68)** : 13 rochers moussus, galets, cairn, mare d'eau claire et terrier.
- **`05_Ruines_et_Structures/` (57 à 63)** : 7 structures anciennes (pilier, arche, mur de briques, pont suspendu, wagonnet sur rails, pot cassé, croix celtique).
- **`06_Eau_Rivieres_et_Cascades/` (69 à 76)** : 8 modules raccordables de ruisseaux, rivières et cascades (tronçons droit et courbe, rapide, remous, cascade de 4 m, cascade en gradins, bassin calme, section complète).

---

## Ruisseaux, rivières et cascades (69 à 76)

Modules construits selon les consignes du dépôt `Flombt/EVORIA` : `.agents/skills/evoria-water-simulation` (section ruisseau → cascade → bassin), `evoria-advanced-fluid-engineering/references/river-hydrodynamics.md` et `waterfall-simulation.md`, ainsi que les « trois visages du ruisseau » de `docs/FIRST_VALLEY_IDEAS.md`.

| # | Dossier | Contenu | Emprise (m) | Triangles LOD0 / LOD1 / LOD2 (solide) · eau · écume |
| :-: | :--- | :--- | :---: | :--- |
| `69` | `69_ruisseau_troncon_droit/` | Tronçon droit de 8 m, thalweg sinueux, galets visibles sous l'eau, deux blocs émergents avec sillages | 9 × 8 × 1,7 | 13 480 / 6 066 / 2 426 · 2 054 · 1 188 |
| `70` | `70_ruisseau_troncon_courbe/` | Virage de 45° (rayon 8 m) : rive concave érodée, banc de gravier sur la rive convexe, contre-courant | 10 × 8,8 × 1,8 | 11 420 / 5 138 / 2 054 · 2 010 · 668 |
| `71` | `71_ruisseau_rapide_galets/` | Courant rapide et mince sur 8 m (−0,50 m, pente 6,25 %), 13 blocs émergents, vagues stationnaires | 9 × 8,4 × 1,9 | 14 440 / 6 498 / 2 598 · 5 242 · 2 444 |
| `72` | `72_ruisseau_remous_bloc/` | Remous derrière un bloc moussu : bourrelet d'étrave, lignes de cisaillement, feuilles prises dans le tourbillon | 9 × 8 × 1,8 | 12 592 / 5 666 / 2 266 · 2 862 · 849 |
| `73` | `73_cascade_haute_4m/` | Cascade de 4 m : rebord de 1,7 m, lame balistique, filaments, falaise en fer à cheval surplombée, cuvette d'impact, son au pied | 9 × 14 × 6,6 | 30 916 / 13 912 / 5 564 · 11 968 · 9 739 |
| `74` | `74_cascade_en_gradins/` | Trois marches de 0,50 m (1,5 m au total), langues d'eau entre les blocs du seuil, écume à chaque pied | 9 × 8 × 3,2 | 15 038 / 6 766 / 2 706 · 6 778 · 4 378 |
| `75` | `75_bassin_calme_reception/` | Bassin elliptique 8,4 × 10 m (1,4 m de fond) avec arrivée, sortie, roches, joncs et feuilles flottantes | 12 × 16 × 2,7 | 29 280 / 13 176 / 5 270 · 4 436 · 3 596 |
| `76` | `76_section_ruisseau_cascade_bassin/` | Section complète de 38 m : `69` (à +4 m) → `73` → `75` | 12 × 38 × 6,7 | 73 676 / 33 154 / 13 260 · 18 458 · 14 523 |

**Raccorder les modules**
- L'eau s'écoule de `+Y` (amont) vers `−Y` (aval) dans Blender, comme `tools/first-valley` du dépôt. L'origine `(0,0,0)` est au centre de l'extrémité **aval**, au niveau du haut de berge.
- Chaque module contient les empties `raccord_amont` et `raccord_aval`. Pour enchaîner deux modules, placez l'origine du module amont sur le `raccord_amont` du module aval, avec la même rotation. Les modules `71` (+0,50 m), `73` (+4 m) et `74` (+1,5 m) montent ; le virage `70` tourne de 45°. Une échelle `X = −1` donne le virage dans l'autre sens.
- Les deux extrémités de chaque module ont la même section : lit mouillé de 3,0 m, eau 0,40 m sous le haut de berge, 0,30 m de fond, module large de 9 m. Débit de référence `Q = 0,30 m³/s`, soit `U = Q/A ≈ 0,5 m/s` (exemple de `river-hydrodynamics.md`). Les bords restent identiques en `LOD1` et `LOD2`.

**Couches pour Unity** (au lieu d'un seul maillage fusionné)
- `<nom>_solide_LOD0/1/2` : lit, berges, roches, galets et joncs. Il reçoit le `MeshCollider` (LOD0 seulement).
- `<nom>_eau` : surfaces d'eau et lames de cascade, sans collider ni ombre portée. Les UV suivent le courant : `U` = mètres en travers, `V` = mètres vers l'aval, en continu du ruisseau à la lame. Un shader HDRP peut donc faire défiler ses normales dans le sens de l'écoulement.
- `<nom>_ecume` : écume, sillages et feuilles flottantes, sans collider. Dans HDRP, mettez ces matériaux en `Transparent` avec un `Sorting Priority` supérieur à celui de l'eau.
- Matériaux de l'eau : couleur et IOR `1.333` de `tools/first-valley` (`eau_ruisseau` rugosité 0,16, `eau_bassin_calme` 0,06). Dans Unity, passez-les en `HDRP/Lit` `Transparent` avec réfraction, ou remplacez la couche `_eau` par une surface HDRP Water de type `River` au même niveau. La couche `_eau` sert alors de surface de repli.

**Cascades (73, 74, 76)**
- La lame suit `y(t) = y0 − g t²/2`. Pour `73`, avec un lancer à 1,5 m/s, la chute de 3,9 m touche l'eau à 1,34 m du rebord après 0,89 s, à 8,7 m/s (exemple de `waterfall-simulation.md` : 4 m → 1,35 m, 0,90 s). L'épaisseur vaut `Q/(b U)` : 0,118 m au rebord.
- L'aération de la lame se fait en stries verticales. Le pied de chute comporte un bouillonnement bombé et de l'écume qui dérive vers la sortie, entre des roches humides.
- La brume et les embruns ne sont pas figés dans le maillage, car des cartes transparentes donneraient le « rectangle de transparence » signalé par le dépôt. Ils se placent dans Unity (VFX Graph) sur les empties `emetteur_brume_pied` et `emetteur_embruns_impact` (ou `emetteur_embruns_marche_*`).
- `source_son_cascade` marque la source sonore principale au pied. Les boucles `son_pied_cascade.wav` et `son_cascade_gradins.wav` durent 16 s, en mono 16 bits à 44,1 kHz, sans raccord audible (synthèse circulaire).

**Intégration Unity HDRP (projet EVORIA)**
- Menu **`EVORIA > Water > Build stream and waterfall modules`** : copie les FBX dans `Assets/_Project/Environment/Water/Models/` et les sons dans `Assets/_Project/Audio/Water/`, génère les textures et matériaux HDRP, puis crée les prefabs `Assets/_Project/Environment/Water/Prefabs/Water_69_StreamStraight.prefab` … `Water_76_SectionStreamWaterfallPool.prefab`.
- Les matériaux d'eau sont en HDRP/Lit transparent réfractif, IOR 1,333, avec les valeurs de The First Valley. Le composant `WaterModuleFlow` fait défiler leurs normales dans le sens du courant. Les vitesses sont de 0,5 m/s pour un tronçon, 0,85 m/s pour le rapide, 3,2 à 3,8 m/s pour la lame et 0,04 m/s pour le bassin. Le même composant fournit la hauteur d'eau à la locomotion : pas dans l'eau, nage.
- L'écume est en transparent avec un `Sorting Priority` de 2 au-dessus de l'eau, en projection planaire. Les roches sont en granite et schiste triplanaires de The First Valley (variante humide plus sombre et plus lisse). Berges et lit utilisent la terre texturée de The First Valley, la mousse, le gravier et les joncs reprennent ses matériaux.
- Cascades : `Local Volumetric Fog` HDRP avec masque 3D défilant sur `emetteur_brume_pied`, embruns en `ParticleSystem` sur `emetteur_embruns_*`, `AudioSource` 3D en boucle sur `source_son_cascade` (audible jusqu'à 70 m pour la cascade de 4 m). Les tronçons et le bassin jouent `ShallowStream.wav`.
- Menu **`EVORIA > Water > Create water laboratory`** : scène `Assets/_Project/Scenes/WaterLaboratory.unity` avec les 8 modules, le soleil et le volume de The First Valley, et le rig d'exploration branché sur l'eau.

**Régénérer** : `blender -b --factory-startup --python 00_Outils_Unity_et_GitHub/EVORIA_construire_eau_rivieres_cascades.py` (option `-- --assets 73,74` pour un sous-ensemble). Le rapport `06_Eau_Rivieres_et_Cascades/rapport_generation_eau.json` liste les triangles, emprises et empties. Les rendus `reference_*.png` sont des rendus Cycles des modèles eux-mêmes.

---

## Les 17 Animaux Forestiers en version `LOD0`

| # | Dossier | Fichiers | Détails `LOD0` | Triangles |
| :-: | :--- | :--- | :--- | :---: |
| `01` | `01_Animaux_Foret_LOD0/01_ours_brun_lod0/` | `ours_brun_lod0.blend` / `.fbx` | Ours brun en marche LOD0 (fourrure 3D  griffes) | 33 108 |
| `02` | `01_Animaux_Foret_LOD0/02_bison_europe_lod0/` | `bison_europe_lod0.blend` / `.fbx` | Bison d'Europe LOD0 (toison 3D  barbe  sabots fendus) | 22 916 |
| `03` | `01_Animaux_Foret_LOD0/03_cerf_elaphe_lod0/` | `cerf_elaphe_lod0.blend` / `.fbx` | Cerf elaphe LOD0 (bois 12 cors  criniere  sabots) | 22 031 |
| `04` | `01_Animaux_Foret_LOD0/04_biche_chevreuil_lod0/` | `biche_chevreuil_lod0.blend` / `.fbx` | Biche / Chevreuil LOD0 (fourrure 3D  miroir  sabots) | 17 014 |
| `05` | `01_Animaux_Foret_LOD0/05_loup_gris_lod0/` | `loup_gris_lod0.blend` / `.fbx` | Loup gris LOD0 (collerette  queue touffue 3D  griffes) | 24 836 |
| `06` | `01_Animaux_Foret_LOD0/06_sanglier_lod0/` | `sanglier_lod0.blend` / `.fbx` | Sanglier LOD0 (crete dorsale herissee  defenses  sabots) | 21 084 |
| `07` | `01_Animaux_Foret_LOD0/07_renard_roux_lod0/` | `renard_roux_lod0.blend` / `.fbx` | Renard roux LOD0 (panache 3D blanc  plastron  griffes) | 23 906 |
| `08` | `01_Animaux_Foret_LOD0/08_blaireau_lod0/` | `blaireau_lod0.blend` / `.fbx` | Blaireau LOD0 (masque raye  pelage 3D  5 griffes) | 21 886 |
| `09` | `01_Animaux_Foret_LOD0/09_loutre_lod0/` | `loutre_lod0.blend` / `.fbx` | Loutre LOD0 (pelage dense  vibrisses  pattes palmees) | 19 175 |
| `10` | `01_Animaux_Foret_LOD0/10_castor_lod0/` | `castor_lod0.blend` / `.fbx` | Castor LOD0 (palette ecailleuse 3D  incisives  griffes) | 20 492 |
| `11` | `01_Animaux_Foret_LOD0/11_chat_forestier_lod0/` | `chat_forestier_lod0.blend` / `.fbx` | Chat forestier LOD0 (queue annelee  fourrure 3D  griffes) | 20 886 |
| `12` | `01_Animaux_Foret_LOD0/12_martre_des_pins_lod0/` | `martre_des_pins_lod0.blend` / `.fbx` | Martre des pins LOD0 (bavette doree  panache 3D) | 22 403 |
| `13` | `01_Animaux_Foret_LOD0/13_lievre_lod0/` | `lievre_lod0.blend` / `.fbx` | Lievre d'Europe LOD0 (longues oreilles bicolores  pelage 3D) | 17 654 |
| `14` | `01_Animaux_Foret_LOD0/14_ecureuil_roux_lod0/` | `ecureuil_roux_lod0.blend` / `.fbx` | Ecureuil roux LOD0 (panache 220 meches  pinceaux  gland) | 15 226 |
| `15` | `01_Animaux_Foret_LOD0/15_herisson_lod0/` | `herisson_lod0.blend` / `.fbx` | Herisson LOD0 (420 piquants bicolores 3D  griffes) | 14 300 |
| `16` | `01_Animaux_Foret_LOD0/16_chouette_hulotte_lod0/` | `chouette_hulotte_lod0.blend` / `.fbx` | Chouette hulotte LOD0 (remiges/rectrices 3D  serres) | 11 944 |
| `17` | `01_Animaux_Foret_LOD0/17_chouette_effraie_lod0/` | `chouette_effraie_lod0.blend` / `.fbx` | Chouette effraie LOD0 (disque coeur 3D  plumage  serres) | 12 044 |

---

## Intégration en 3 étapes (Blender → Unity → GitHub)

1. **Générer les 76 fichiers `.blend` (+ `LOD0/LOD1/LOD2`) :**
   - Sur **Mac** : Double-cliquez sur `GENERER_LES_68_FICHIERS_BLEND_MAC.command` (avec Blender installé dans `/Applications/Blender.app`).
   - Sur **Windows** : Double-cliquez sur `GENERER_LES_68_FICHIERS_BLEND_WINDOWS.bat` (il prend la version de Blender installée la plus récente).
   - *Note :* Les **76 fichiers `.fbx` et `.glb`** sont déjà présents dans chaque sous-dossier et utilisables immédiatement dans Unity sans lancer Blender.
2. **Importer dans Unity (`6000.6.2f1` / URP) :**
   - Placez `EVORIA_UnityAssetPostprocessor.cs` dans `Assets/Editor/`, et `EVORIA_AnimalWanderAI.cs` dans `Assets/Scripts/`.
   - Glissez les dossiers d'assets dans `Assets/EVORIA/Models/` (échelle `1 unité = 1 m`, pivot au sol `(0,0,0)`, axe `+Y`, zéro caméra/lumière parasite).
   - Cliquez sur le menu **`EVORIA > Generer tous les Prefabs 3D (avec Colliders)`**.
   - Sous **URP**, convertissez les matériaux extraits via `Window > Rendering > Render Pipeline Converter`.
3. **Publier sur GitHub (`Flombt/EVORIA`) :**
   - Lancez `git lfs install`, copiez `gitattributes_EVORIA_exemple.txt` dans `.gitattributes` à la racine du dépôt, et excluez `Library/`, `Temp/` et `*.blend1` dans `.gitignore`.
