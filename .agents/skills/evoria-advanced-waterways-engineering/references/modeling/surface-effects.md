# Effets aquatiques locaux et états de surface

Pour un effet, donner l’hôte, les entrées, l’ancrage, la taille typique, la réponse temporelle, les sorties et la représentation runtime. Fournir un `.blend` qui montre le phénomène sur un support simple. Mesurer l’effet en isolation puis au contact de l’eau depuis la vue 3D. Préparer les paramètres pour une éventuelle intégration. Groupes de données distincts pour l’émission, le transport et la dissipation.

| Famille | Méthode de contrôle |
| --- | --- |
| Rides capillaires, vent, pluie | Caler fréquence et vitesse de phase, densité d’impact ou fetch. Observer depuis le reflet et en macro. Séparer impacts immédiats et débit différé. |
| Remous et ondes stationnaires | Utiliser champ local et crête d’onde ancrée par le relief, vérifier traceurs traversants et occupation spatiale de la zone. |
| Mousse advectée | Introduire un terme de source à l’agitation, transporter selon le courant, plafonner la densité et intégrer un terme d’extinction. Contrôler le cas sans émission. |
| Écume d’impact, bulles, embruns, brume | Écume à la surface, bulles sous le point de chute et montant, gouttes dans l’air et brume de gouttelettes fines. Caler durée et position par observables distincts. |
| Caustiques | Coupler normale, observation, source, profondeur et ombres avec atténuation selon milieu. |
| Mélange et turbidité | En régime stationnaire et complètement mélangé, `C_out=ΣQ_i C_i/ΣQ_i` hors apport ou perte. Une interaction locale peut nécessiter un champ de concentration. |

Pour produire un état de niveau ou de débit, travailler avec un hôte stable et des données datées. Comparer au moins les bornes de l’état, l’approche et le retour, ainsi que l’impact sur les dépendances. Pour une transition longue, observer la dynamique locale à vitesse réelle dans la timeline. [Hydrologie](../hydrology/network-and-states.md) · [Optique](../optics/water-optics.md) · [Animation](../animation/blender-and-runtime.md)
