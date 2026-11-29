# Photométéores, mirages et effets de seuil

| Phénomène | Condition et géométrie de rendu |
|---|---|
| Arc principal et secondaire | Gouttes éclairées et Soleil derrière l’observateur. Mesure l’angle entre le rayon de vue et l’axe antisolaire. Bande principale autour de 42° avec rouge extérieur, secondaire autour de 51° et couleurs inversées, contraste plus faible. Accumule seulement dans les portions de trajet avec pluie éclairée. |
| Arcs surnuméraires, arc blanc, arc lunaire | Surnuméraires près du bord intérieur du principal en distribution de gouttes favorable à l’interférence. L’arc de brouillard est large et peu coloré avec petites gouttes. Pour l’arc lunaire, remplace la source par la Lune et mesure la visibilité en éclairage nocturne. |
| Halo de 22°, parhélies et parasélènes | Cristaux de glace. Halo autour de la source. Les parhélies occupent des positions latérales qui dépendent de l’élévation et des cristaux orientés, à proximité de 22° pour un Soleil bas. Évalue la présence des couches de glace. |
| Colonnes lumineuses | Réflexion dans des cristaux plats orientés. Coordonne la source, sa hauteur et la population de cristaux. |
| Couronne et irisation | Diffraction par de fines gouttelettes ou particules. Pour la couronne, bandes serrées autour de la source. Pour l’irisation, motifs liés à la taille locale des particules. |
| Gloire et spectre de Brocken | À proximité du point antisolaire, les gouttes donnent une gloire et un observateur élevé peut projeter son ombre sur un nuage bas. |
| Rayons crépusculaires | Diffusion dans une couche avec ouvertures réelles des nuages ou de la canopée. Le point apparent de convergence dépend de la vue. |
| Mirage et Fata Morgana | Gradient d’indice près du sol chaud (inférieur) ou inversion (supérieur). Une passe de distorsion bornée en profondeur et à faible élévation reproduit l’effet local ou un empilement de bandes si le gradient le permet. |
| Rayon vert | Profil rare de dispersion et réfraction près d’un limbe solaire à horizon favorable. Contrôle la durée et la géométrie avec une capture ciblée. |

Implémente d’abord des masques angulaires et la présence du milieu, puis teste les occultations et leur intégration HDRP. Dans les arcs, un masque construit par angle de vue conserve sa géométrie quand la caméra se déplace. Pour un mirage, l’échantillonnage hors écran, la profondeur, le passage à travers la végétation et la TAA bornent la solution. Compare un cas favorable et un témoin où la source, la couche ou l’angle manque. [OMM, photométéores](https://cloudatlas.wmo.int/en/photometeors.html), [phénomènes rares](rare-weather-phenomena.md)
