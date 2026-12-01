# Livraison du skill d’éclairage avancé d’EVORIA

Vérifications du 1er décembre 2026 dans le dépôt principal `D:/EVORIA`. Le périmètre couvre la compétence et ses outils d’audit. Le jalon Fondation conserve le cadrage d’une scène technique en rastérisation. Le catalogue prépare les futurs jalons dynamiques. [Compétence](../../.agents/skills/evoria-advanced-lighting-engineering/SKILL.md) · [Feuille de route](../ROADMAP.md)

## Implantation et sources locales

Le dossier OneDrive ouvert dans Codex contient les sorties de flore. Le dépôt principal contient les réglages Unity, la scène de référence, TreeLaboratory, les bibliothèques d’arbres, les travaux de flore et de géologie et le registre de compétences. Il porte le paquet. Le checkout `D:/EVORIA/EVORIA` a sa propre racine Git et a servi de témoin des versions.

L’inspection a croisé les règles du dépôt, vision et jalons de la vallée, plan graphique, registre d’assets, profils, scènes et scripts locaux. Les compétences d’arbres, flore, géologie, fluides, atmosphère et astronomie, caméra, matériaux, Blender, HDRP, HLSL, VFX Graph, procédural, performance et audit visuel ont orienté les responsabilités et le routage. Les composants et contrats futurs sont indiqués comme tels. [Registre du dépôt](../SKILLS_INDEX.md) · [Pipeline graphique](../GRAPHICS_PIPELINE.md)

## Fichiers créés

| Ressource | Fichiers |
|---|---|
| Point d’entrée et métadonnées | [SKILL.md](../../.agents/skills/evoria-advanced-lighting-engineering/SKILL.md) · [agents/openai.yaml](../../.agents/skills/evoria-advanced-lighting-engineering/agents/openai.yaml) |
| Routage et intégration | [index.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/index.md) · [integration.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/integration.md) · [compatibility.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/compatibility.md) |
| Physique et sources | [photometry-pbr.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/photometry-pbr.md) · [celestial-light.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/celestial-light.md) · [shadows.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/shadows.md) |
| Diffus indirect et réflexions | [indirect-and-reflections.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/indirect-and-reflections.md) |
| Récepteurs et milieux | [natural-receivers.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/natural-receivers.md) · [water-optics.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/water-optics.md) · [atmospheric-light.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/atmospheric-light.md) |
| Perception et studio | [camera-and-display.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/camera-and-display.md) · [asset-calibration.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/asset-calibration.md) |
| Outils, qualité et méthodes | [quality-performance.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/quality-performance.md) · [diagnostics.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/diagnostics.md) · [lighting-laboratory.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/lighting-laboratory.md) |
| Catalogues et sources | [lighting-profiles.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/lighting-profiles.md) · [test-matrix.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/test-matrix.md) · [sources.md](../../.agents/skills/evoria-advanced-lighting-engineering/references/sources.md) |
| Gabarits réutilisables | [lighting-profile.json](../../.agents/skills/evoria-advanced-lighting-engineering/assets/templates/lighting-profile.json) · [lighting-run.json](../../.agents/skills/evoria-advanced-lighting-engineering/assets/templates/lighting-run.json) · [lighting-report.md](../../.agents/skills/evoria-advanced-lighting-engineering/assets/templates/lighting-report.md) · [capture-log.md](../../.agents/skills/evoria-advanced-lighting-engineering/assets/templates/capture-log.md) · [benchmark.md](../../.agents/skills/evoria-advanced-lighting-engineering/assets/templates/benchmark.md) |
| Exemples techniques | [lighting-input.fixture.json](../../.agents/skills/evoria-advanced-lighting-engineering/assets/examples/lighting-input.fixture.json) · [lighting-input.moon.fixture.json](../../.agents/skills/evoria-advanced-lighting-engineering/assets/examples/lighting-input.moon.fixture.json) · [ThinMediumTransmittance.hlsl](../../.agents/skills/evoria-advanced-lighting-engineering/assets/examples/ThinMediumTransmittance.hlsl) |
| Scripts Python | [lighting_catalog.py](../../.agents/skills/evoria-advanced-lighting-engineering/scripts/lighting_catalog.py) · [inspect_unity_project.py](../../.agents/skills/evoria-advanced-lighting-engineering/scripts/inspect_unity_project.py) |
| Livraison | Ce rapport, référencé depuis [VALIDATION.md](../VALIDATION.md) |

## Couverture du cahier des charges

