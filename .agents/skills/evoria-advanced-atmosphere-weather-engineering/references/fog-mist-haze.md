# Brouillards et brumes spatiales

| Origine | Entrée du profil et répartition |
|---|---|
| Rayonnement | Sol refroidi près de la saturation en nuit calme humide, inversion basse, dissipation possible par ensoleillement et mélange |
| Vallée | Air froid drainé vers les bas-fonds, limite d’inversion placée par rapport au relief, stratification sous la crête |
| Advection | Air humide refroidi au-dessus d’une surface froide, couverture qui se déplace avec la masse d’air |
| Évaporation | Air froid au-dessus d’une eau relativement chaude. Mélange de vapeur et condensation visible localement. |
| Givrant | Gouttelettes surfondues et dépôt sur les surfaces froides exposées |
| Brume sèche et fumées | Extinction d’aérosols avec dispersion et source identifiées |

Calibre d’abord l’extinction globale avec des silhouettes de distance connue. Pour un objectif de visibilité optique, déclare le seuil de contraste, puis remonte à `σ_t = −ln(seuil)/distance` dans un milieu homogène. Relie au paramètre de distance d’atténuation du brouillard HDRP selon sa définition. Utilise Local Volumetric Fog pour nappe, poche ou bord de rive. Fixe hauteur, profil de densité, fondu et orientation. Consulte les limites de portée et de précision des volumes avant d’ajouter une couche procédurale. [NWS, types de brouillard](https://www.weather.gov/media/zhu/ZHU_Training_Page/fog_stuff/fog_guide/fog.pdf), [Unity, brouillard local 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/local-volumetric-fog-volume-reference.html)

Teste de l’intérieur, en limite et au-dessus, de jour et au lever. Compare les mêmes distances en ciel clair. Dans une vallée, la nappe doit épouser son altitude et dégager certains reliefs. Réduis les raccords abrupts, le bruit de froxels et les doublons de brume de l’eau et de l’air. Voir [lumière volumétrique](volumetric-lighting.md).
