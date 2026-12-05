# Repères, cartes et ports de terrain

| Donnée | Contrat pratique |
|---|---|
| Grille terrain | Origine et axes, unité mètre, datum vertical, étendue et pas séparés par axe, ancrage centre ou coin des cellules, ordre des lignes, profondeur et encodage, valeur manquante. Pente, aspect, courbure et drainage partagent ce repère et version. Tout rééchantillonnage garde la convention et la résolution de départ. |
| Drainage | Mode et convention de direction, ID de bassin, surface d’accumulation, type de dépression, point et cote de surverse ou sortie de bord, connexion WAT éventuelle. Distinguer pente du terrain et du lit. |
| Substrat | ID GEO, roche mère, dépôt, sol et profondeur en mètres lorsqu’elle est renseignée. Les transitions proviennent du profil géologique et des unités de dépôt. |
| Port terrain | Position et hauteur absolue en mètres, normale de surface, tangente de raccord, largeur, série de cotes en travers, marges de déformation admissible. Les tolérances proviennent de l’erreur acceptable à l’échelle et à la résolution de pose. |
| Passage | Gabarit de marche, largeur utile, pente longitudinale et transversale, ressauts, exclusions et profil d’appuis. Utiliser les paramètres réellement concernés de la locomotion EVORIA. |

Pour joindre deux terrains, transformer les ports au même repère et comparer position, hauteur échantillonnée tout le long de la largeur, tangente et normale. Vérifier orientation des coupes à partir de la direction d’aval. Utiliser la continuité d’élévation et un écart de normale calibré sur le profil artistique. Choisir un raccord GEO existant quand les conditions correspondent. Exposer incompatibilité, dépassement de tolérance ou lacune de catalogue au placement.

Pour le raccord hydraulique, garder le [contrat des ports WAT](../../evoria-advanced-waterways-engineering/references/modular/ports-and-profiles.md) et ses conventions de cote, rive, signe et flux. Le terrain fournit le gabarit du lit et des berges. WAT valide ses ports et ses conditions d’écoulement. Le générateur détient l’ordre d’assemblage et le retour des erreurs.
