# Pluie visible et précipitation au sol

Exprime le taux en mm/h d’équivalent-eau. Sépare le champ en altitude, le flux atteignant le sol, puis ce que reçoivent les surfaces selon exposition et canopée. Intègre le flux en mm à chaque pas avec `P_mm_h × dt_s / 3600`. Le taux d’apparition visuelle des particules dépend aussi de taille, contraste, volume de spawn et distance. Calibre-le contre le flux sans demander une particule par goutte réelle. [Météo-France, précipitations](https://meteofrance.com/meteo-a-z/precipitations)

| Régime | Différences à représenter |
|---|---|
| Bruine | Gouttes fines, trajectoire et visibilité douce, impacts petits et peu sonores |
| Pluie régulière | Stratification de distance, vitesse terminale et dérive par le vent, réponses progressives des matériaux |
| Averse | Enveloppe advectée avec montée et décroissance, rideau profond et arrivée locale |
| Pluie torrentielle | Forte atténuation, éclaboussures plus visibles, saturation et ruissellement différés |
| Pluie au soleil | Soleil visible sur le point d’observation et portion d’averse éclairée, arc seulement si la géométrie le permet |
| Virga | Perte par évaporation ou sublimation avant le sol. Tronque la distribution en altitude et donne un apport nul à la surface si le flux s’annule. |

Teste sous abri, en sortie de forêt, depuis une rive et derrière le rideau. La pluie au loin reste visible quand la caméra est abritée. Si une averse est scriptée, rejoue avec la même zone et vérifie le temps de première goutte au sol, la persistance du stock et la réponse du [fluide](hydrological-cycle.md). [OMM, identification des traînées de précipitation](https://cloudatlas.wmo.int/en/tabular-guide-genus.html)
