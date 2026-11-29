# Architecture, interactions et mélanges

## Attribuer l’état à son producteur

Commence par le plus petit contrat utile au paysage. Par exemple, un ruisseau prescrit expose une hauteur et un courant à des consommateurs. Un solveur ne devient utile que si l’état doit réagir à des entrées. Donne à chaque zone un identifiant stable et un propriétaire de ressources. Utilise les noms suivants comme rôles à introduire lorsque leur responsabilité apparaît.

| Rôle | Composants possibles | Responsabilité |
|---|---|---|
| Configuration | `FluidDefinition`, `FluidPhysicalProfile`, `FluidVisualProfile`, `FluidThermalProfile`, `FluidQualitySettings` | Profils éditables, unités, modèle choisi, replis et capacités par qualité |
| Géométrie, sources et état | `FluidEmitter`, `FluidVolume`, `FluidSurface`, `FluidFlowField`, `FluidTemperatureField` | Emplacement, conditions aux limites, champs publiés et échantillonnage |
| Calcul et phénomènes | `FluidSimulationSolver`, `FluidCollisionSystem`, `FluidInteractionSystem`, `FluidWetnessManager` | Tick, flux, contacts, stocks de surface et réponses aux entrées |
| Restitution | `FluidRenderingController`, `FluidParticleSystem`, `FluidAudioController` | Consommateurs visuels ou sonores, budgets, pooling, matériaux et représentation adaptée |
| Coordination et outils | `FluidManager`, `FluidDebugVisualizer` | Registre de zones si plusieurs s’inscrivent, diagnostics et captures. L’assemblage peut commencer par des références de scène. |

Un consommateur reçoit la coordonnée monde en mètres et un instant de simulation. Une requête `TrySample` fournit présence, cote en mètres dans le repère monde, normale unitaire, vitesse en m/s et température en K si disponible. Les services peuvent exposer seulement une partie du contrat, avec indicateurs de disponibilité et repli documenté. Un événement d’impact transporte identifiant de zone, tick, position, normale, vitesse relative et masse ou impulsion si mesurée. Les consommateurs qui se chargent tard reprennent le dernier instantané afin de retrouver les états persistants. Agrège les impacts visuels en rafales bornées pour éviter les files d’événements illimitées. [Profils](fluid-properties.md) · [Audio](fluid-audio.md)

### Exemple de chronologie d’orage

1. La météo publie pluie, vent, humidité et exposition. La végétation fournit sa géométrie simplifiée d’interception et consomme le vent. Le module hydrologique possède les stocks canopée, sol et surface qui influent sur le débit.
2. Le drainage échange volumes et sédiments avec les tronçons à une frontière de tick. Ruisseau et bassin publient niveau, courant et turbidité. La cascade reçoit le débit entrant et publie une intensité d’impact et de dépôt humide.
3. Les matériaux, la brume, le VFX, la végétation proche et l’audio lisent les champs et les événements. Après l’averse, ils lisent des stocks et délais qui ont continué d’évoluer.
4. Pour un retour physique, par exemple un obstacle déplacé par l’eau, le système de corps rigides publie son état au prochain tick convenu. L’estimation du fluide et l’intégration des forces suivent un ordre déterministe dans un tick. Un calcul bidirectionnel résolu de façon monolithique demande des besoins distincts.

La séparation des sorties physiques et du rendu permet de réduire les effets à distance tout en gardant le même niveau d’eau, les mêmes flux et les signaux nécessaires à la faune. [Hydrologie](hydrological-cycle.md) · [Végétation](vegetation-interactions.md)

## Solides, flottabilité et faune

Pour un objet en équilibre dans un liquide uniforme, `V_immergé/V_objet ≈ ρ_objet/ρ_fluide` tant que le solide flotte et qu’il n’y a pas d’autre force verticale significative. Calcule une poussée `-ρ V_immergé g⃗` et applique-la au centre immergé ou à des points de flottabilité pondérés par le volume. Ajoute traînée par la vitesse relative locale `u_fluide - u_objet` et une loi d’amortissement adaptée. Une approximation quadratique a pour norme `ρ C_d A |u_rel|²/2`, et la force suit `u_rel`. En faible Reynolds, une traînée linéaire peut convenir. Vérifie l’oscillation, le couple de rappel et la collision avec les berges. Une feuille à faible masse peut suivre un traceur de surface, y compris sillage et recirculation, avec dérive de vent calibrée.

Pour l’interaction solide, sélectionne primitives, hauteur ou SDF selon la taille et la forme. Déplace une paroi avec sa vitesse relative et traite glissement, frottement et balayage selon la précision requise. Publie des contacts de pieds et points d’entrée pour un animal. Les poissons génèrent des rides ou sillages, les oiseaux une perturbation à l’amerrissage, les animaux terrestres des impacts brefs à la traversée. Calibre sur masse, angle, vitesse et immersion. Le comportement animal reste dans son module. [Éclaboussures](foam-bubbles-spray.md) · [SDF et calcul](gpu-fluid-simulation.md)

## Miscibilité et transfert entre phases

| Cas | État à transporter | Contrôle |
|---|---|---|
| Eau claire et eau chargée | Concentration de sédiments, avec flux et dépôt si nécessaires | Advection–diffusion et évolution d’extinction. Tester deux affluents avant mélange complet. |
| Eau douce et eau salée | Fraction, salinité, température et densité si stratification visible | Conservation en masse du soluté, diffusion distincte du mélange numérique, flottabilité quand utile. |
| Huile sur eau, pluie traversant une nappe | Interface ou fraction de phase et couverture de film, avec tension propre au couple | Flottabilité selon densités, séparation, gouttes dispersées, irisation dépendante de l’épaisseur. |
| Fluide chaud dans fluide froid | Température ou enthalpie et flux aux interfaces | Conservation de l’énergie à l’échelle revendiquée et évolution de la viscosité avec température/composition. |

Pour des phases miscibles, transporte les masses d’espèces ou leurs concentrations avec la convention d’advection appropriée. Choisis diffusion et propriétés dépendantes de composition. Pour des phases qui se séparent, une VOF suit des fractions volumiques de façon conservative si le schéma l’est, un level set suit bien la géométrie mais demande une attention au volume, et des particules de phase portent leur masse localement. Une simple carte de nappe peut suffire à une vue de surface. Tests minimaux à deux phases ou concentrations uniformes dans une boîte et franchissement d’une frontière de zone. Évite la moyenne systématique de la viscosité, de l’IOR ou de la température. Selon le mélange, estime masse volumique à partir des fractions, énergie avec les capacités thermiques et paramètres optiques avec mesures ou modèle explicite. [Films](fluid-optics.md) · [Transferts thermiques](thermal-fluid-dynamics.md)
