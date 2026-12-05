# Rapport d’essai d’un fluide

Utiliser ce gabarit si un relevé d’essai structuré est demandé. Sélectionner les scénarios utiles au phénomène et au périmètre.

## Configuration reproductible

| Élément | Valeur |
|---|---|
| Scène, station, révision Git et build | |
| Version Unity, HDRP, Shader Graph et VFX Graph | |
| OS, matériel, API, pilote et nature du build | |
| Qualité, résolution interne et externe, AA/upscaling, VSync et limiteur | |
| Profils, frontières, débit, température, lumière et météo | |
| Seed, pas de simulation, sous-pas, résolution du domaine et méthode | |
| Transformations caméra, FOV et trajectoire horodatée | |
| Étapes, période d’échauffement, durée et nombre d’échantillons | |

## Résultats

| Critère fixé avant essai | Attendu, unité et tolérance | Mesuré ou observé | Preuve et statut |
|---|---|---|---|
| Stabilité, frontières et conservation selon la méthode | | | |
| Échelle, optique, reflets, interfaces et intégration | | | |
| Mouvement, changements de qualité et causes environnementales | | | |
| CPU main/render, GPU, temps de trame médian, p95 et p99 | | | |
| VRAM des ressources et pic, réactivation, allocations et passes | | | |
| Maintenabilité, ajout d’un profil et repli sur la cible | | | |

- Reproduction des défauts, avec caméra, déclencheur et options
- Liens vers captures Unity, séquences, export du bilan et enregistrement Profiler
- Décision et écarts à vérifier. Reporter les résultats confirmés dans [VALIDATION.md](../../../../../docs/VALIDATION.md)
