# Mesures sur six crânes de mâles adultes de Yellowstone

Ces valeurs ont été recalculées à partir des coordonnées 3D brutes de six crânes de mâles adultes du jeu de données de Bujnáková et al. Elles donnent une échelle et des proportions comparatives pour la structure osseuse sous le visage. La photo choisie pour le sujet guide les oreilles, la truffe, l’ouverture des yeux et l’enveloppe musculaire. Les intervalles sont les minima et maxima de ces six individus. [Article et méthode](https://onlinelibrary.wiley.com/doi/10.1111/ddi.70228) · [Coordonnées brutes et définitions des points](https://doi.org/10.6084/m9.figshare.30746732)

| Mesure osseuse | Repères 3D de la publication | Médiane | Min.–max. | Médiane relative à la longueur de référence |
|---|---|---:|---:|---:|
| Longueur de référence | Prosthion `1` au milieu des deux points postérieurs des condyles occipitaux `51` et `52` | 24,7 cm | 23,5–25,6 cm | 100 % |
| Longueur du segment nasal médian | Avant des os nasaux `2` au nasion `3` | 9,2 cm | 8,4–10,4 cm | 36,6 % |
| Largeur frontale aux repères latéraux | `23` à `27` | 6,7 cm | 6,0–7,7 cm | 27,0 % |
| Largeur entre les repères zygomatiques antérieurs | `29` à `36` | 9,4 cm | 9,2–9,8 cm | 38,2 % |
| Largeur entre les repères zygomatiques postérieurs | `31` à `38` | 14,0 cm | 13,5–14,8 cm | 57,6 % |
| Distance entre les fosses mandibulaires | `45` à `49` | 5,7 cm | 5,1–6,3 cm | 22,7 % |

La longueur de référence ci-dessus utilise les points disponibles dans le jeu. Pour comparer à une autre publication, aligne la définition des extrémités avant de rapprocher les chiffres. La largeur zygomatique du tableau se prend aux points nommés. La largeur maximale du crâne se relève avec ses propres repères. Dans Blender, place les points sur la structure osseuse de contrôle et repère les fosses de l’articulation temporo-mandibulaire à gauche et à droite. Les volumes externes s’ajustent ensuite sur les photos.

## Comparaison sur un même individu

Pour travailler avec un ensemble de cotes cohérent, pars par exemple du crâne de 302M, inventaire `0302M_199478`. Ses distances arrondies dans l’ordre du tableau donnent 24,5 cm, 9,2 cm, 7,7 cm, 9,7 cm, 14,7 cm et 6,3 cm. La même collection publie une photo du spécimen. Compare l’ensemble à la cible visuelle et ajuste si l’individu retenu pour le modèle présente des proportions différentes. [Photo NPS du crâne de 302M](https://commons.wikimedia.org/wiki/File:YELL_199478-_302M_wolf_skull_(52845099027).jpg) · [Projet de numérisation de Yellowstone](https://scholarworks.umt.edu/gsrc/2025/posters/2/)

## Reproduire le calcul

1. Dans `Covariates_all.csv`, repère les lignes `Yellowstone_*` du jeu crânien et les identifiants mâles portant `M` dans le numéro de musée. Les six individus retenus sont les spécimens `0120M_130954`, `0204M_130944`, `0302M_199478`, `0697M_199494`, `0636M_203210` et `0802M_203220`. Le spécimen `0147M_199475` est écarté de ce calcul parce que le point 51 contient un code de donnée manquante `9999`.
2. Ouvre les fichiers correspondants dans `CRANIUM/Landmarks_skull`. L’en-tête déclare des points bruts en centimètres, avec XYZ groupés par triplets et un premier point numéroté 1. Le classeur `Templates and examples/Global wolf morphology - pre-template landmarks.xlsx` décrit les positions anatomiques. Les calculs utilisent des points fixes.
3. Calcule la distance euclidienne entre les points nommés. Pour la première ligne, construis le milieu de `51` et `52` avant de calculer la distance à `1`. Pour les proportions, divise chaque distance par la longueur de référence du même individu puis calcule la médiane des six rapports. Arrondis après l’agrégation. [Jeu de données](https://doi.org/10.6084/m9.figshare.30746732) · [Fiche de métadonnées et téléchargement via l’API publique](https://api.figshare.com/v2/articles/30746732)
