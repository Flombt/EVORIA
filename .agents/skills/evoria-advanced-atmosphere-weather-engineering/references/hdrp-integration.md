# Intégrer l’environnement dans HDRP 17.6

Vérifie l’éditeur `6000.6.2f1` et les versions HDRP, Shader Graph et VFX Graph `17.6.0` selon le manifest, le lock et les packages installés. Vérifie à nouveau si le dépôt évolue. Pour le système atmosphérique, contrôle les trois niveaux qui activent une fonctionnalité. Il s’agit de l’asset HDRP du profil, des Frame Settings actifs (y compris la caméra ou probe) et des overrides de volume résolus. [Manuel HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)

| Adaptateur | Intégration et vérification |
|---|---|
| Ciel et astres | Visual Environment, Physically Based Sky, Directional Light et Celestial Body. Étalonne unités et orientation avec l’éclairage direct. |
| Nuages | Cloud Layer ou Volumetric Clouds selon épaisseur, altitude, ombre et coût. Le vent horizontal du second utilise des km/h. |
| Milieux | Fog et Local Volumetric Fog selon distance et conditions. Inspecte le rendu sous l’eau, des transparents et des probes. |
| Lumière et vues | Ombres, lumière volumétrique, Exposure, réflexion et GI configurés par qualité et plateforme. Inspecte leur rendu en concurrence. |
| Extensions | Shader Graph avec fonction HLSL, matériau ShaderLab compatible HDRP ou Custom Pass uniquement où la scène l’exige. Vérifie injection, buffers, ombres, reflections et rendu en Player. |

Un contrôleur C# peut piloter des instances de Volume Profiles dédiées à l’exécution. Réserve aux outils auteur la mutation volontaire d’assets sérialisés. Vérifie profondeur et conventions d’espace graphique ainsi que les propriétés présentes dans le package. Évite l’hypothèse que chaque effet custom apparaît dans les cubemaps, reflets d’eau ou passes DXR. Compare au minimum DX12 de l’environnement de référence et le repli sans ray tracing. Qualifie Metal séparément.

Le sample HDRP contient des études Time Of Day, Celestial Bodies et Night Sky ainsi que des exemples volumétriques. Cherche la démonstration correspondante dans les samples et le manuel de cette version. Inspecte ses réglages dans une copie de travail dédiée si une importation devient utile à la tâche. Une démonstration est une référence d’intégration. [Unity, contenu HDRP fourni en exemple](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/HDRP-Sample-Content.html)
