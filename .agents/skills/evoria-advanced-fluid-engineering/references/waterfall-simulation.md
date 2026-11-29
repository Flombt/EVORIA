# Cascades, lame, fragmentation et bassin

## Décomposer selon le trajet de l’eau

| Région | Construction | Contrôle |
|---|---|---|
| Approche et rebord | Relever la cote, la section et la vitesse tangente. Maintenir le sens de courant entre ruisseau et lèvre. Donner une épaisseur et un profil transverse à la lame qui se sépare. | La nappe se recourbe depuis une section identifiable. Les bandes de variation continuent dans la chute. |
| Chute | Maillage courbe pour la lame principale avec épaisseur et variations de flux. Filaments ou nappes étroites là où elle se fragmente. Les normales s’animent dans le sens de la trajectoire. | Vue latérale et contre-jour. La silhouette apparaît irrégulière et l’intérieur garde des zones translucides. |
| Fragmentation | Émetteurs parcourant les bords et zones de rupture, gouttes et paquets advectés. Élargissement et dissipation selon hauteur, vent et intensité. | Transition continue entre nappe, filaments et gouttes. Le nombre de particules visibles dépend de la vue. |
| Impact | Nappes de surface, jets et gouttes secondaires au foyer où arrive la chute. Déformation locale du bassin et zone turbulente. | Déclenchement au point et au temps d’impact. La poussée de surface reste lisible avec le vent. |
| Retour à l’équilibre | Écume advectée par le courant du bassin, rides amorties, brume lente en volume, berges humidifiées. | Suivre une zone d’écume jusqu’à sa dissipation. Vérifier la portée des gouttes sur roches et végétation. |

Une coupe balistique donne une première trajectoire entre rebord et bassin si la résistance de l’air est secondaire. En espace monde avec Y vers le haut, `y(t) = y0 + v_y0 t - g t²/2` et `x_z(t) = x_z0 + v_xz0 t`. Pour une chute de 4 m lancée horizontalement à 1,5 m/s, l’impact idéal arrive vers 0,90 s, à 1,35 m du bord et avec environ 8,9 m/s de vitesse verticale. La lame réelle se fragmente et interagit avec l’air. Utilise cette estimation pour placer les émetteurs et ordonner les vitesses. Pour un débit de référence `Q`, une lame intacte de largeur `b` et de vitesse `U` a une épaisseur moyenne approximative `Q/(b U)`. Étiquette les épaisseurs amplifiées pour la lisibilité.

## Rendu et choix de simulation

Commence avec une lame maillée, un effet GPU balistique, une texture flottante d’écume sur le bassin et un brouillard local. Réserve PBF ou FLIP à un foyer proche où les obstacles ou impacts modifient visiblement la géométrie du liquide. L’optique de la lame combine l’interface eau–air et la diffusion des bulles. Utilise une épaisseur locale pour l’absorption et un masque de fragmentation pour l’opacité apparente. Compare une vue rétroéclairée à une vue de rive. Sur la partie verticale, utilise une surface adaptée aux transparences HDRP. Les surfaces d’eau verticales dépassent le domaine natif Water. [Optique](fluid-optics.md) · [Intégration HDRP](hdrp-integration.md)

Partage position et intensité d’impact avec le bassin, les matériaux et l’audio. Publie un événement borné pour les impacts rapprochés et un débit agrégé pour la brume et le mixage. La hauteur commande la vitesse de chute, le débit la diversité et la densité du jet, la distance et l’orientation le mixage perçu. Une humidité persistante peut être dérivée d’une carte de dépôt plus lente que les projections. [Audio](fluid-audio.md) · [Humidité](puddles-wetness.md)

Rejoue les vues de dessus, de rive et de profil au pied, à débit faible et élevé. Coupe chaque couche pour diagnostiquer joint, rectangle de transparence, voile excessif, répétition ou surcoût. Teste en mouvement et en contre-jour. Note temps par surface, particules et brume, surtout avec un volume de brume proche qui remplit l’image. [Écume, bulles et embruns](foam-bubbles-spray.md)
