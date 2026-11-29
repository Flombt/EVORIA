# Stocks de neige et de glace

Conserve au moins neige en mm d’équivalent-eau, eau liquide et glace. Calcule l’épaisseur visible en fonction de la densité. Par exemple `profondeur_m = SWE_mm * 10⁻³ * ρ_eau/ρ_neige`. La densité varie avec l’humidité, le tassement et l’âge. À taux égaux, deux neiges peuvent donner des hauteurs différentes. Matérialise les premiers dépôts avec un masque de pente, température, exposition et abri. Réserve déformation géométrique et profondeur aux accumulations justifiées.

Un terme de dépôt dépend des précipitations solides, de la face et de l’interception. Recalcule glissement, retombée du feuillage et redistribution sous vent comme transferts. Pour une fonte réduite, exprime un taux documenté à partir de température positive, soleil et comportement du support. Borne la masse retirée au stock disponible et donne l’eau de fonte au film, à l’infiltration ou au ruissellement. Le verglas utilise une couche mince sur supports froids et préserve leur microrelief. [Cycle de l’eau USGS](https://www.usgs.gov/water-science-school/water-cycle)

Contrôle une face vers le haut, une pente forte, le dessus et le dessous d’une branche, une surface chaude et une poche abritée. Rejoue le changement de phase, le passage d’une rafale et la fonte. Vérifie l’absence d’eau créée lors des transferts, la conservation après rechargement et la cohérence inter-LOD.
