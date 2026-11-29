# Sonorisation dynamique des fluides

## Choisir les couches et les paramètres

Mappe les signaux de débit, vitesse, agitation, hauteur, matériau et distance à quelques paramètres audio. Les boucles continues représentent une zone et les événements brefs matérialisent les impacts. Lisse les signaux continus à l’échelle perceptuelle et utilise une variation de samples pour éviter les répétitions. Garde des volumes et atténuations en rapport avec le contexte et le matériau. Le bus d’environnement d’Evoria reste propriétaire du mixage et partage les états d’occlusion, de vent et d’immersion. [Audio environnemental Evoria](../../evoria-environmental-audio/SKILL.md)

| Phénomène | Spatialisation et modulation |
|---|---|
| Ruisseau et rivière | Sources localisées aux seuils et galets, fond distribué sur les tronçons. Augmenter le bruit grave et la turbulence au débit élevé. Vérifier l’évolution en traversant la rive. |
| Cascade | Masse sonore au foyer d’impact, lame et écoulement amont plus discrets. Courbes par hauteur, débit, distance et occlusion par la paroi. |
| Océan et vagues | Fond large et sources actives dans la zone de déferlement. Événements espacés selon période et orientation des vagues sur plage ou roche. |
| Pluie | Fond de zone et contacts distincts sur eau, feuillage, sol, toit ou paroi. Adapter spectre et niveau selon l’abri et le vent. |
| Gouttes et bulles | Impacts ponctuels et espacés, groupés par proximité. Gros plan lié à une cause identifiable. |
| Marais, boue et liquide visqueux | Événements discrets, bulles ou adhérence, variations liées à la cadence du mouvement. Ajuster la réverbération au milieu. |

## Implémenter et juger en déplacement

- Associe un groupe de sources 3D à des zones ou à des points d’écoute sur un émetteur long. Sur un ruisseau, raccorde les segments en évitant le doublement de volume à mi-distance. Sur longue cascade, compare un foyer et deux zones supplémentaires, choisis selon la lisibilité de la hauteur et le budget.
- Utilise pool et priorité pour les événements, et agrège les impacts GPU par zone et fenêtre temporelle. Conserve une boucle soutenue qui suit l’intensité même quand les particules sont désactivées localement. Évite de lire des particules sur CPU pour déclencher chaque sample.
- Pour l’immersion, utilise le niveau local et une hystérésis de transition, plus un fondu de bus entre son aérien, réverbération sous-marine et filtre. Vérifie traversée répétée de la ligne d’eau, bord de cascade, obstacle rocheux et retour à une zone abritée.
- Fixe un seuil de déclenchement et un plafond de simultanéité par événement. Mesure écarts de niveau, nombre de voix, mixage, transition d’ambiance sous orage et charge CPU audio. Annote le casque ou les enceintes, les clips et les licences dans les preuves.

Rejoue un même trajet après une pluie faible et au pic de débit. Écoute séparément le fond, les sources proches et les transitoires, puis le mélange. Vérifie que source et position d’impact coïncident depuis la caméra d’exploration. [Audio Source Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/audio/reference/class-audio-source/source-reference) · [Profiler audio Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/audio/profiler) · [Contrats](fluid-interactions.md)