| Chapitres | Application |
|---|---|
| 1–5 | Implantation, ownership des assets et des états, skill compact et ouverture progressive des références, Base Color et export studio contrôlés. |
| 6–9 | Photométrie et radiométrie, transport PBR, couleur et classification des sources, valeurs de départ documentées. |
| 10–16 | Soleil et Lune, phases et transitions, saisons, nuages, cascades, ombres de végétation et relief. |
| 17–18 | Ambiance, GI précalculée, APV/Sky Occlusion, SSGI et RTGI, hiérarchie spéculaire, sondes et reflets d’écran. |
| 19–28 | Transmission et déformation foliaires, bois, roches et sols, Fresnel et réfraction, caustiques, écume, milieux aquatiques, mouillage, neige, glace et faune. |
| 29–33 | Diffusion et extinction atmosphériques, pluie et brumes, sources transitoires, photométéores et sources locales futures. |
| 34–37 | Exposition, vision première personne et confort, affichage, stabilité temporelle et calibration du studio blanc entre Blender et Unity. |
| 38–41 | Contrats de publication, révisions et caches, qualité Performance/High/Ultra/Cinematic, budgets de trame et futur Lighting Studio. |
| 42–44 | 36 profils LGT-001 à LGT-036, projet de Lighting Laboratory, 64 protocoles T01 à T64 reliés aux fiches. |
| 45–47 | Diagnostics par symptôme, exemples de demandes et ordre proposé des travaux futurs au fil des jalons. |
| 48–50 | Sources primaires, matrices et gabarits contrôlés, critères mesurables, invariants d’intégration et limites documentées. |

Le [catalogue](../../.agents/skills/evoria-advanced-lighting-engineering/references/lighting-profiles.md) contient chaque fiche, avec entrées, récepteurs, direct et diffus, ombres, reflets, volumes, exposition, mesures et repli. La [matrice](../../.agents/skills/evoria-advanced-lighting-engineering/references/test-matrix.md) contient chaque précondition, caméra, contrôle, preuve et attendu, avec des relevés d’exécution réutilisables. Au départ, les 64 fiches portent `NOT RUN`.

## Intégration dans l’existant

- [AGENTS.md](../../AGENTS.md) et [SKILLS_INDEX.md](../SKILLS_INDEX.md) pointent vers le nouveau référent et explicitent la sélection au niveau du livrable.
- [Éclairage d’un plan fixe](../../.agents/skills/evoria-lighting-atmosphere/SKILL.md) garde la procédure rapide et renvoie vers l’ingénierie avancée.
- [Atmosphère, astronomie et météo](../../.agents/skills/evoria-advanced-atmosphere-weather-engineering/SKILL.md) publie le temps, les astres, les conditions et événements. Son workflow renvoie vers le nouveau skill pour les conséquences lumineuses.
- [Flore](../../.agents/skills/evoria-advanced-forest-flora-engineering/SKILL.md) applique la calibration commune et conserve ses cadrages par taxon. La référence de calibration complète le [standard commun de production](../art/ASSET_PRODUCTION_STANDARD.md) avec le contrôle de Base Color et renvoie au studio spécialisé de la [géologie](../../.agents/skills/evoria-advanced-geology-ground-engineering/SKILL.md).

## Compatibilité et sources consultées

| Projet | Unity | HDRP manifest | HDRP lock/cache | Conséquence |
|---|---|---|---|---|
| D:/EVORIA | 6000.2.13f1 | 17.6.0 | 17.2.0 | Les fichiers et le cache documentent 17.2. La résolution effective doit être requalifiée au prochain essai Unity. |
| D:/EVORIA/EVORIA | 6000.6.2f1 | 17.6.0 | 17.6.0 | Référence versionnée distincte. La scène de vallée y est absente dans l’état de travail inspecté. |

Le poste indique RTX 5070 Ti Laptop, 12 227 MiB de mémoire vidéo reportée, pilote 621.24, Core Ultra 7 255HX et 31,41 Gio de RAM détectée. La matrice relie les réglages sérialisés aux préconditions, à la mesure et au repli. La cible Ultra de 60 i/s QHD/QHD+ relève d’une mesure future. [Matrice de compatibilité datée](../../.agents/skills/evoria-advanced-lighting-engineering/references/compatibility.md) · [Protocole de mesure](../../.agents/skills/evoria-advanced-lighting-engineering/references/quality-performance.md)

Sources principales : manuel et code local HDRP 17.2 et 17.6, Shader Graph, Blender, Agent Skills et OpenAI, BIPM/NIST, USNO/JPL, publications de photométrie nocturne, PROSPECT, PBRT, références sur Fresnel, la neige, le mouillage et la diffusion atmosphérique, et Atlas des nuages de l’OMM. La bibliographie rattache chaque source à l’usage et indique les conditions de réemploi. [Bibliographie et protocole](../../.agents/skills/evoria-advanced-lighting-engineering/references/sources.md)

## Vérifications réalisées

