# Fluides et végétation

## Intercepter, stocker et restituer

Associe aux surfaces une capacité de capture, une inclinaison, une zone de bord et un comportement de mouillabilité. De la pluie interceptée peut rester en film, s’évaporer, s’écouler le long des branches et du tronc ou tomber en gouttes retardées. Une pluie oblique et une canopée lacunaire distribuent différemment les apports. Utilise des surfaces simplifiées ou une carte d’exposition pour les volumes quantitatifs. Les éléments décoratifs qui apparaissent et disparaissent au LOD réutilisent le même flux agrégé. [Pluie](rain-precipitation.md) · [Cycle local de l’eau](hydrological-cycle.md)

| Interaction | État partagé | Rendu proche et repli |
|---|---|---|
| Goutte interceptée | Impact horodaté et stock de surface | Petit rebond ou accroche, puis film ou goutte. Au loin, modulation d’humidité par instance ou par zone. |
| Égouttage de feuille | Seuil de rétention, site en bord et débit moyen | Quelques calottes ancrées en espace local, transformées par la même déformation et détachées en monde. |
| Tronc et racines | Carte de secteurs mouillés, géométrie de sillon et courant de sol | Filets orientés vers l’aval et humidité aux contacts. Une racine peut scinder le courant et piéger des débris. |
| Plante aquatique | Cote et vitesse de fluide avec position en monde | Déformation souple sous le courant pour la partie immergée, vent au-dessus, transition de mouillage et caustiques si lisibles. |
| Feuille ou débris flottant | Champ de surface, vent local, couverture d’écume si pertinente | Advection et rotation dans les remous, collision simplifiée et repli de traceurs distants. |

Une goutte attachée peut être échantillonnée par ancre UV ou identifiant d’instance et position locale. Synchronise vent et courant avec les champs partagés. Si une déformation existe seulement en vertex, choisis une pose ou approximation connue au site d’attache pour empêcher un décollement visible en rafale. Une fois détachée, garde position et vitesse dans le monde. Les effets groupés GPU suffisent sur la majeure partie de la canopée. Pour la rive, compare le traitement du matériau quand une lame d’eau dépasse la hauteur d’une feuille et après son retrait. [Végétation Evoria](../../evoria-vegetation-engineering/SKILL.md) · [Mouillabilité](capillary-effects.md)

## Vérification

Prends une feuille proche, un découvert et une zone sous couvert. Applique la même pluie avec deux directions de vent, puis arrête-la. Filme le dépôt, une coalescence et un écoulement retardé jusqu’au sol. Vérifie l’abri derrière des volumes larges, l’ancrage en phase avec le feuillage et la continuité sec–humide. Sur une plante immergée, change le courant à débit et niveau définis. Observe réactions, mouvement de la feuille et stabilité des silhouettes à deux LOD. [Matériaux humides](puddles-wetness.md) · [Validation](validation-benchmarks.md)
