# Vent, rafales, tempêtes et orages

## Échantillonner une seule météo

Le producteur publie une vitesse de vent en m/s et une direction dans le monde, avec rafales et facteurs d’abri. Le feuillage, les particules, les vagues et le son y répondent à des cadences compatibles avec leurs temps de réponse. Utilise par exemple une tendance lente pour l’animation des troncs, une réponse rapide pour les petits débris et une atténuation sous le vent derrière un rocher. La caméra utilise l’état local au lieu de définir un vent distinct.

Pour une forte rafale, une réaction optionnelle de posture peut suivre l’augmentation de vitesse ou un événement de rafale. Projette l’impulsion selon la direction réellement rencontrée, borne translation et rotation, conserve un temps de récupération et une plage inactive. Une vitesse élevée stationnaire se lit surtout dans les herbes, les arbres, le son et les particules. Garde la commande de regard indépendante. [Sway](camera-sway.md) · [Végétation Evoria](../../evoria-vegetation-engineering/SKILL.md)

## Synchroniser un orage

1. Décris une timeline météo avec début, montée d’averse, pic et décroissance. Passe les paramètres de pluie, de rafale, de brume et d’éclairage aux producteurs qui en répondent. Vérifie que l’abri interrompt localement les apports du premier plan pendant que la lumière du paysage reste cohérente.
2. Pour un éclair, une position et un instant servent à l’illumination du décor et au déclenchement audio. Une source lointaine peut affecter ciel et lumière sans envoyer de secousse. Le retard de tonnerre utilise la distance et une vitesse du son de référence, environ 343 m/s dans de l’air tempéré si cette approximation est utile. Plusieurs trajets sonores et l’étendue d’un éclair peuvent changer le résultat réel. Choisis un retard cohérent pour l’échelle du biome. [Tonnerre, National Weather Service](https://www.weather.gov/safety/lightning-science-thunder)
3. Calibre rendu de flash et adaptation EV dans la vue Game. Prévois une réduction d’intensité ou une variante lumineuse lente et permets la réduction des réactions de pose indépendamment. Vérifie le contenu et ses enregistrements selon les critères de photosensibilité de l’équipe. [Exposition](human-vision.md) · [Photosensibilité XAG 118](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118)
4. Relie le brouillard, les sons du vent et les projections aux états plutôt qu’à une superposition fixe. Garde des modes neige violente, forte pluie et brume locale discernables dans leur contenu visuel et acoustique.

Rejoue le même passage de crête à grotte ou sous-bois avec deux directions de rafale. Note horodatages de la lumière, de la réponse physique éventuelle, du son et de l’exposition. Compare avec les impulsions coupées et les flashs réduits. [Événements](environmental-camera-events.md) · [Météo Evoria](../../evoria-weather-environment/SKILL.md)