- Le validateur officiel de `skill-creator` accepte le paquet. Les deux fichiers YAML ont été lus en UTF-8. Le `SKILL.md` tient sur 25 lignes. L’app-server de Codex CLI 0.166.0 découvre une entrée de projet active, avec son interface, depuis `D:/EVORIA`. Le checkout imbriqué et le dossier de sorties sont des contextes de découverte distincts.
- Les 50 chapitres d’`EVORIA_MISSION_SKILL_ECLAIRAGE.md` ont été examinés et leur couverture est documentée ci-dessus. Les suites d’identifiants LGT et T concordent avec la spécification. Le script contrôle champs, doublons, couverture croisée et existence des liens relatifs. Les recherches ciblées retournent les profils et les scénarios associés.
- Le validateur des relevés a accepté les quatre statuts dans des fixtures de structure et rejeté huit cas incomplets ou incohérents, dont un doublon de profil, un scénario répété ou manquant et une preuve absente. Ces fixtures vérifient le format des dossiers de preuve.
- Le script de relevé confirme les deux installations et l’asset HDRP référencé. 24 pages HDRP référencées sont présentes dans chacun des caches. Les fonctions SSR, Water et DXR sont désactivées dans l’asset sérialisé inspecté.
- L’exemple HLSL compile avec DXC hors Unity en `ps_6_0`. La formule de transmittance et les vecteurs des fixtures ont fait l’objet de vérifications numériques sur CPU.
- Une revue indépendante a rejoué le chemin documentaire d’un reflet d’arbre disparaissant sous la pleine lune. T33 garde maintenant visible l’emplacement du reflet tandis que l’arbre sort du champ, LGT-002 référence le test et fournit une fixture lunaire. T16 précise la comparaison pleine lune et nouvelle lune.
- Six demandes ont été classées à partir des descriptions YAML en revue indépendante. Transmission et pénombre, et calibration d’un schiste entre Blender et Unity, relèvent du nouveau skill. Maillage d’une fougère, éphémérides du lever, réglage rapide d’un plan fixe et calcul de débit relèvent de leurs compétences spécialisées. La description du skill rend explicite la calibration Blender–Unity. Ce contrôle porte sur le routage des workflows.

Pour reproduire les contrôles principaux depuis `D:/EVORIA` dans PowerShell :

```powershell
rtk proxy python -X utf8 .agents/skills/evoria-advanced-lighting-engineering/scripts/lighting_catalog.py check
rtk proxy python -X utf8 .agents/skills/evoria-advanced-lighting-engineering/scripts/lighting_catalog.py scenario T33
rtk proxy python -X utf8 .agents/skills/evoria-advanced-lighting-engineering/scripts/inspect_unity_project.py .
```

## Validation graphique à effectuer au jalon concerné

La divergence de versions du checkout principal est à résoudre avant un essai d’intégration. Le banc de bassin lunaire et les scènes dédiées du Lighting Laboratory restent à préparer. Le dépôt possède une scène technique et un laboratoire d’arbres exploitables selon leur état de travail. Qualifier les passes dans Unity, la comparaison Blender–Unity, le confort des éclairs, les replis sur Metal, et le coût par profil sur un Player représentatif. Les 64 tests de la matrice restent à exécuter. Les ressources livrées ici permettent de préparer, consigner et vérifier ces essais.


## Aperçu Blender des assets naturels

Le [standard d’aperçu](../../.agents/skills/evoria-advanced-lighting-engineering/references/blender-asset-preview.md) et son configurateur pilotent six profils. La variante [WAT-048 éclairée](../../ArtSource/Waterways/WAT-048/EVORIA_WATERFALL_MEDIUM_TEST_01_PREVIEW.blend) se rouvre dans Blender 5.2.1 en Aperçu matériau, avec fond gris et HDRI emballé. Le SHA-256 du fichier d’origine est inchangé.

- Comparaison après réouverture des coordonnées de maillage, de la topologie, des clés et courbes d’animation, des nœuds de matériau et des poses évaluées aux images 1, 34, 67, 149, 228, 309 et 391. Les deux scènes référencent les mêmes objets de modèle. La désactivation de la collection de revue retire les trois lampes et laisse le modèle visible. La scène d’auteur ne référence pas la collection.
- Inspection du seuil, de la lame, du pied et de l’écume en vue 3D de face, de profil, de trois quarts et sur le côté arrière. Le dessin d’aperçu Eevee sur 19 images successives, à 1120 × 790 sur RTX 5070 Ti Laptop, a atteint 18,3 i/s médianes et 57,1 ms au p95. La lecture de la timeline à 30 i/s peut passer des images. La réfraction en espace écran reste approximative.
- Le test indépendant sur une roche animée de 13 cm a vérifié la sélection automatique du profil macro, la conservation de la scène d’auteur, l’exclusion du studio hérité, le réglage indépendant du fond et du HDRI et l’absence de rig dupliqué après relance.
