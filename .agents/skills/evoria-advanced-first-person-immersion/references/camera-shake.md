# Secousses et impulsions environnementales

## Décrire une impulsion échantillonnable

Un producteur publie une source, une position en mètres, un instant, une durée, un rayon ou une zone et une intensité avec son unité ou protocole. Le récepteur choisit une courbe d’enveloppe, des fréquences en hertz, une direction, des amplitudes de translation en m et de rotation en degrés, plus graine et phase si nécessaire. Pour une source locale, calcule une atténuation continue de 1 à 0 entre les distances indiquées. Prends le support réellement affecté, par exemple un relais pour une vibration du sol ou un abri pour une rafale.

| Situation | Signal | Réponse |
|---|---|---|
| Atterrissage, impact ou collision | Vitesse normale avant contact, amplitude et normale agrégées | Compression brève et retour amorti, latence maîtrisée entre pose et son |
| Rafale | Pic ou hausse du champ local et exposition | Petite réaction latérale et brève, avec hystérésis et intervalle entre pics |
| Tonnerre proche, chute de pierres ou éboulement | Source positionnée, intensité localisée, arrivée horodatée | Enveloppe courte et directions justifiées. Les événements visuels éloignés gardent une réponse essentiellement lumineuse ou sonore. |
| Glissement, vibration du sol ou séisme fictif | Zone et enveloppe lentes avec points de contrôle | Signal filtré borné et réglable, horizon de référence préservé |
| Grande vague ou chute d’eau puissante | Zone d’impact et modulation par cycles ou événements | Impulsions discrètes liées à des crêtes ou à un choc, complétées par eau, particules et son |

Une réponse par couche peut prendre `w_distance × enveloppe(t) × amplitude × signal(f t + phase)`. Pour un départ sans saut, l’enveloppe démarre près de zéro ou utilise une réponse analytique à impulsion. Choisis Perlin, un autre bruit cohérent centré, ou une somme de sinusoïdes à phases déterministes. Échantillonne le signal au temps de l’événement. À fréquence d’affichage basse, des fréquences hautes deviennent irrégulières par aliasing. Filtre ou réduis la bande utile et évite un nouveau tirage aléatoire par image.

## Composer et plafonner

Mets les directions dans le même repère. Somme les translations et compose les rotations dans l’ordre du rig. Pour de petits angles uniquement, accumule un vecteur angulaire, plafonne sa norme ou ses groupes d’axes, puis forme la rotation secondaire. Calibre aussi la limite globale après sway et bob. Un plafond dur peut aplatir une grande crête, une compression douce ou une priorité par type évite la saturation constante. Préserve le réglage zéro et la commande de regard. Les événements continus ont une enveloppe de sortie, les événements déclenchés expirent même après le changement de profil. [Événements](environmental-camera-events.md) · [Composition](camera-architecture.md)

Cinemachine Impulse est une option si Cinemachine est résolu dans la version adaptée. Compare propagation, filtre par canal, atténuation et réutilisation. Quand le rig maison reste propriétaire de la vue, transforme la réponse en contribution à son compositeur ou choisis un chemin exclusif. La Fondation fonctionne avec son propre contrôleur. [Dépendances optionnelles](cinematic-camera.md)

Teste une source proche, une à la frontière, une hors rayon, puis trois événements simultanés et une désactivation après activation. Compare temps d’attaque, pic en m et degrés, délai de retour et écart de regard à 30, 60 et 120 Hz. Écoute et observe les causes dans le Player. [Protocole](validation-benchmarks.md)
