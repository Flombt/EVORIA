# Coordonnées astronomiques et conventions

Fixe latitude géodésique nord positive, longitude est positive, altitude en mètres et nord de scène explicite. Le repère de référence est Unity `+X` est, `+Y` zénith, `+Z` nord. Pour une source de déclinaison `δ` calculée dans le repère de la date, forme `H = θ_local − α`, positif vers l’ouest, avec le temps sidéral local `θ_local` et l’ascension droite `α` compatibles. En radians et pour une latitude `φ`, la direction vers l’astre vaut

```text
E = -cos(δ) * sin(H)
U =  sin(φ) * sin(δ) + cos(φ) * cos(δ) * cos(H)
N =  cos(φ) * sin(δ) - sin(φ) * cos(δ) * cos(H)
altitude = atan2(U, hypot(E, N))
azimut   = atan2(E, N) modulo 360°
```

Le [calcul C#](../assets/examples/SolarHorizontalMath.cs) reçoit les angles déjà compatibles. Au zénith ou au nadir, l’azimut est indéterminé et la direction reste exploitable. Fais les conversions de catalogue, précession, nutation et parallaxe au niveau de l’éphéméride selon la précision promise. Applique la réfraction une seule fois et conserve la convention de chaque valeur. La direction du rayon incident est l’opposé du vecteur vers l’astre. Pour un nord de scène différent, applique la même rotation à l’ensemble du résultat. [USNO, temps sidéral](https://aa.usno.navy.mil/faq/GAST), [JPL Horizons, conventions et repères](https://ssd.jpl.nasa.gov/horizons/manual.html)

Pour un site terrestre, demande à Horizons une table d’observateur topocentrique avec coordonnées géodésiques, époque, corps cible, unités explicites et option d’angles choisie avec ou sans réfraction. Dans l’API, utilise `EPHEM_TYPE=OBSERVER`, `CENTER=coord@399`, `COORD_TYPE=GEODETIC` et `SITE_COORD` en longitude, latitude, altitude **en kilomètres** pour cette interface. Exporte la quantité `4` (azimut et élévation) en désactivant si nécessaire les filtres jour/nuit et horizon. Interpole des vecteurs unitaires et vérifie l’erreur angulaire par `atan2(||a × b||, a · b)`. Archive requête et table de contrôle. [API Horizons](https://ssd-api.jpl.nasa.gov/doc/horizons.html)
