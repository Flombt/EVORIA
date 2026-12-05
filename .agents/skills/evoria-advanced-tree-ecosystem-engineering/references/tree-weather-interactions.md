# Pluie, humidité, ruissellement et sécheresse

## Partager les états

La météo publie pluie, vent et température. Les fluides calculent stocks d’interception, ruissellement, apport au sol ou humidité en fonction de ce que la scène exige. L’arbre fournit surface exposée, points bas de feuilles, sillons, cavités et sites d’égouttage. Le matériau lit un état local plutôt que de générer son propre orage. [Interception de la végétation](../../evoria-advanced-fluid-engineering/references/vegetation-interactions.md) · [Météo Evoria](../../evoria-weather-environment/SKILL.md)

Pour le bois et l’écorce, identifier exposition, abri et rétention indépendamment des pigments. Le récepteur lit les états et unités des fournisseurs de scène. Documenter jeu de données, cadence et repli sec. En labo, associer la valeur de mouillage injectée au profil lumière et vérifier son retrait sans perdre saison, altération ou autres masques. [Contrats et états partagés](workflows/data-contracts.md) · [Standard ligneux](workflows/trunk-bark-standard.md#calibrer-lumière-et-états-locaux)

1. Calibre deux réponses d’écorce à l’humidité, avec valeur, smoothness et micro-normales. Les fissures et poches ombragées peuvent retenir longtemps un signal. Ajuste les temps de montée et de décroissance à partir du milieu, du soleil, du vent et du substrat.
2. Lie impacts de pluie aux feuilles et à leur pose. Quelques gouttes près du regard fusionnent ou décrochent au bord, et une carte ou un effet groupé porte le reste. Les gouttes détachées vivent en monde et tombent aux points en aval.
3. Sur les branches et le tronc, guide les filets par pente et sillons. Un rayon de mouillage peut dépendre de l’apport, de la rugosité et du support. Sur la rive, la hauteur du fluide, le courant et les contacts déterminent la bande humide.
4. Modélise un microstock si l’égouttage d’une rétention change le plan. L’interception réduit la pluie directe au sol, l’égouttage et les filets réinjectent une part plus tard. Les rétentions de cavité suivent le même bilan au besoin. [Cycle de l’eau](../../evoria-advanced-fluid-engineering/references/hydrological-cycle.md)

## Rejouer fin d’averse et chaleur sèche

Observe la séquence sec–pluie–égouttage–séchage sous la même lumière, puis avec une évolution de météo contrôlée. Vérifie la propagation de lumière, l’humidité persistante, la densité de gouttes proche et le passage de la caméra sous couronne. En sécheresse, sélectionne des réponses par espèce et état. Enroulement ou chute précoce de feuilles, changement de couleur, dessèchement de sol et aspect de la mousse varient avec station, saison et durée. Traite chaque variante comme un état documenté. [Saisons](tree-seasonal-transitions.md) · [Mousses](moss-bryophytes.md) · [Perception de pluie](../../evoria-advanced-first-person-immersion/references/rain-immersion.md)
