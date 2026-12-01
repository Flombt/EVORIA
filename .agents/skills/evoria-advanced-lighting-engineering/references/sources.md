# Sources et vérification

Vérification le 1er décembre 2026. Pour tout ajout, distinguer loi physique, approximation, option native (version et prérequis), réglage proposé et observation mesurée. Conserver édition, URL ou source locale, données d’entrée, unités, géométrie, incertitude et droits avant de réutiliser une illustration ou une mesure.

## Format et moteur

- Format Agent Skills et règles de découverte dans Codex, notamment `.agents/skills` entre dossier de travail et racine reconnue. [Spécification Agent Skills](https://agentskills.io/specification) · [OpenAI, Build skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
- Documentation Unity consultée pour les deux versions résolues, avec copie locale dans `Library/PackageCache/com.unity.render-pipelines.high-definition@…/Documentation~`. Utiliser le `package.json` de la copie versionnée et lire les pages pertinentes référencées dans la [matrice](compatibility.md). Le code de `Runtime/Lighting/Shadow/HDShadowManager.cs` confirme la limite observée de l’atlas directionnel. [HDRP 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/index.html) · [HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)
- Documentation de Shader Graph et conventions pour la fonction HLSL d’exemple. [Custom Function 17.2](https://docs.unity3d.com/Packages/com.unity.shadergraph@17.2/manual/Custom-Function-Node.html)
- Documentation Blender, gestion des couleurs et choix de transformation de vue. Comparer les réglages réellement présents dans le fichier et l’espace de chaque export. [Vues Blender 5.2](https://docs.blender.org/manual/nb/5.2/render/color_management/displays_views.html)

## Physique, métrologie et optique naturelle

| Référence | Décision associée |
|---|---|
| BIPM, *Principles governing photometry* (2019), et NIST, réalisation de la candela | Différencier flux, intensité, irradiance, lux et luminance. [BIPM](https://www.bipm.org/documents/20126/27085544/bipm%20publication-ID-3320.pdf/) · [NIST](https://www.nist.gov/pml/sensor-science/optical-radiation/realization-candela) |
| Kajiya (1986), Pharr, Jakob et Humphreys, PBRT 4e éd. | Équation du transport, BSDF, Fresnel et transmission. [Article](https://doi.org/10.1145/15886.15902) · [Équation et visibilité](https://pbr-book.org/4ed/Light_Transport_I_Surface_Reflection/The_Light_Transport_Equation) · [Interfaces](https://pbr-book.org/4ed/Reflection_Models/Specular_Reflection_and_Transmission) |
| Schlick (1994), Heitz (2014) | Approximation de Fresnel et masquage microfacettes. [Schlick](https://doi.org/10.1111/1467-8659.1330233) · [Heitz](https://jcgt.org/published/0003/02/03/) |
| US Naval Observatory et NASA/JPL | Géométrie, demi-diamètre moyen, crépuscules, site, référentiel et éphémérides. [USNO](https://aa.usno.navy.mil/faq/RST_defs) · [Horizons](https://ssd.jpl.nasa.gov/horizons/manual.html) |
| Kyba, Mohar et Posch (2017), Krieg (2021) | Éclairement nocturne mesuré et variabilité des sites, lune et couverture. [Moonlight](https://academic.oup.com/astrogeo/article/58/1/1.31/2938119) · [Campagne nocturne](https://pmc.ncbi.nlm.nih.gov/articles/PMC8526603/) |
| Jacquemoud et Baret (1990), PROSPECT | Propriétés optiques, structure et pigments des feuilles. Les paramètres HDRP nécessitent leur propre calibration. [Article](https://www.sciencedirect.com/science/article/pii/003442579090100Z) |
| Pope et Fry (1997) et PBRT 4e éd. | Absorption de l’eau pure, extinction et transmittance. Le spectre publié décrit l’eau et le protocole étudiés. [Mesures](https://pubmed.ncbi.nlm.nih.gov/18264420/) · [Transmittance](https://pbr-book.org/4ed/Volume_Scattering/Transmittance) |
| Spitschan et al. (2016), Lekner et Dorf (1988), Wiscombe et Warren (1980) | Irradiance du ciel mesurée sur plan, optique des matériaux mouillés et albédo spectral de la neige. [Ciel](https://pmc.ncbi.nlm.nih.gov/articles/PMC4895134/) · [Mouillage](https://doi.org/10.1364/AO.27.001278) · [Neige](https://atmos.uw.edu/~sgw/PAPERS/1980_WWI.pdf) |
| Bruneton et Neyret (2008), Organisation météorologique mondiale | Diffusion atmosphérique et géométrie des photométéores. [Diffusion](https://doi.org/10.1111/j.1467-8659.2008.01245.x) · [Photométéores](https://cloudatlas.wmo.int/en/photometeors.html) · [Arc-en-ciel](https://cloudatlas.wmo.int/en/rainbow.html) |

Pour un audit photométrique, privilégier les mesures avec une méthode et une géométrie indiquées. Pour le jeu, consigner le réglage de départ, la preuve dans le Player et l’écart choisi. Garder les références versionnées dans les guides de décision.
