# Audit des appuis et raccords Blender

Utiliser le [script d’audit EVORIA](../../../../Tools/Blender/audit_nature.py) sur une scène existante, pour vérifier la [pose NAT-12](grounding.md) et les [raccords SOIL](../../evoria-advanced-soil-earth-engineering/references/modular-surface-contract.md). Les mesures exploitent le maillage évalué du calque au moment demandé. Le script lit le fichier Blender et écrit ses mesures sur la sortie standard.

## Construire le profil de contrôle

Déclarer `scene`, `view_layer`, une liste facultative `frames` et `checks` avec un `id` distinct par contrôle. En l’absence de `frames`, l’audit utilise l’image courante enregistrée. Les positions et distances suivent le datum du projet, en mètres, avec Z vers le haut et une unité Blender par mètre. Les surfaces sont des maillages déclarés par le nom de l’objet du calque. Pour un élément de collection instanciée, indiquer `{"object":"Instance","member":"Maillage"}`. Pour Geometry Nodes, désigner la branche maillée du support évalué et fournir les points de pose du lot dans leur repère documenté.

Choisir les témoins et les limites à partir du profil de sol, de la taille et du rôle de l’organe ou du corridor. Utiliser une coupe et une sélection stables pour comparer des révisions ou deux relances procédurales. Contrôler plusieurs appuis répartis sur l’empreinte, les sections inférieure et supérieure des racines, puis les zones de débord et les organes aériens utiles. Répéter aux images pertinentes en cas d’animation.

| Type de contrôle | Entrées d’un contrôle | Mesure |
|---|---|---|
| `contacts` | `object`, `support`, `samples`. Chaque point porte un `id` et `anchor: true`, `point_local_m` ou `vertex`. Ajouter `member` pour un point ou un sommet de la collection instanciée. | Écart signé entre la hauteur du point évalué et le support sondé au même XY. Appliquer `gap_m` en `[minimum, maximum]`, avec `null` pour une borne ouverte. `anchor: true` lit `evoria_ground_anchor_local_m` et accepte la tolérance symétrique `evoria_ground_tolerance_m` en l’absence de `gap_m`. Un écart négatif est une profondeur sous le support. |
| `clearance` | `support`, `obstacles`, `samples_xy_m`, `above_support_m` en `[bas, haut]`. | Intersections des segments verticaux dans le volume utile, à la hauteur mesurée depuis le support. Relever les obstacles et leur hauteur. Répartir les sondes au centre et sur les bords du passage. |
| `root_burial` | `object` instance d’arbre, `members`, `supports`, `max_gap_m` négatif ou nul. | Sonder le sol évalué au XY de chaque sommet marqué par l’attribut évalué `evoria_root_burial_check` de type BOOLEAN/POINT. Comptabiliser l’écart maximal, les dépassements et les appuis indéterminés. Vérifier le collet séparément avec `contacts`. |
| `collar_cover` | `object` doté de `evoria_wood_contour_bands_m`, `carriers` par famille, `margin_m`, `max_empty_sectors`. | Comparer les origines des instances à la circonférence du fût échantillonnée. Compter la végétation, la matière organique et les secteurs vides. Les sondes vérifient la présence d’instances. Contrôler aussi les organes visibles et leurs points de contact dans la vue 3D. |
| `seam` | `surfaces` avec les deux supports, `samples_xy_m`, `max_height_delta_m`, `max_normal_delta_deg`, éventuellement `max_field_delta` par nom de champ. | Comparer les cotes, normales géométriques et valeurs de champs aux mêmes XY sur les deux supports. |
| `transition` | `support`, `samples_xy_m` ordonnés le long d’une coupe, `field`, `start_range`, `end_range` et `max_delta_per_m`. | Vérifier les valeurs aux deux bouts et les variations entre sondes, en unités de champ par mètre. Échantillonner finement à travers l’épaule, particulièrement près des changements de profils et des ports. |

Les champs de `seam` et `transition` sont des attributs évalués `FLOAT` sur les sommets, interpolés sur le triangle touché. Les contrôles utilisent la première face rencontrée en descendant sur le support déclaré. Pour une station à plusieurs étages, fournir la surface porteuse de l’étage visé. Garder les accessoires et couches décoratives hors de la requête du sol. Choisir les obstacles selon l’usage et les recouvrements permis par les profils.

Un index `vertex` suit un point déformé quand la topologie évaluée garde cet index sur les images sondées. Un `point_local_m` suit la transformation de l’objet ou du membre. Pour mesurer la flexion d’un organe, utiliser son sommet évalué ou un repère animé.

## Exécuter le contrôle

Exemple de profil minimal pour rejouer le collet d’une fougère de la candidate M01 à partir du fichier référencé dans le [registre de la parcelle](../../../../docs/ASSET_REGISTER.md#bibliothèque-blender-prête). Pour une revue de pose, compléter le profil par des points d’organe et d’appui.

```json
{
  "scene": "EVORIA_PREVIEW",
  "view_layer": "01 · Summer noon",
  "frames": [53, 149],
  "checks": [{
    "id": "collet-fougere-02",
    "type": "contacts",
    "object": "Male fern · 02",
    "support": "SOIL-049 · Evaluated continuous bank and tread",
    "samples": [{"id": "emergence", "anchor": true}]
  }]
}
```

```text
blender --background --factory-startup --offline-mode --disable-autoexec source.blend --python-exit-code 1 --python Tools/Blender/audit_nature.py -- --profile emplacement.json
```

Un profil embarqué en bloc Texte Blender s’exécute avec `--profile-text` et le nom du bloc. Lire la ligne JSON pour les mesures, l’image et le résultat par contrôle. `PASS` indique que les mesures demandées satisfont le profil. `FAIL` relève un écart ou une intersection observée. `UNKNOWN` signale une donnée ou un appui manquant. Le processus retourne un code non nul si une mesure échoue, reste indéterminée ou si le profil est invalide. Pour l’admission procédurale, garder l’identifiant du candidat et le motif selon l’[interface NAT-12](interfaces.md).

Compléter l’échantillonnage par l’inspection de la silhouette, des volumes entre les rayons, de la stabilité des appuis et de la couture sous un autre angle. Pour un port, vérifier aussi le datum, la convention de coupe, la largeur, les tangentes et les contraintes propres au domaine. Un champ mesuré représente la donnée déclarée, dont l’effet sur le matériau ou la distribution se juge dans Blender. [Ports TRL](../../evoria-advanced-natural-trails-engineering/references/modular/assembly-contract.md#ports-et-tolérances) · [Ports WAT](../../evoria-advanced-waterways-engineering/references/modular/ports-and-profiles.md)
