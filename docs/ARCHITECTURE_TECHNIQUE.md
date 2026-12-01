# Plan technique de The First Valley

Le projet utilise Unity 6, C# et HDRP. Les fichiers et le comportement de la scène de Fondation sont décrits dans [ARCHITECTURE.md](ARCHITECTURE.md). Les essais ci-dessous concernent la future vallée. Les profils cibles et la méthode de comparaison figurent dans le [pipeline graphique](GRAPHICS_PIPELINE.md).

## 1. Rendu de référence

La Fondation établit une référence HDRP avec soleil directionnel, ciel physique, ambiance dynamique issue du ciel, brume volumétrique, ACES et TAA. Le build Windows cible DirectX 12. Le profil Apple Silicon devra être mesuré sous Metal avant de régler la densité de brume et la distance des ombres. [Fonctionnalités prises en charge par HDRP dans Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/render-pipelines/choose-a-render-pipeline/feature-comparison)

| Sujet | Essai prévu pour la vallée |
|---|---|
| Éclairage indirect | Calibrer la référence issue du ciel. Comparer les rebonds diffus avec Adaptive Probe Volumes, puis évaluer la contribution et le coût du SSGI dans le sous-bois. |
| Reflets | Tester des sondes autour du bassin et comparer l’apport des SSR sur les surfaces d’eau et la roche humide. |
| Ombres | Ajuster la distance, la résolution et les cascades des ombres directionnelles à partir du belvédère et du sous-bois. |
| Géométrie | Préparer des LOD et mesurer l’instanciation et l’occlusion sur la végétation dense. Conserver un relief distant simplifié. |
| Reconstruction | Mesurer la résolution native avec TAA avant d’évaluer une résolution interne réduite et les upscalers pris en charge sur chaque GPU. |
| Ray tracing | Mesurer un essai DXR facultatif sur Windows compatible lorsque les images de référence et les temps de trame le justifient. La base de rendu reste en rastérisation. |

## 2. Parcours et environnement

1. Construire un Unity Terrain d’environ 256 × 256 m entouré d’un relief lointain allégé. Définir les pentes et les vues depuis la caméra à 1,65 m dans le volume de jeu.
2. Guider le parcours avec les pentes, les roches et un sous-bois dense en périphérie. S’assurer que la boucle reste praticable à la marche, y compris au retour du belvédère.
3. Tester quatre à six couches PBR, notamment terre forestière, mousse, herbe de prairie, galets et roche. Vérifier les variations à grande échelle et les transitions de surface sur un échantillon avant d’étendre le terrain.
4. Évaluer les détails instanciés pour les herbes et les fougères. Préparer des arbres multi-LOD avec une solution distante et un mouvement léger au vent.
5. Donner au ruisseau un tracé cohérent avec le dénivelé et un bassin calme. Comparer HDRP Water à un mesh de ruisseau avec matériau HDRP lorsque le débit, les berges et la profondeur seront définis.
6. Positionner le soleil de fin d’après-midi et valider l’exposition à la clairière, dans le sous-bois et depuis le belvédère. [Direction artistique](ART_DIRECTION.md)

Pour le jalon de faune, le [dossier de conception](WILDLIFE_DESIGN.md) propose un chevreuil de lisière et les essais de locomotion, de perception et de comportement associés.

## 3. Validation par plateforme

Utiliser HDRP/Lit ou Shader Graph pour les matériaux à vérifier sous DirectX 12 et Metal. Adapter les réglages d’import de texture à la plateforme et à la distance d’observation. Réserver les textures 4K aux surfaces dont le détail est visible. Enregistrer les sons spatialisés du futur jalon en WAV source dans LFS et choisir la compression dans Unity.

Mesurer les temps de trame CPU et GPU et les FPS sur le même parcours en Standalone. Consigner la version Unity, le GPU, la résolution de sortie et interne, le profil de qualité, les passes activées et les temps de trame. Les résultats Mac dépendront du modèle Apple Silicon retenu. [Critères du jalon](ROADMAP.md)
