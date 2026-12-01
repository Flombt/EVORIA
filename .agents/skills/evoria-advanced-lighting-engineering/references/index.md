# Index de décision

Pour une intervention, charge les lignes pertinentes et les scénarios indiqués. Utilise les identifiants LGT et T tels quels dans les preuves.

| Demande, symptôme ou mots-clés | Références et premier contrôle | Essais |
|---|---|---|
| Primaire, version, asset actif, Frame Settings, pipeline, feature support | Identifier le package résolu et les réglages en vigueur. [Compatibilité](compatibility.md) | T57–T60 |
| Contrat, runtime, révision, chargement, replay, contexte local | Localiser le producteur et l’unité de chaque valeur. [Architecture et données](integration.md) | T08, T61–T62 |
| Lux, candela, EV100, BRDF, roughness, énergie, chromaticité | Fixer l’orientation du récepteur et lire séparément le direct et le diffus. [Mesures et PBR](photometry-pbr.md) | T03, T05, T13–T14 |
| Soleil, lune, aube, ombre à midi, pleine lune, saisons, sun/moon | Comparer la direction vers l’astre, son disque et le vecteur d’ombre. [Sources et cycle](celestial-light.md) · [Ombres](shadows.md) | T07–T20 |
| Ombre flottante, shadow acne, cascades, contact, vent, terrain, flicker | Vérifier le contact réel puis le caster, son LOD et la passe Shadow. [Ombres](shadows.md) · [Diagnostic](diagnostics.md) | T21, T24–T28, T56 |
| Nuit trop claire, rebond, APV, sky occlusion, SSGI, probe, SSR, planar, DXR | Isoler diffus indirect et reflet, lire les données de bake, déplacer un objet hors champ. [GI et reflets](indirect-and-reflections.md) | T29–T34, T58 |
| Fougère sombre, plastique, backlight, thickness, SSS, stone, wetness, givre, faune | Éprouver le matériau avec une source fixe côté face et dos. [Récepteurs](natural-receivers.md) · [Diagnostic](diagnostics.md) | T21–T25, T45–T48 |
| Eau opaque, glint, Fresnel, waterfall, refraction, caustics, underwater | Contrôler profondeur, normales animées, caméra, source et chemin de repli des reflets. [Optique de l’eau](water-optics.md) · [GI et reflets](indirect-and-reflections.md) | T34–T43 |
| Rayons, shafts, fog, cloud shadow, éclair, arc-en-ciel, halo, aurore, éclipse | Contrôler l’état atmosphérique, le chemin du rayon et le récepteur. [Atmosphère](atmospheric-light.md) · [Caméra](camera-and-display.md) | T19–T20, T43–T54 |
| Auto exposure, pumping, tone mapping, SDR/HDR, bloom, TAA, ghosting, confort | Revenir en exposition fixe, isoler la chaîne d’affichage puis le mouvement. [Caméra et affichage](camera-and-display.md) | T49–T55, T60 |
| .blend à livrer, vue sombre, HDRI, fond neutre, transmission en mouvement | Configurer les sources par famille et rouvrir dans Blender. [Standard d’aperçu](blender-asset-preview.md) | Contrôles de la vue 3D |
| Calibration optique, gris/chrome, comparaison Blender et HDRP | Fixer la lumière et l’exposition, puis contrôler le matériau et l’import si demandé. [Calibration](asset-calibration.md) | T01–T06, T63–T64 |
| Ultra, VRAM, frametime, optimisation, streaming, upscaling | Figer état et trajet, comparer une passe et un profil à la fois. [Qualité et performance](quality-performance.md) | T57–T60 |
| Lighting Studio, fixtures, dossier de preuves, protocole graphique | Choisir le banc, la pose, le profil et les mesures avant le test. [Laboratoire](lighting-laboratory.md) · [Catalogue](lighting-profiles.md) · [Matrice](test-matrix.md) |
| Confirmer une valeur physique ou une capacité | Vérifier la géométrie de mesure et le millésime de la documentation. [Sources](sources.md) · [Compatibilité](compatibility.md) |

## Exemples de sélection et preuves attendues

| Demande | Décision et preuve |
|---|---|
| « Audite les ombres du chêne au lever. » | Ombres et sources, LGT-009/010, T11–T13 et T25–T26. Comparer direction et longueur sur le plan, masque du sommet et glissement de la canopée au cours d’un travelling. Associer arbres pour le caster. |
| « Corrige les reflets de rivière sous la lune. » | Eau et réflexion, LGT-002/031, T32–T36. Déplacer l’observateur, sortir un arbre du champ et vérifier le reflet résiduel. Associer fluides pour la surface et les normales. |
| « Calibre la flore sur plateau blanc. » | Standard studio, LGT-035/036, T01–T06 et T63–T64. Capturer gris/chrome, vues fixes et canaux, puis inspecter la hiérarchie importée. Associer flore pour le cadrage d’un organe. |
| « Compare High et Ultra dans le sous-bois. » | Performance et indirect, LGT-034, T57/T59. Verrouiller état et trajet, relever CPU, GPU, mémoire et artefacts par profil. Associer performance pour l’instrumentation. |
| « Vérifie que les caustiques diminuent après le coucher. » | Eau et cycle, LGT-030/016/002, T39–T41. Utiliser une vue fixe au-dessus et sous la surface, comparer à EV fixe et isoler le masque de contribution directe. |
| « Calibre un échantillon de schiste sur plateau blanc pour comparer Blender et Unity. » | Standard studio et géologie, LGT-035/036, T03–T06 et T64. Calibrer caméra, lumières et chaîne de couleur. Garder les reliefs et microlobes des matériaux. |
| « Modélise le rhizome de cette fougère. » | Flore pilote les organes. Charger le standard lumière seulement si une présentation ou un audit est demandé. |
| « Calcule l’heure civile du lever à cette latitude. » | Atmosphère/astronomie pilote les éphémérides. Charger la compétence éclairage pour les conséquences sur le rendu du relief. |
| « Corrige le débit d’un affluent ou une collision du rig. » | Fluides ou caméra pilote la tâche. Ajouter une compétence lumière pour un effet visible explicitement concerné. |
