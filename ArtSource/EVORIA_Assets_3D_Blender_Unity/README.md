# EVORIA — Pack d'Assets 3D Blender & Guide d'Intégration Unity (PC & Mac)

Ce dossier regroupe les **63 éléments 3D individuels** (faune sauvage, arbres, végétation, champignons, rochers, mare et ruines anciennes) conçus pour le jeu **EVORIA** (`Windows` & `macOS`) sous **Unity**.

Chaque élément possède **son propre sous-dossier dédié** contenant tous les formats nécessaires pour travailler dans **Blender**, importer proprement dans **Unity**, et versionner sans erreur sur **GitHub**.

---

## Structure du dossier

```text
EVORIA_Assets_3D_Blender_Unity/
├── README.md                                      # Ce guide complet (prêt pour GitHub)
├── GENERER_LES_63_FICHIERS_BLEND_MAC.command      # Double-clic (macOS) -> crée les 63 .blend
├── GENERER_LES_63_FICHIERS_BLEND_WINDOWS.bat      # Double-clic (Windows) -> crée les 63 .blend
├── generer_tous_les_blend.py                      # Script maître Blender (CLI ou onglet Scripting)
├── 00_Outils_Unity_et_Blender/
│   ├── EVORIA_UnityAssetPostprocessor.cs          # Script Editor Unity (import auto + Prefabs en 1 clic)
│   └── gitattributes_EVORIA_exemple.txt           # Configuration Git LFS prête à copier pour GitHub
├── 01_Animaux_Foret/                              # 17 animaux (01_ours_brun ... 17_chouette_effraie)
├── 02_Arbres_Souches_et_Bois/                     # 10 arbres, souches et bois morts
├── 03_Plantes_Feuilles_et_Champignons/            # 17 plantes, fleurs, feuilles, fruits et champignons
├── 04_Rochers_Sols_et_Nature/                     # 12 rochers, galets, cairn, mare et terrier
└── 05_Ruines_et_Structures/                       # 7 ruines (arche, mur, pont suspendu, wagonnet, croix...)
```

