---
name: evoria-advanced-lighting-engineering
description: >-
  Concevoir, calibrer ou auditer le transport lumineux d’EVORIA dans Unity HDRP et configurer l’aperçu lumineux universel des assets dans Blender.
  Utiliser pour la réponse du rendu aux états célestes et météo, les ombres, la GI, les reflets,
  l’optique de l’eau, la transmission végétale, la volumétrie et les audits d’exposition.
---

# Éclairage avancé d’EVORIA

Ouvre le [jalon actif](../../../docs/ROADMAP.md) et le [pipeline graphique](../../../docs/GRAPHICS_PIPELINE.md). Sélectionne les références dans l’[index par décision](references/index.md). La compétence s’applique à une feuille comme à une scène complète. Un travail d’anatomie, de débit ou d’éphémérides suit d’abord la compétence qui produit cette donnée. Pour la retouche rapide d’une vue existante à une heure fixe, consulte [la procédure courte](../evoria-lighting-atmosphere/SKILL.md). Au jalon Fondation, utilise les protocoles dynamiques comme études ou essais de laboratoire selon la demande.

## Aperçu des assets Blender

Pour tout `.blend` d’asset à livrer selon le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first), lancer le [configurateur d’aperçu](scripts/blender_asset_preview.py) et appliquer le [standard d’ouverture Blender](references/blender-asset-preview.md). Choisir le profil adapté à la matière, contrôler des vues et des instants pertinents à la réouverture et garder les réglages de présentation hors de la scène source de jeu. Configurer l’aperçu dans la source finale. Pour une reprise, préserver la version d’origine.

Pour un substrat destiné à la macro, utiliser `PREVIEW_SOIL` et contrôler le sol nu à exposition stable sous les trois incidences. [Inspection des sols](references/blender-asset-preview.md#inspection-des-sols)

Pour calibrer une vue 3D, utiliser la ligne **Aperçu 3D** du [coordinateur professionnel](../evoria-blender-professional-toolkit/SKILL.md#selon-le-sujet). Appliquer le look-dev dans `EVORIA_PREVIEW_LIGHTING` à l’aide du configurateur EVORIA.

## Études et intégration dans Unity HDRP

Utiliser ce parcours pour un travail sur l’éclairage du projet ou un essai HDRP demandé.

1. **Établir la configuration.** Compare l’éditeur, le manifest, le lock, le cache et le rendu effectif. Identifie la scène, le profil qualité, l’asset HDRP, les Frame Settings, le Volume et l’API cible. Utilise le [relevé local](references/compatibility.md) et le [script d’inspection](scripts/inspect_unity_project.py).
2. **Identifier l’autorité.** L’[atmosphère et la météo](../evoria-advanced-atmosphere-weather-engineering/SKILL.md) publient heure, astres, météo et événements. Les assets fournissent géométrie et matériaux. Les systèmes d’environnement fournissent les états. L’éclairage coordonne sources, ombres, transport et reflets. La caméra possède les réglages de perception. Lis les [contrats](references/integration.md) pour connecter des consommateurs.
3. **Isoler le phénomène.** Prépare une vue et une exposition fixe, une surface de référence et un cas reproductible choisi parmi les [36 profils](references/lighting-profiles.md). Calibre le direct et le ciel. Ajoute ou neutralise une passe à la fois. Privilégie HDRP natif, avec une extension ciblée lorsqu’un observable la justifie. Pour les assets, applique le [protocole de calibration optique](references/asset-calibration.md).
4. **Éprouver le résultat.** Rejoue les [scénarios](references/test-matrix.md) utiles en image fixe et en mouvement. Enregistre état, versions, configuration, preuves et repli. Relève les coûts dans un Player identifié pour toute conclusion de performance. La [procédure de laboratoire](references/lighting-laboratory.md) précise les preuves et les fixtures.

## Invariants

- Pour la matière, les états reçus et la séparation du studio, appliquer le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).
- Le disque, la source, ses ombres et ses reflets partagent la géométrie source–surface–observateur. La transmission du feuillage consomme la lumière incidente. Réserve l’émission aux sources justifiées.
- Conserve une horloge et une autorité météo. Une qualité graphique ou un réglage caméra agit sur le rendu. Un changement de profil préserve le monde et sa révision.
- Identifie les données précalculées, les estimations et les replis. Qualifie l’option sur le package et l’API réels. Prévois une voie de rastérisation et laisse les modes DXR et path tracing optionnels.
