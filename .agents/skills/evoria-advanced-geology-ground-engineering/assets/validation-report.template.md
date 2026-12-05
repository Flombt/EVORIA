# Rapport de production et de validation GEO

Utiliser ce gabarit si un rapport est demandé. Renseigner les rubriques liées à la phase de production et aux contrôles exécutés.

## Identification

Renseigner GEO et variante, fiche utilisée, demande, matière parent, profil de carte et source de chaque valeur mesurée ou artistique. Inscrire date, version Blender, version Unity, package HDRP effectivement résolu, scène/révision, API et machine.

## Livraison et provenance

Relier les ressources réellement contrôlées. Indiquer le `.blend` et, pour les étapes Unity demandées, l’export, la ressource importée, son GUID et le résultat de réimport. Relier les [preuves de provenance](../references/sources.md) au [manifeste](asset-manifest.template.json), avec droit d’usage, droits de redistribution, échelle et type de média.

## Observations et résultats

| ID RG | Entrées et fournisseur | Scène et étapes | Attendu | Résultat et statut | Preuve |
|---|---|---|---|---|---|
| À renseigner | Asset, test réel ou injecté | Caméra, lumière, version, action | Cible mesurable | Réussi, Échec, Bloqué ou À exécuter | Capture, rapport ou mesure |

Indiquer les vues et diagnostics utilisés. Relier les captures si le rapport les prévoit. Relever taille, matériaux, points d’appui, preuves de continuité, état humide et absence d’objets de studio dans l’export. Appliquer les [scénarios](../references/validation/scenarios.md) pertinents.

## Mesures

Relever test et baseline sur la même durée et les mêmes réglages. Inscrire CPU/GPU, p50/p95 du temps de trame, mémoire textures/meshes, triangles, colliders, draws/SetPass, ombres et couches si le cas les demande. Indiquer machine, qualité, résolution interne, API et trajet. [Protocole](../references/unity/performance.md)

## Décision

Documenter défauts restants, données à vérifier, tests bloqués, correction et retest observé. Faire évoluer le statut en fonction des résultats et joindre le rapport dans le catalogue.
