# Vision humaine, regard et adaptation lumineuse

## Distinguer les intentions visuelles

| Profil de perception | Décisions |
|---|---|
| Human Vision | Regard contrôlable, horizon lisible, profondeur de champ et flou très faibles ou coupés, exposition stable et adaptation progressive, météo présente dans le volume du paysage |
| Cinematic Lens | Focale, capteur, ouverture, filtres, mise au point, flou et effets de lentille peuvent servir un cadrage ou une séquence dirigée. Vérifier les limites d’accessibilité et le retour au mode exploration. |

Pendant la marche, la tête et les mécanismes de stabilisation du regard amortissent certains mouvements corporels. Une caméra en perspective monoculaire sur écran traduit ce comportement par une base stable et des contributions secondaires. L’objectif de calibration est de conserver un repère du regard et une réponse contrôlable. Compare face à un objet lointain, puis près d’un objet latéral où le défilement est sensible à la translation. [Réponse vestibulo-oculaire pendant la locomotion](https://pubmed.ncbi.nlm.nih.gov/2754477/) · [Head bob](head-bobbing.md) · [Prévention de l’inconfort](motion-sickness-prevention.md)

## Expo native et transitoires

1. Prends l’exposition fixe de Fondation comme témoin. Fixe type de ciel, intensité de lumière, Volume, tonemapping et cadrage. Jauge d’abord contrastes et visibilité de la forêt, de la prairie et d’une zone intérieure sur ce témoin. [Pipeline graphique Evoria](../../../../docs/GRAPHICS_PIPELINE.md)
2. Pour un besoin de passage sombre–clair, compare `Automatic`, `Automatic Histogram` ou `Curve Mapping` selon le comportement recherché. L’histogramme écarte des portions sombres ou brillantes de l’image selon les percentiles. Le masque de mesure ou la pondération centrale peut réduire l’effet du ciel ou d’un sujet proche. Compare l’évolution EV avant et après le réglage.
3. En `Progressive`, règle les deux vitesses d’adaptation et des limites compatibles avec le paysage. Une source forte ponctuelle ou un éclair doit se lire brièvement tout en évitant une pompe d’exposition ensuite. Utilise des captures de luminance, l’outil de debug Exposure et des mesures à temps fixes. La vue Scene peut appliquer une adaptation instantanée. Prends la vue Game ou le Player comme preuve temporelle. [Exposure HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/reference-override-exposure.html)
4. Laisse l’override HDRP choisir le niveau final. Pour un changement de lieu, sélectionne correctement le Volume et sa zone de fondu. Si un changement d’ambiance impose une contrainte temporaire, passe un état au producteur d’éclairage ou à un seul adaptateur d’exposition. Efface les courbes et signaux transitoires au changement de scène selon le contrat du rendu.

## Parcours étalon

Observe un arbre à l’ombre vers une prairie lumineuse, puis fais le trajet inverse et pivote du sol au ciel sans changer de position. Note limite EV, compensation, zone de mesure, temps de retour, moment de lisibilité des détails et réactions à un éclair réduit. Teste en conservant le tonemapping et les réglages de caméra comparables. Écarte une configuration où chaque pivot déclenche une adaptation visible ou où un passage fréquent masque longtemps des détails utiles. [Éclairage Evoria](../../evoria-lighting-atmosphere/SKILL.md) · [Post-production Evoria](../../evoria-post-processing/SKILL.md) · [HDRP](hdrp-integration.md)