Dans **chacun des 63 sous-dossiers** (ex. `01_Animaux_Foret/01_ours_brun/`), vous trouverez :
- `<nom>.fbx` : Modèle 3D **FBX 7.4 Binaire** prêt à glisser immédiatement dans Unity (échelle `1:1` en mètres, matériaux intégrés, axe `+Y` vers le haut).
- `<nom>.glb` : Modèle 3D **glTF 2.0 PBR** (couleurs, rugosité, métallicité, transparence).
- `<nom>.obj` + `<nom>.mtl` : Maillage universel Wavefront OBJ + bibliothèque de matériaux.
- `creer_<nom>_blend.py` : Script Blender individuel construisant `<nom>.blend` avec shaders *Principled BSDF* procéduraux (grain d'écorce, roche, fourrure, mousse, eau réfractive).
- `reference_<nom>.png` : Vignette de référence visuelle isolée de l'élément.
- `<nom>.blend` : Généré automatiquement en quelques secondes à l'étape 1 ci-dessous.

---

## Étape 1 — Générer les 63 fichiers `.blend` natifs en 1 clic

Le format `.blend` étant un instantané binaire interne généré exclusivement par le moteur C++ de **Blender**, lancez une seule fois le générateur inclus sur votre ordinateur (Blender 3.6, 4.x ou 5.x installé) :

### Sur Mac (macOS)
1. Assurez-vous que **Blender** est installé dans `/Applications/Blender.app` ([téléchargement officiel gratuit](https://www.blender.org/download/)).
2. Double-cliquez sur **`GENERER_LES_63_FICHIERS_BLEND_MAC.command`**.
   - *Astuce sécurité macOS :* si macOS affiche un message au premier double-clic, faites **Clic droit → Ouvrir → Ouvrir**, ou lancez dans le Terminal :
     ```bash
     /Applications/Blender.app/Contents/MacOS/Blender --background --python generer_tous_les_blend.py
     ```
3. En **15 secondes environ**, Blender parcourt les 63 dossiers en arrière-plan et enregistre les **63 fichiers `.blend`** individuels (`ours_brun.blend`, `bison_europe.blend`, etc.) avec leurs shaders procéduraux Blender, tout en ré-exportant chaque `.fbx` via l'exporteur officiel de Blender.

### Sur PC (Windows) ou directement depuis l'interface de Blender
- **Sur Windows :** Double-cliquez sur **`GENERER_LES_63_FICHIERS_BLEND_WINDOWS.bat`**.
- **Depuis Blender ouvert :** Allez dans l'onglet **Scripting** en haut de Blender → **Open** → sélectionnez `generer_tous_les_blend.py` → cliquez sur **Run Script (▶)**.

> **Note immédiate pour Unity :** Même avant d'exécuter Blender, les **63 fichiers `.fbx`** sont **déjà présents** dans chaque sous-dossier et fonctionnent immédiatement dans Unity par simple glisser-déposer !

---

## Étape 2 — Intégrer proprement les éléments dans Unity (PC & Mac)

Pour que tous vos modèles 3D s'intègrent sans décalage d'échelle, sans rotation parasite de `-90°` et sans objets superflus dans votre scène Unity, voici l'architecture et les réglages recommandés.

### 1. Faut-il mettre les `.blend` ou les `.fbx` dans `Assets/` de Unity ?

| Approche | Comment ça marche | Avantages & Inconvénients |
| :--- | :--- | :--- |
| **Option A (Recommandée pour GitHub & équipe PC/Mac)** : `.fbx` dans `Assets/` et `.blend` dans `ArtSource/` | À la racine du dépôt `EVORIA`, gardez vos `.blend` dans un dossier `ArtSource/Blender/` (hors de `Assets/`) et placez les `.fbx` dans `Assets/EVORIA/Models/`. | **Zéro dépendance** : n'importe quel PC, Mac ou serveur de build *GitHub Actions* ouvre le projet Unity instantanément même sans Blender installé. |
| **Option B (Solo local rapide)** : `.blend` directement dans `Assets/` | Glissez directement les fichiers `.blend` dans `Assets/EVORIA/Models/`. Unity appelle Blender en arrière-plan à chaque sauvegarde (`Cmd + S`). | Modification en direct très pratique, **mais exige que l'application Blender soit installée** sur chaque machine qui ouvre le projet Unity. |

### 2. Les 5 règles techniques Blender → Unity (déjà appliquées sur les 63 assets)

Tous les modèles de ce pack respectent nativement les 5 règles suivantes. **Veillez à les conserver** chaque fois que vous modifiez un fichier `.blend` dans Blender :

1. **Système métrique `1:1` (`1 unité = 1 mètre`) :** Dans Blender (*Scene Properties → Units → Metric, Unit Scale = 1.0*). Dans Unity, `Scale Factor = 1` : un ours mesure ~2 m, un gland ~6 cm et le pont suspendu ~2,7 m.
2. **Origine (Point de pivot) centrée tout en bas `(0, 0, 0)` :** Le point orange d'origine dans Blender est placé sous les pattes, sous le tronc ou sous la base du rocher. Ainsi, poser un objet à `Y = 0` ou le peindre avec l'outil *Unity Terrain Tree/Detail* le pose exactement sur le sol sans qu'il s'enterre à moitié.
3. **Transformations figées (`Cmd + A` sur Mac / `Ctrl + A` sur PC → `All Transforms`) :** Dans Blender, vérifiez toujours dans le panneau `N` (*Item*) que `Location = (0, 0, 0)`, `Rotation = (0°, 0°, 0°)` et `Scale = (1, 1, 1)` avant d'enregistrer ou d'exporter en FBX (`Forward: -Z`, `Up: Y`, `Apply Transform / Bake Space Transform` coché). Cela élimine définitivement le bug classique de rotation `-90°` sur l'axe X dans Unity.
4. **Aucune caméra ni lumière dans les fichiers d'assets :** Supprimez toujours les objets `Camera`, `Light` et `Empty` par défaut de Blender. Un fichier d'asset ne doit contenir que son maillage `Mesh` afin que vos *Prefabs* Unity restent légers et propres.
5. **Normales orientées vers l'extérieur & feuillages double-face :** Dans Blender, activez *Viewport Overlays → Face Orientation* (tout doit apparaître en bleu ; si une face est rouge, sélectionnez tout en *Edit Mode* avec `A` puis faites `Shift + N` → *Recalculate Outside*). Les feuilles, fougères et pétales de ce pack possèdent une géométrie double-face pour être visibles sous tous les angles dans Unity.

### 3. Automatisation en 1 clic dans Unity avec le script inclus

Pour gagner du temps, un script d'automatisation Unity est fourni dans `00_Outils_Unity_et_Blender/EVORIA_UnityAssetPostprocessor.cs` :

1. Dans votre projet Unity, créez un dossier **`Assets/Editor/`** (s'il n'existe pas déjà) et glissez-y `EVORIA_UnityAssetPostprocessor.cs`.
2. Glissez ensuite vos dossiers de modèles 3D dans **`Assets/EVORIA/Models/`** : le script applique automatiquement `Scale Factor = 1`, `Bake Axis Conversion = true`, `Import Cameras = false` et `Import Lights = false`.
3. Dans la barre de menu tout en haut de Unity, cliquez sur **`EVORIA > Generer tous les Prefabs 3D (avec Colliders)`** :
   - Unity crée automatiquement **`Assets/EVORIA_Prefabs/`** avec les **63 Prefabs prêts à jouer** !
   - Les rochers, ruines, troncs et ponts reçoivent automatiquement un `MeshCollider` précis.
   - Les animaux et petites plantes reçoivent automatiquement un `BoxCollider` ajusté à leur volume.

### 4. Adapter les matériaux si vous utilisez Unity URP (Universal Render Pipeline)

Si votre projet Unity a été créé avec le template **Universal 3D (URP)** et que certains matériaux apparaissent roses (*pink*) ou trop mats à l'import :
1. Sélectionnez vos modèles dans le panneau *Project* → dans l'**Inspector**, ouvrez l'onglet **Materials** → cliquez sur **Extract Materials...** vers un dossier `Assets/EVORIA/Materials/`.
2. Sélectionnez tous les matériaux extraits, puis allez dans le menu Unity :
   - **Unity 2022 LTS :** `Edit > Rendering > Materials > Convert Selected Built-in Materials to URP`
   - **Unity 6 :** `Window > Rendering > Render Pipeline Converter` (cochez *Material Upgrade* → *Initialize And Convert*).
3. Pour le matériau **`eau_claire_mare`** (élément `55_mare_eau_berge_moussue`), passez `Surface Type` sur **Transparent**, `Smoothness` sur **`0.95`** et `Alpha` autour de **`170/255`** pour obtenir une eau limpide et réfléchissante.

---

## Étape 3 — Configurer GitHub & Git LFS sur `Flombt/EVORIA`

Les fichiers 3D (`.blend`, `.fbx`, `.glb`), textures (`.png`) et sons (`.wav`) sont des fichiers binaires : il est indispensable d'activer **Git LFS** dans votre dépôt GitHub pour éviter les blocages de limite de taille lors de vos `git push`.

1. À la racine de votre clone local `EVORIA`, activez Git LFS :
   ```bash
   git lfs install
   ```
2. Copiez le contenu de `00_Outils_Unity_et_Blender/gitattributes_EVORIA_exemple.txt` dans un fichier nommé **`.gitattributes`** à la racine du dépôt.
3. Dans votre fichier **`.gitignore`** Unity à la racine du dépôt, vérifiez la présence des exclusions suivantes (notamment les sauvegardes automatiques `.blend1` de Blender) :
   ```gitignore
   # Dossiers de cache Unity (ne jamais envoyer sur GitHub)
   [Ll]ibrary/
   [Tt]emp/
   [Oo]bj/
   [Bb]uild/
   [Bb]uilds/
   [Ll]ogs/
   [Uu]ser[Ss]ettings/

   # Sauvegardes automatiques Blender & macOS Finder
   *.blend1
   *.blend2
   .DS_Store
   ```
4. Ajoutez, commitez et poussez vos assets proprement :
   ```bash
   git add .gitattributes .gitignore
   git add .
   git commit -m "Ajout du pack de 63 assets 3D Blender/Unity et du guide d'integration"
   git push origin main
   ```

---

## Étape 4 (Optionnelle) — Remplacer un modèle par un scan IA photoréaliste

Les modèles 3D générés dans ce pack sont des **maillages procéduraux propres et légers**, idéaux pour construire immédiatement votre monde dans Unity, tester les collisions, le gameplay et les performances PC/Mac.

Si, plus tard dans la production d'**EVORIA**, vous souhaitez remplacer certains éléments clés (comme l'ours, le bison ou une ruine) par un maillage **photoréaliste texturé haute définition** :
1. Ouvrez le sous-dossier de l'élément souhaité et récupérez sa vignette isolée **`reference_<nom>.png`**.
2. Importez cette image dans un outil **Image-to-3D** (*Hunyuan3D 2*, *TRELLIS*, *Tripo3D* ou *Meshy*) et exportez le résultat en `.glb` ou `.fbx`.
3. Ouvrez ce maillage dans **Blender**, ajoutez un modificateur **Decimate** (*Collapse*) pour ramener le nombre de triangles entre `5 000` et `15 000`, placez l'origine à la base `(0, 0, 0)`, faites `Cmd + A → All Transforms`, et enregistrez par-dessus `<nom>.blend` / `<nom>.fbx` : votre *Prefab* Unity se mettra automatiquement à jour dans toutes vos scènes !

---

## Inventaire complet des 63 éléments inclus

### 1. Faune forestière (`01_Animaux_Foret` — 17 éléments)

| # | Sous-dossier | Fichier Blender / Unity | Description | Dimensions L × H × P (m) | Triangles |
| :-: | :--- | :--- | :--- | :---: | :---: |
| `01` | `01_ours_brun/` | `ours_brun.blend` / `ours_brun.fbx` | Ours brun | 0.84 × 1.41 × 2.12 m | 2 520 |
| `02` | `02_bison_europe/` | `bison_europe.blend` / `bison_europe.fbx` | Bison d'Europe | 0.89 × 2.08 × 2.56 m | 5 952 |
| `03` | `03_cerf_elaphe/` | `cerf_elaphe.blend` / `cerf_elaphe.fbx` | Cerf elaphe (male avec bois) | 0.85 × 2.33 × 1.76 m | 2 912 |
| `04` | `04_biche_chevreuil/` | `biche_chevreuil.blend` / `biche_chevreuil.fbx` | Biche / Chevreuil | 0.38 × 1.21 × 1.18 m | 2 488 |
| `05` | `05_loup_gris/` | `loup_gris.blend` / `loup_gris.fbx` | Loup gris | 0.42 × 0.99 × 1.72 m | 3 032 |
| `06` | `06_sanglier/` | `sanglier.blend` / `sanglier.fbx` | Sanglier | 0.48 × 1.00 × 1.55 m | 2 932 |
| `07` | `07_renard_roux/` | `renard_roux.blend` / `renard_roux.fbx` | Renard roux | 0.26 × 0.61 × 1.44 m | 3 520 |
| `08` | `08_blaireau/` | `blaireau.blend` / `blaireau.fbx` | Blaireau europeen | 0.37 × 0.39 × 1.01 m | 3 072 |
| `09` | `09_loutre/` | `loutre.blend` / `loutre.fbx` | Loutre d'Europe | 0.28 × 0.30 × 1.19 m | 2 472 |
| `10` | `10_castor/` | `castor.blend` / `castor.fbx` | Castor | 0.38 × 0.41 × 1.07 m | 2 492 |
| `11` | `11_chat_forestier/` | `chat_forestier.blend` / `chat_forestier.fbx` | Chat forestier sauvage | 0.23 × 0.48 × 0.99 m | 4 040 |
| `12` | `12_martre_des_pins/` | `martre_des_pins.blend` / `martre_des_pins.fbx` | Martre des pins | 0.18 × 0.31 × 0.91 m | 3 000 |
| `13` | `13_lievre/` | `lievre.blend` / `lievre.fbx` | Lievre d'Europe | 0.25 × 0.57 × 0.61 m | 2 184 |
| `14` | `14_ecureuil_roux/` | `ecureuil_roux.blend` / `ecureuil_roux.fbx` | Ecureuil roux avec gland | 0.16 × 0.32 × 0.32 m | 6 620 |
| `15` | `15_herisson/` | `herisson.blend` / `herisson.fbx` | Herisson | 0.19 × 0.16 × 0.28 m | 7 348 |
| `16` | `16_chouette_hulotte/` | `chouette_hulotte.blend` / `chouette_hulotte.fbx` | Chouette hulotte | 0.20 × 0.38 × 0.20 m | 3 916 |
| `17` | `17_chouette_effraie/` | `chouette_effraie.blend` / `chouette_effraie.fbx` | Chouette effraie | 0.20 × 0.38 × 0.20 m | 3 986 |

### 2. Arbres, souches et bois mort (`02_Arbres_Souches_et_Bois` — 10 éléments)

| # | Sous-dossier | Fichier Blender / Unity | Description | Dimensions L × H × P (m) | Triangles |
| :-: | :--- | :--- | :--- | :---: | :---: |
| `18` | `18_arbre_feuillu/` | `arbre_feuillu.blend` / `arbre_feuillu.fbx` | Arbre feuillu vert | 2.30 × 3.89 × 2.40 m | 6 100 |
| `19` | `19_buisson_vert/` | `buisson_vert.blend` / `buisson_vert.fbx` | Buisson feuillu dense | 1.59 × 1.20 × 1.42 m | 6 984 |
| `20` | `20_arbre_mort_perchoir/` | `arbre_mort_perchoir.blend` / `arbre_mort_perchoir.fbx` | Arbre mort noueux (perchoir) | 1.61 × 2.27 × 0.47 m | 940 |
| `21` | `21_tronc_arbre_coupe/` | `tronc_arbre_coupe.blend` / `tronc_arbre_coupe.fbx` | Tronc d'arbre coupe avec pousses | 0.96 × 1.78 × 0.48 m | 5 868 |
| `22` | `22_racines_arbre_entrelacees/` | `racines_arbre_entrelacees.blend` / `racines_arbre_entrelacees.fbx` | Racines d'arbre aeriennes | 1.51 × 1.22 × 1.35 m | 3 692 |
| `23` | `23_souche_arbre_rejets/` | `souche_arbre_rejets.blend` / `souche_arbre_rejets.fbx` | Souche d'arbre avec jeunes rejets | 0.99 × 0.92 × 0.99 m | 3 512 |
| `24` | `24_branche_bois_mort/` | `branche_bois_mort.blend` / `branche_bois_mort.fbx` | Grosse branche de bois mort | 1.14 × 0.40 × 0.34 m | 680 |
| `25` | `25_branche_chene_lichen/` | `branche_chene_lichen.blend` / `branche_chene_lichen.fbx` | Branche de chene avec lichen | 0.91 × 0.34 × 0.37 m | 2 012 |
| `26` | `26_fagot_brindilles/` | `fagot_brindilles.blend` / `fagot_brindilles.fbx` | Tas de brindilles seches | 0.44 × 0.06 × 0.20 m | 504 |
| `27` | `27_bois_flotte_branches_seches/` | `bois_flotte_branches_seches.blend` / `bois_flotte_branches_seches.fbx` | Ensemble de bois flotte | 0.82 × 0.06 × 0.68 m | 528 |

### 3. Plantes, feuilles et champignons (`03_Plantes_Feuilles_et_Champignons` — 17 éléments)

| # | Sous-dossier | Fichier Blender / Unity | Description | Dimensions L × H × P (m) | Triangles |
| :-: | :--- | :--- | :--- | :---: | :---: |
| `28` | `28_motte_fleurs_sauvages/` | `motte_fleurs_sauvages.blend` / `motte_fleurs_sauvages.fbx` | Motte d'herbe et fleurs sauvages | 0.70 × 0.57 × 0.72 m | 11 864 |
| `29` | `29_parterre_fleurs_prairie/` | `parterre_fleurs_prairie.blend` / `parterre_fleurs_prairie.fbx` | Parterre fleuri de prairie | 0.90 × 0.42 × 0.77 m | 17 080 |
| `30` | `30_massif_fougeres_rochers/` | `massif_fougeres_rochers.blend` / `massif_fougeres_rochers.fbx` | Massif de fougeres et rochers | 1.04 × 0.39 × 0.97 m | 15 072 |
| `31` | `31_buisson_fougeres_dense/` | `buisson_fougeres_dense.blend` / `buisson_fougeres_dense.fbx` | Buisson dense de fougeres | 1.04 × 0.30 × 1.03 m | 20 008 |
| `32` | `32_fronde_fougere/` | `fronde_fougere.blend` / `fronde_fougere.fbx` | Fronde de fougere isolee | 0.23 × 0.05 × 0.48 m | 1 004 |
| `33` | `33_touffe_herbe_racines/` | `touffe_herbe_racines.blend` / `touffe_herbe_racines.fbx` | Touffe d'herbe avec racines | 0.57 × 0.40 × 0.57 m | 4 168 |
| `34` | `34_touffe_mousse_ecorce/` | `touffe_mousse_ecorce.blend` / `touffe_mousse_ecorce.fbx` | Motte de mousse sur ecorce | 0.33 × 0.11 × 0.22 m | 7 388 |
| `35` | `35_plantes_carnivores_sarracenie/` | `plantes_carnivores_sarracenie.blend` / `plantes_carnivores_sarracenie.fbx` | Plantes carnivores sarracenies | 0.58 × 0.38 × 0.50 m | 6 320 |
| `36` | `36_feuille_erable/` | `feuille_erable.blend` / `feuille_erable.fbx` | Feuille d'erable verte | 0.15 × 0.01 × 0.19 m | 664 |
| `37` | `37_feuille_chene/` | `feuille_chene.blend` / `feuille_chene.fbx` | Feuille de chene verte | 0.09 × 0.01 × 0.18 m | 360 |
| `38` | `38_rameau_eucalyptus/` | `rameau_eucalyptus.blend` / `rameau_eucalyptus.fbx` | Rameau d'eucalyptus | 0.40 × 0.03 × 0.25 m | 1 200 |
| `39` | `39_pomme_de_pin/` | `pomme_de_pin.blend` / `pomme_de_pin.fbx` | Pomme de pin ouverte | 0.11 × 0.12 × 0.11 m | 1 664 |
| `40` | `40_gland_chene/` | `gland_chene.blend` / `gland_chene.fbx` | Gland de chene avec cupule | 0.05 × 0.07 × 0.05 m | 616 |
| `41` | `41_baie_cynorhodon/` | `baie_cynorhodon.blend` / `baie_cynorhodon.fbx` | Baie de cynorhodon (eglantier) | 0.05 × 0.07 × 0.05 m | 656 |
| `42` | `42_champignon_cepe/` | `champignon_cepe.blend` / `champignon_cepe.fbx` | Champignon cepe / bolet | 0.17 × 0.23 × 0.17 m | 1 396 |
| `43` | `43_groupe_cepes_girolles/` | `groupe_cepes_girolles.blend` / `groupe_cepes_girolles.fbx` | Groupe de cepes et girolles | 0.44 × 0.23 × 0.25 m | 6 096 |
| `44` | `44_tronc_mort_champignons/` | `tronc_mort_champignons.blend` / `tronc_mort_champignons.fbx` | Tronc mort moussu et champignons | 0.80 × 0.38 × 0.24 m | 14 404 |

### 4. Rochers, galets, sols et mare (`04_Rochers_Sols_et_Nature` — 12 éléments)

| # | Sous-dossier | Fichier Blender / Unity | Description | Dimensions L × H × P (m) | Triangles |
| :-: | :--- | :--- | :--- | :---: | :---: |
| `45` | `45_rocher_sombre_moussu/` | `rocher_sombre_moussu.blend` / `rocher_sombre_moussu.fbx` | Gros rocher sombre moussu | 1.08 × 0.79 × 0.84 m | 2 220 |
| `46` | `46_rocher_fissure_moussu/` | `rocher_fissure_moussu.blend` / `rocher_fissure_moussu.fbx` | Gros rocher fissure avec mousse | 1.11 × 0.82 × 0.91 m | 4 680 |
| `47` | `47_affleurement_rocheux_moussu/` | `affleurement_rocheux_moussu.blend` / `affleurement_rocheux_moussu.fbx` | Affleurement rocheux moussu | 1.39 × 0.89 × 0.87 m | 5 232 |
| `48` | `48_amas_rochers_clairs/` | `amas_rochers_clairs.blend` / `amas_rochers_clairs.fbx` | Amas de rochers calcaires clairs | 0.93 × 0.73 × 0.68 m | 1 760 |
| `49` | `49_roche_volcanique_poreuse/` | `roche_volcanique_poreuse.blend` / `roche_volcanique_poreuse.fbx` | Roche volcanique poreuse | 0.44 × 0.27 × 0.29 m | 2 448 |
| `50` | `50_galets_riviere/` | `galets_riviere.blend` / `galets_riviere.fbx` | Groupe de galets de riviere | 0.43 × 0.08 × 0.29 m | 2 772 |
| `51` | `51_galets_clairs/` | `galets_clairs.blend` / `galets_clairs.fbx` | Groupe de galets gris clair | 0.29 × 0.07 × 0.26 m | 2 376 |
| `52` | `52_cairn_pierres_empilees/` | `cairn_pierres_empilees.blend` / `cairn_pierres_empilees.fbx` | Cairn de pierres empilees | 0.35 × 0.33 × 0.26 m | 3 680 |
| `53` | `53_plaque_terre_cailloux/` | `plaque_terre_cailloux.blend` / `plaque_terre_cailloux.fbx` | Plaque de sol terre et cailloux | 0.51 × 0.07 × 0.38 m | 14 668 |
| `54` | `54_coquillage_saint_jacques/` | `coquillage_saint_jacques.blend` / `coquillage_saint_jacques.fbx` | Coquillage Saint-Jacques | 0.21 × 0.03 × 0.11 m | 2 832 |
| `55` | `55_mare_eau_berge_moussue/` | `mare_eau_berge_moussue.blend` / `mare_eau_berge_moussue.fbx` | Mare d'eau et berge moussue | 1.19 × 0.41 × 0.97 m | 18 184 |
| `56` | `56_terrier_blaireau_champignons/` | `terrier_blaireau_champignons.blend` / `terrier_blaireau_champignons.fbx` | Terrier en terre et champignons | 1.13 × 0.46 × 0.96 m | 3 768 |

### 5. Ruines anciennes et structures (`05_Ruines_et_Structures` — 7 éléments)

| # | Sous-dossier | Fichier Blender / Unity | Description | Dimensions L × H × P (m) | Triangles |
| :-: | :--- | :--- | :--- | :---: | :---: |
| `57` | `57_pilier_pierre_lierre/` | `pilier_pierre_lierre.blend` / `pilier_pierre_lierre.fbx` | Pilier ancien en pierre et lierre | 0.57 × 1.24 × 0.57 m | 4 932 |
| `58` | `58_arche_pierre_ruine_lierre/` | `arche_pierre_ruine_lierre.blend` / `arche_pierre_ruine_lierre.fbx` | Arche en pierre en ruine et lierre | 1.43 × 1.82 × 0.47 m | 4 980 |
| `59` | `59_mur_briques_ruine_lierre/` | `mur_briques_ruine_lierre.blend` / `mur_briques_ruine_lierre.fbx` | Mur de briques effondre et lierre | 1.41 × 1.15 × 0.32 m | 9 156 |
| `60` | `60_pont_suspendu_bois_cordes/` | `pont_suspendu_bois_cordes.blend` / `pont_suspendu_bois_cordes.fbx` | Pont suspendu en bois et cordes | 2.70 × 0.86 × 0.66 m | 6 520 |
| `61` | `61_wagonnet_mine_rouille_rails/` | `wagonnet_mine_rouille_rails.blend` / `wagonnet_mine_rouille_rails.fbx` | Wagonnet de mine rouille sur rails | 1.42 × 0.82 × 0.73 m | 3 420 |
| `62` | `62_pot_terre_cuite_casse_succulentes/` | `pot_terre_cuite_casse_succulentes.blend` / `pot_terre_cuite_casse_succulentes.fbx` | Pot en terre cuite casse et succulentes | 0.36 × 0.37 × 0.31 m | 3 984 |
| `63` | `63_croix_celtique_pierre/` | `croix_celtique_pierre.blend` / `croix_celtique_pierre.fbx` | Croix celtique ancienne en pierre | 0.62 × 1.07 × 0.38 m | 1 856 |

---

## Licence

L'ensemble des maillages 3D procéduraux, scripts Python Blender et scripts C# Unity générés dans ce pack sont **100 % libres de droits (CC0 / Domaine Public)** pour le projet **EVORIA** (usage personnel, open-source sur GitHub ou commercial sur PC et Mac).
