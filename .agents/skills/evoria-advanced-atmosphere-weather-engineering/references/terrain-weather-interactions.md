# Relief, drainage et surfaces du terrain

Le terrain fournit altitude, normale, pente, aspect, masque bassin, abri et type de matériau. Ces champs peuvent être précalculés, puis échantillonnés dans des coordonnées monde stables. Réserve les tests de visibilité fins aux zones utiles près de la caméra ou pour une preuve de pose. Une couche horaire modifie insolation, température et évaporation. Le vent peut accélérer sur les cols et se dévier autour des crêtes. La neige se dépose ou glisse selon l’orientation, le froid et le transport.

Sépare les textures de support et les états temporaires. Répartis mouillage, poussière, givre et neige selon matériaux, stocks et masques. Les rochers lisses et les sols poreux réagissent différemment à la pluie, même dans une même cellule. Dérive les lits et écoulements de la topographie et alimente [l’hydrologie](hydrological-cycle.md) avec leurs dimensions. Les mutations persistantes de terrain suivent [les événements physiques](environmental-damage.md).

Teste un versant à l’ombre, un versant ensoleillé, un creux, une rive inondable et un sommet. Inspecte les limites de tuiles et d’origine monde. Compare deux positions séparées dans une même cellule à la frontière de canopée et de sol nu. Voir [relief d’Evoria](../../evoria-terrain-worldbuilding/SKILL.md).
