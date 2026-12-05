# Construire un sol en Blender

## Enchaîner les branches éditables

1. **Choisir la structure.** Relever la station, la texture, les fractions, les vides et les transitions. Reprendre le terrain ou module GEO en mètres, avec datum, relief, pente et limites. Caler une référence nue avant de répartir les détails à la [bonne échelle](pbr-microrelief-and-scale.md).
2. **Former la géométrie porteuse.** Sur une copie de travail, utiliser le groupe métrique V2 au bon pas de maille. Former les poches et le relief des états tassés ou meubles. Vérifier les ruptures et pores utiles en solide. Employer géométrie de proximité, sculpture ou déplacement local pour des formes de taille inférieure au pas. Pour les surplombs et coupes, utiliser un volume dédié et des ports.
3. **Assembler les fractions.** Sélectionner des agrégats de plusieurs formes et tailles, granulats GEO et organiques NAT. Réutiliser les collections et superposer les bandes par profil de station. Enfouir et former les bourrelets locaux. Évaluer les appuis et les exclusions des volumes après le montage physique. Porter le détail optique par le matériau V2 et les cartes pertinentes.
4. **Placer et contrôler.** Faire accepter les emprises par NAT-12 après le [contrat de contact](vegetation-contact-and-transitions.md). Qualifier la terre nue, contrôler les raccords et réafficher la végétation à hauteur humaine. Publier selon [Model First](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). [Inspection macro](quality-and-performance.md#inspection-dans-blender)

## Noyau V2 et paramètres

[soil_v2.py](../scripts/soil_v2.py) construit une seule version du groupe `EVORIA Soil Microstructure V2` et du shader `EVORIA Soil Surface V2` par fichier. Le groupe combine matrice, limites fragmentées et interstices. Les reliefs sont évalués sur le maillage qui les porte. Le shader consomme l’état de surface et des cartes indépendantes. Les [profils de travail](../assets/soil-v2-profiles.json) couvrent prairie, humus, sable, limon et terre caillouteuse. Le catalogue SOIL garde ses 60 usages, ses alias et leurs propriétaires. Mapper l’entrée au profil ou au mélange compatible et étalonner sur le témoin. Les réglages de départ sont des cibles artistiques.

| Paramètres | Utilisation |
|---|---|
| Emprise, repère et seed | L’emprise vient de la surface existante et des limites XY des candidats. L’origine et la graine en monde régissent les champs communs. Adopter les mêmes repères et règles aux frontières. |
| Relief et détail physique | `macro_size_m`, `macro_relief_m`, `aggregate_size_m`, `aggregate_relief_m`, `pore_depth_m`. Amplitudes en mètres reliées au calibre. `edge_warp`, `connectedness` et `fragmentation` règlent l’irrégularité, la taille des faces liées et l’émiettement, avec des valeurs bornées par le profil. Le relief réel exige une résolution qui le représente. |
| Organisation et états | `compaction`, `erosion`, `organic_cover`, `mineral_exposure`, `wetness`, masques bornés 0–1 ou champs flottants sur points. La composition des fractions appartient à la station. Le mouillage consomme les fournisseurs communs. |
| Granulométrie, gravillons et racines | `components` regroupe type, bande de diamètre en m, densité par m² projeté et fourchette de fraction d’émergence. En racines, le diamètre indique l’épaisseur, la longueur vient de l’organe. Les densités donnent des candidats, filtrés par station et emprises. |
| Détail optique | `grain_m`, `microheight_m`, `dry_roughness`, `retention` et couleurs par phase. Cartes facultatives de couleur, rugosité, normale +Y et hauteur. Utiliser l’emprise réelle du scan et les champs adaptés. |

Le [profil GEO/NAT](soil-structure-and-profiles.md) établit les unités. Une exposition visuelle représente une fraction de surface ou un masque artistique. Une fraction mesurée massique ou volumique garde sa base. Ne pas additionner des fractions de bases différentes. Conserver la résolution locale, la pente maximale du profil et les fenêtres de détail. Définir les prototypes de gravillons et les variantes internes avant le placement à l’aide de la [méthode de granulométrie](granular-geometry-and-aggregates.md).

### Exemple sur une copie de production

Appeler les fonctions dans un script de travail Blender. Ici `Surface de pose` et `site_compaction` existent déjà, l’attribut est flottant sur points. Renseigner seulement les champs disponibles. Affecter la matière aux faces de la peau qui la demandent, tout en préservant les matériaux existants de coupe, clastes et débris.

```python
import sys
import bpy

sys.path.insert(0, r"D:/EVORIA/.agents/skills/evoria-advanced-soil-earth-engineering/scripts")
from soil_v2 import add_relief, component_sites, profile, soil_material

ground = bpy.data.objects["Surface de pose"]
recipe = profile("prairie")
recipe["geometry"]["aggregate_size_m"] = 0.020
add_relief(ground, recipe, seed=231, fields={"compaction": "site_compaction"})
material = soil_material(recipe)
sites = component_sites((-0.5, -0.5, 0.75, 0.5), recipe, seed=231)
```

Utiliser le groupe sur un maillage aux axes XY et à l’échelle métrique appliqués. La translation de l’objet fournit l’origine par défaut. Passer `origin_offset_m` lorsque le secteur a une origine commune décalée. Pour un relief intermédiaire déjà construit, réduire ou neutraliser sa bande dans le réglage. Garder les groupes et modificateurs éditables. La V1 [historique](../assets/soil-metric-relief.nodes.json) peut précéder une correction locale choisie sur une reprise. Le groupe V2 s’ajoute à une copie en conservant les sources.

Les candidats portent une clé stable composée du profil, de la variante, de la cellule, de la bande et du tirage. Ils donnent aussi diamètre, orientation, émergence et seuil de sélection. Employer le même profil, la même variante, la même graine et le même ordre de bandes pour conserver les clés. Pour plusieurs réglages d’un même profil, transmettre des clés `variant` stables. Calculer `mask_threshold < admissibilité` avec le champ de texture et de station, puis valider appui, emprise et voisinage avant d’instancier. En bande de mélange, conserver les clés de chaque profil et appliquer les poids communs du [contrat de raccord](modular-surface-contract.md#calculer-et-vérifier-un-raccord). Résoudre les conflits d’empreintes des deux jeux de candidats avec NAT-12 avant de valider leur propriétaire. Cartographier `soil_organic_cover`, `soil_wetness` et les autres attributs sur les prototypes ou le domaine Instance lorsque le moteur les expose. Dans le doute, vérifier les attributs rendus ou matérialiser sur la branche utile. À défaut le matériau utilise les valeurs du profil.

Pour mélanger des cartes, passer par exemple `textures={"color": image_color, "normal": image_normal}` et `texture_size_m=(largeur, hauteur)`. La couche UV `Soil Metric XY` s’exprime en mètres dans le repère du coupon. Affecter une autre couche via `uv_map` si nécessaire. Déclarer les images de données en `Non-Color` avant la construction. Le shader et ses cartes ne déplacent pas la peau de contact.

## Outils à ouvrir selon le besoin

- [Geometry Nodes installé](../../public/blender-geometry-nodes/SKILL.md) et [NodeCue](../../public/geometry-nodes/SKILL.md#where-to-look) pour diagnostiquer sockets et évaluation. L’utilitaire cible Blender 5.2 avec `modifier.properties.inputs`.
- [Sculpture](../../public/scenario-blender-sculpting/SKILL.md#workflow) pour formes et remesh locaux. [Matériaux PBR](../../public/blender-pbr-materials/SKILL.md) pour canaux, normales et cartes.
- [Optimisation](../../public/blender-game-optimization/SKILL.md) pour analyser géométrie évaluée, matériaux, texels et instances. [Repères de coût](quality-and-performance.md#dimensionner-le-niveau-de-détail)
- [Sortie du dépôt](../../../../Tools/Blender/evoria_asset_output.py) et [configurateur EVORIA](../../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) pour la publication future en MODEL_ONLY.
