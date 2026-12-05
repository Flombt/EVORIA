# Construction Blender et ouverture du modèle

Pour tout travail sur un modèle, confirmer la version locale avec le [coordinateur Blender](../../../evoria-blender-professional-toolkit/SKILL.md) et vérifier les nœuds, domaines d’attributs et API utilisés. Lire le [manuel Blender](https://docs.blender.org/manual/en/latest/) ou l’[API bpy](https://docs.blender.org/api/current/) dans l’édition de la version utilisée au moment d’implémenter. Pour une intégration Unity demandée, relever la version d’éditeur et le package HDRP dans le projet et consulter leur [documentation officielle](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@latest/). Garder les choix de nœuds et de format conditionnels à la version et au périmètre.

## Chaîne éditable

1. Garder une courbe d’entrée et des profils échantillonnables avec largeur, section, usure, substrat et identifiant par tronçon. Lire le terrain dans un repère de zone et borner la modification à son corridor. Stocker paramètres, ports et sources dans des propriétés ou un bloc Texte. [Contrat d’assemblage](../modular/assembly-contract.md)
2. Utiliser un groupe réutilisable adapté à la version pour évaluer la station et la distance latérale, puis les masques de cœur, de bordure et d’influence. Déclarer domaines et sens des attributs. Pour les intersections et les courbes serrées, vérifier les sections et choisir une jonction explicite ou un réglage compatible selon le cas.
3. Modifier la peau existante localement ou insérer une surface là où la peau d’origine est découpée et raccordée. Inspecter le relief évalué, la topologie et l’enveloppe de marche. Garder les appuis et repères nécessaires aux collisions. Capturer ou rééchantillonner les données de pose sur le support résultant.
4. Réutiliser des groupes SOIL V2 et un matériau métrique qui consomme les masques de composition, de tassement, d’humidité et de litière. Lier les prototypes de roches, racines, débris et plantes depuis les sources vérifiées. Séparer logique de pose statique et réponse du vent. Partager collections, meshes, matériaux et calculs invariants. Limiter la réalisation des instances aux opérations où elle est nécessaire, sur une portion sûre. [Qualité et coût](../performance/production-gates.md)
5. Sur le maître, rendre isolables terrain, surface de marche, minéral, ligneux et organique, couvert et lumière. Garder courbes, profils, ports et masques accessibles, sans rendre les assets d’organes dépendants d’un chemin particulier. Distinguer une source éditable et les réponses qui devront être converties au moment d’une intégration HDRP. Conserver échelles, ancrages, textures, encodages, normales et lois d’état séparées.

## Préparer puis vérifier l’aperçu

Appliquer le [configurateur automatique](../../../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) sur la copie de travail avec `PREVIEW_SOIL`. Utiliser les noms de collection inspectés dans le fichier, maintenir la terre, les clastes et les débris utiles isolables, choisir le point d’observation macro et ajouter des vues du couvert et du parcours. Garder le studio `EVORIA_PREVIEW_LIGHTING` dans `EVORIA_PREVIEW`, indépendant du terrain et des objets de jeu. Pour un assemblage de forêt, désactiver les studios individuels et reprendre l’éclairage global.

| Vue | Observation |
|---|---|
| Dessus et coupes | Raison du tracé, obstacle conservé, profils latéraux asymétriques, raccord, chenaux et exutoires. |
| Hauteur humaine | Lecture du passage autour de 1,70 m comme repère artistique configurable. Prendre le gabarit et la hauteur caméra effectifs lorsqu’ils sont disponibles. |
| Genou et environ 0,50 m | Pente, émergence des pierres, débris et contacts des racines et de la végétation. |
| Macro à 5–20 cm | Sol nu en solide puis diffus, latéral et rasant, avec microstructure et appuis lisibles. Vérifier la réaction des fissures, fibres et grains à un déplacement de l’éclairage. |

Enregistrer la livraison en `QUALITY_PREVIEW` avec la géométrie et les matériaux de référence. Le mode technique `WORK_FAST` reste facultatif. Utiliser `HERO_INSPECTION` pour la macro locale. Examiner à la réouverture dans Blender. Corriger les défauts sous exposition stable, avec profondeur de champ et brouillard réduits pendant l’inspection. [Réglages et profils](../../../evoria-advanced-lighting-engineering/references/blender-asset-preview.md#modes-de-performance-du-viewport)
