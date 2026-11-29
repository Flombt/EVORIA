# Bilan eau–air–sol

Le signal météo livre au terrain et aux fluides des taux en mm/h, une fraction par phase, une surface de zone et des valeurs d’exposition. Vent, rayonnement, humidité et températures influencent évaporation, température de surface et état des vagues. L’hydrologie possède ses stocks et niveaux. La vapeur ou chaleur qui retourne vers l’air peut être émise comme source au pas suivant. [USGS, cycle de l’eau](https://www.usgs.gov/water-science-school/water-cycle), [fluides avancés d’Evoria](../../evoria-advanced-fluid-engineering/SKILL.md)

Pour un bassin à débits réduits, convertis `P_mm_h × aire_m² / 3 600 000` en m³/s. Écris clairement le volume `ΔV = (Q_pluie + Q_amont + Q_fonte − Q_infiltration − Q_évaporation − Q_aval) × Δt`. Pour chaque pas, borne les retraits, gère les débordements et attribue une destination à chaque échange. La fonte et la précipitation ne comptent qu’une fois dans le réservoir receveur. Une mise en scène avec des débits prescrits peut utiliser le même contrat.

Valide un épisode sec, un apport constant sur une aire connue, une impulsion avec du retard entre l’amont et l’exutoire, puis une averse combinée à la neige. Archive les stocks et sorties, puis calcule le résidu de bilan à chaque pas. Vérifie visuellement les surfaces dans le [laboratoire](weather-laboratory.md) et les niveaux d’eau dans le système qui en est propriétaire.
