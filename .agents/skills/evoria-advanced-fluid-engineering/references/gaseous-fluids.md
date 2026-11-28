# Vent, brouillard, brume, vapeur et fumée

## Transporter un état partagé

Publie un champ de vent en m/s avec direction, altitude, rafales temporelles et perturbations locales. Le sol, les falaises et les bosquets peuvent créer abri et turbulence. La météo possède le champ de fond. Les modules d’eau et de végétation, les nuages, la pluie, les particules, la brume et les insectes lisent des versions échantillonnées adaptées à leur temps de réponse. Un bruit curl construit à partir du rotationnel d’un potentiel vectoriel donne un champ perturbateur de divergence théoriquement nulle. Préserve cette cohérence lors du changement d’échelle et vérifie le signal après masquage près des obstacles. Une simulation locale est justifiée lorsque la silhouette du panache ou la circulation derrière un obstacle doit répondre spatialement. [Météo Evoria](../../evoria-weather-environment/SKILL.md)

| Milieu | Processus dominant | Représentation et contrôle |
|---|---|---|
| Brouillard matinal | Saturation locale et faible ventilation, parfois densité au ras du sol | Fog global ou volumes régionaux avec profil vertical et zones de densité. Respecter la topographie et la lumière du matin. |
| Brume de cascade | Gouttelettes injectées par impact, transport par vent et dissipation | Volume local lent et embruns proches. Distinguer les gouttes balistiques du voile diffusant. |
| Panache d’eau chaude | Gaz humide initialement invisible, refroidissement puis condensation possible | Température ou âge, humidité, densité visible et advection. Un panache visible peut se développer à distance de la source. |
| Fumée ou gaz chaud | Flottabilité et dilution, diffusion et potentielle absorption des particules | Grille eulérienne locale ou volume animé guidé par densité, température et vent. Une distorsion d’air chaud peut être visible même si le gaz ne diffuse guère. |
| Nuages ou aérosols | Condensation, poussière ou gouttes transportées, forts écarts d’échelle | Volumes HDRP pertinents ou approximation distante, variation de hauteur et synchronisation avec météo. |

## Régler un volume et son budget

Commence avec le brouillard global et un `Local Volumetric Fog` pour une zone. Évalue densité ou libre parcours moyen, phase de diffusion, couleurs et éclairage. Une simulation peut transporter des champs de température, humidité et concentration par advection et diffusion. Pour un gaz à faible vitesse et de petits écarts de densité, applique Boussinesq à la force de flottabilité et calibre le refroidissement et la dissipation. Pour une fumée graphique, un confinement de vorticité restaure certaines petites structures après diffusion. Le bilan d’énergie et les paramètres artistiques restent explicites. [Fedkiw, Stam et Jensen](https://graphics.stanford.edu/papers/smoke/) · [Volumétrie HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/local-volumetric-fog-volume-reference.html)

Un ray marching local intègre transmission et lumière diffusée le long du rayon dans le support du volume. Limite bornes, distance et pas, adapte résolution au contraste visible et profite d’une terminaison quand la transmittance devient négligeable. Un pas trop grand crée des bandes, une accumulation temporelle peut tracer des fantômes dans un panache mobile. Une résolution volumétrique trop faible produit des arêtes ou fuites de lumière. Compare fog natif, effet plus simple et chemin avancé au même cadrage.

Valide un panache chaud et la brume de chute sous la même rafale, puis observe le brouillard en plein jour et éclairage rasant. Note origine du signal, advection, persistance, distance de visibilité, stabilité et temps volumétrique dans le Player. [Pluie](rain-precipitation.md) · [Optique](fluid-optics.md) · [Performances](fluid-performance.md)
