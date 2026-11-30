# Contrôle qualité et critères d’admission

## Préparer une preuve comparable

Distinguer la validation documentaire, technique, visuelle et écologique. Une page sourcée peut être prête pour la production pendant que la détermination locale ou le réglage hydrique restent ouverts. Pour chaque asset, enregistrer taxon, variante, seed, provenance, état, build ou éditeur, version de source, preset et coordonnées de caméra. [Modèle de rapport](../assets/validation-report.template.md)

1. **Revue botanique.** Comparer silhouette métrique, topologie de l’axe, base et structures diagnostiques au témoin identifié. Sur fronde fertile inspecter le verso, sur herbe la gaine et l’épillet. Comparer phyllotaxie, épaisseur, nervation, pétales, réceptacle et point d’attache selon le taxon. Les organismes complémentaires se contrôlent avec leurs attaches, thalles, sporophytes ou hyménophores. Marquer les traits inconnus et interrompre une admission qui dépend d’un taxon indéterminé.
2. **Revue source et export.** Vérifier source éditable, unités, bornes, objets inclus dans l’export, coordonnées et scale, triangles dégénérés, UV, bakes, slots, normals et attributs. Contrôler les textures au mip utile, bake recto/verso, transmission et pivot vu du dessus. Refaire à l’import pour vérifier FBX, noms, hiérarchie, matériel, GUID et mouvement même sans la scène de laboratoire.
3. **Revue visuelle.** Utiliser repère, échelle et pose identiques. Faire une vue neutre du dessus, profil, face inférieure et 3/4, puis varier éclairage (diffus, rasant, contre-jour), humidité et environnement. Observer à 0,20 m, 1 m, 5 m et au dernier LOD utile. Comparer projections à dimensions compatibles, contrôler couleurs sur scène exposée et défauts de temporisation sur une séquence. Une texture ne compense pas une silhouette fausse.
4. **Revue écologique.** Capturer contact et ancrage de près puis lire la communauté depuis l’itinéraire. Contrôler support, hôte, sol, régime d’eau et saison avec les profils, et mesurer diversité, couverture, clairance et vides. Vérifier transitions et absence de débordement des chemins. Valider les placements depuis plusieurs cellules et après un changement de niveau ou de stade.
5. **Revue de performance.** Préparer mesure isolée, parcelle mixte et densité représentative à mêmes presets. Reporter coûts CPU/GPU, VRAM et stabilité temporelle. Passer les seuils selon budget du projet et profils mesurés, avec avertissement de passage partiel si des plateformes ou mesures attendent. [Budgets](performance.md)

## Conditions de passage

- Le taxon et le stade sont reconnaissables sur les images visibles. La structure conserve les traits déterminants lors des transitions. Les plages botaniques et les choix d’art sont justifiés à leur niveau de preuve.
- Le modèle a une taille, un ancrage et des matériaux cohérents. Les LOD préservent silhouette et densité sans sursauts gênants sur le trajet de test, et les joints organiques tiennent sous flexion. Les attaches suivent la surface ou l’hôte. En eau, les zones immergées et émergées restent lisibles à hauteur de surface.
- Le prefab fonctionne hors scène laboratoire. Les données d’état, la source, les exports, les textures et les matériaux se résolvent avec provenance et GUID après relance. Effets et champs proviennent du système propriétaire ou de réglages de test identifiés.
- L’admission jouable s’appuie sur un build mesuré. La planche a les droits nécessaires pour chaque ressource conservée, les captures viennent de la version testée et les lacunes sont nommées.
- Une fiche Markdown et un contrôle de métadonnées qualifient le dossier documentaire. Les scénarios graphiques demandent leur scène, leurs assets et des preuves produites pendant l’essai.

Exécuter seulement les scénarios pertinents de la [matrice de laboratoire](laboratory-scenarios.md). Si l’écart est observé dans une cellule ou un stade précis, donner caméra, seed, champ d’environnement et numéro de cliché pour que l’essai soit rejouable.
