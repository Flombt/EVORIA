# WAT-057 · Coût de rendu

Player Windows Development dans une copie isolée EVORIA. Unity 6000.2.13f1, HDRP 17.2.0, D3D12, RTX 5070 Ti Laptop GPU. Caméra HDRP hors écran à 1920 × 1080, profil Ultra, VSync désactivée. Quatre séries de 180 trames par configuration après 78 trames de chauffe. Les allocations sont celles remontées par le pilote via Unity. [Plateforme](Evidence/Plateforme.txt) · [Données brutes](Evidence/Trames.csv) · [Rejeu](Evidence/Trames_rejeu.csv)

Les requêtes D3D12 encadrent une prise par deux marqueurs sur la file graphique, éventuelles attentes incluses. Les écarts comparent les p95 au sein de chaque série. Un écart négatif ou un changement de signe indique que le différentiel est du même ordre que la dispersion. Les budgets portent sur le plus grand écart mesuré. Le tableau par configuration utilise l’ensemble des trames. [Méthode D3D12](https://learn.microsoft.com/en-us/windows/win32/direct3d12/timing)

## T61 · Transparence, brume et LOD

**Pass dans le laboratoire.** Delta GPU p95 eau complète de 0,518 ms en proche pour un budget de 1,60 ms, et de 0,578 ms pour trois chutes lointaines pour un budget de 1,10 ms.

Écart médian de GPU par série en proche, -0,076 à 0,090 ms pour l’alpha de la lame et -0,057 à 0,166 ms pour la brume sur le profil alpha. Pour trois chutes lointaines, 0,005 à 0,080 ms avec alpha forcé et 0,031 à 0,089 ms avec la brume sur le profil distant. Le profil de pose conserve l’opaque en L2.

Les seuils ont été échantillonnés de part et d'autre. Une lame était active jusqu'à 179,95 m puis le rendu a été coupé après 180 m. Proche, au sein du panache et au loin, 240 trames par cas de vent. Zéro trame avec un sommet de carte hors boîte. Le vent de stress entraîne davantage de réductions et de cartes écartées. [Coupes de LOD](Evidence/Coupes_LOD.csv) · [Confinement](Evidence/Confinement_brume.csv) · [Prises](Evidence/Unity_couches.png)

## T62 · Couches du ravin forestier

**Pass dans le ravin témoin.** Le différentiel GPU p95 à l’activation de l’eau va de 0,181 à 0,532 ms en proche et de -0,019 à 0,345 ms en panorama. Les arbres, les voiles de météo locale et les lumières directes ont été coupés tour à tour. Le panorama comprend trois chutes. [Prises du ravin](Evidence/Unity_ravin.png)

## Résultats par configuration

| Scénario | Vue | Couches | n GPU / n | GPU médian (ms) | GPU p95 (ms) | CPU principal p95 (ms) | Allocation graphique max. (Mio) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| T61 | proche | Socle | 720 / 720 | 2,073 | 2,784 | 2,815 | 727,8 |
| T61 | proche | Eau opaque | 720 / 720 | 2,148 | 2,728 | 2,720 | 727,8 |
| T61 | proche | Eau transparente | 720 / 720 | 2,184 | 2,817 | 2,877 | 727,8 |
| T61 | proche | Avec brume | 720 / 720 | 2,266 | 2,895 | 2,922 | 727,8 |
| T61 | proche | Complet | 720 / 720 | 2,436 | 2,998 | 3,033 | 727,8 |
| T61 | loin | Socle | 720 / 720 | 2,048 | 2,542 | 2,580 | 727,7 |
| T61 | loin | Eau opaque | 720 / 720 | 2,106 | 2,676 | 2,719 | 727,8 |
| T61 | loin | Profil distant | 720 / 720 | 2,154 | 2,916 | 2,990 | 727,8 |
| T61 | loin | Alpha forcé | 720 / 720 | 2,153 | 2,660 | 2,752 | 727,8 |
| T61 | loin | Complet | 720 / 720 | 2,223 | 2,863 | 2,914 | 727,7 |
| T62 | proche | Complet | 720 / 720 | 2,478 | 3,189 | 3,254 | 727,8 |
| T62 | proche | Sans eau | 720 / 720 | 2,233 | 2,918 | 3,004 | 727,8 |
| T62 | proche | Sans arbres | 720 / 720 | 2,372 | 2,957 | 3,027 | 727,8 |
| T62 | proche | Sans météo | 720 / 720 | 2,406 | 3,378 | 3,489 | 727,8 |
| T62 | proche | Sans lumière directe | 720 / 720 | 2,059 | 2,441 | 2,507 | 727,8 |
| T62 | panorama | Complet | 720 / 720 | 2,254 | 2,934 | 2,965 | 727,7 |
| T62 | panorama | Sans eau | 720 / 720 | 2,165 | 2,843 | 2,849 | 727,7 |
| T62 | panorama | Sans arbres | 720 / 720 | 2,305 | 2,930 | 2,970 | 727,7 |
| T62 | panorama | Sans météo | 720 / 720 | 2,289 | 2,902 | 2,984 | 727,7 |
| T62 | panorama | Sans lumière directe | 720 / 720 | 1,912 | 2,317 | 2,404 | 727,8 |

![Graphique des coûts CPU et GPU par couche](Evidence/Cout_couches.png)
