---
id: WAT-087
category: 06-wetlands
source_title: "Nappe d'eau sur dalle rocheuse"
english_alias: "Rock sheet runoff"
source_type: "zone"
kind: WetlandZone
priority: V1
status: Planned
---

# WAT-087 — Nappe d'eau sur dalle rocheuse

**Alias anglais** Rock sheet runoff · **Type** WetlandZone · **Priorité** V1 · [Index](../../../index.md#wat-087)

Film mince suivant pente et microrelief; shader local plutôt que grande surface de lac.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Film témoin millimétrique à centimétrique sur dalle de 0,5–2 m. Mesurer pente du support et largeur active du ruissellement. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrages à l’apport et au bord de dalle, zones d’adhérence et de séparation. Ne pas produire de volume d’immersion générique pour le film. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-009 Suintement de paroi](../../01-sources/WAT-009-rock-face-seepage/README.md) · [WAT-030 Rigole de ruissellement](../../02-streams/WAT-030-runoff-rill/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer normal et petite variation d’épaisseur épousant microrelief, film latéral et filet qui tombe au bord. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Shader local de film, masques et réflectance dynamiques, substrat GEO distinct. Épaisseur et advection exposées dans le profil. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Passer à un masque mouillé dynamique quand le mouvement du film n’est plus résolu à l’écran.

## Contrôles et livrables

Vérifier contour sec, contact d’écoulement et orientation de déplacement sur deux pentes; la requête documente le film.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T26](../../../validation/scenarios.md#t26) · [T34](../../../validation/scenarios.md#t34) · [T40](../../../validation/scenarios.md#t40) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
