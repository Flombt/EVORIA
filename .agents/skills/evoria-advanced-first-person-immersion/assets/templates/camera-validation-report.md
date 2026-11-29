# Rapport d’essai de caméra

## Configuration

| Élément | Valeur |
|---|---|
| Scène, station, révision et build | |
| Éditeur, pipeline, Input System et packages optionnels | |
| Matériel, API, qualité, résolution interne et sortie, aspect, AA et limite de cadence | |
| Profil de locomotion, confort et optique, état météo, lumière et graine | |
| Pose initiale, trajet, horloge, entrées horodatées et repères communs | |
| Durée, échauffement, nombre de trames et outil de capture | |

## Preuves

| Critère | Attendu et tolérance | Mesure ou observation | Statut et preuve |
|---|---|---|---|
| Entrée, vitesse réelle, regard et contact physique | | | |
| Hauteur, position, rotation et FOV aux repères | | | |
| Contrôle avec tous les effets secondaires coupés | | | |
| Continuité des changements de météo, milieu et profil | | | |
| Lisibilité en mouvement, image, son et confort observé | | | |
| Temps de trame, CPU/GPU, allocations et passes | | | |

## Comparer deux traces

Les CSV d’exemple contiennent des données synthétiques. Exporte une ligne par repère commun depuis l’échantillonnage de la pose finale, avec position monde en mètres et quaternion unitaire `x,y,z,w`. Enregistre `time_s` comme temps prévu de scénario au repère, le FOV vertical en degrés et le nombre d’appuis cumulé depuis le début de la relecture. Les repères sont uniques et ordonnés. Les horodatages croissent strictement et doivent correspondre à ±1 microseconde. Le nom et le nombre de repères ainsi que le nombre d’appuis par repère doivent correspondre. Les tolérances de position, orientation et FOV sont choisies avant l’essai.

```powershell
$skill = '.agents/skills/evoria-advanced-first-person-immersion'
python "$skill/scripts/compare_camera_traces.py" "$skill/assets/examples/camera-trace-reference.csv" "$skill/assets/examples/camera-trace-variant.csv" --position-m 0.005 --rotation-deg 0.1 --fov-deg 0.1
```

Joins les traces aux captures réelles et aux enregistrements de profilage. Le comparateur vérifie les états aux repères. Le mouvement entre repères, le confort et la qualité du rendu se jugent sur le trajet observé. Reporter les résultats constatés dans [VALIDATION.md](../../../../../docs/VALIDATION.md).
