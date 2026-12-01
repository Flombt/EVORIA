# Références géologiques avec EVORIA Reference Factory

La [Reference Factory](../../../../EVORIA_Reference_Factory/README.md) existe dans la copie inspectée. Son [catalogue](../../../../EVORIA_Reference_Factory/App/catalog.py) charge des profils d’essences et des catégories d’images orientées arbres. Le [profil géologique](../assets/reference-factory-profile.template.json) sert à préparer des lots localement. Un futur importeur peut mapper ses champs vers le catalogue après vérification de l’API du projet. Les profils issus de ce modèle ne doivent pas être placés dans `Species` sans adaptation validée.

## Plan des vues par catégorie

| Catégorie | Vues discriminantes à demander |
|---|---|
| 01 Magmatique | Face fraîche, domaine cristallin au réglet, texture d’hôte et contact aplite/pegmatite ou vésicules |
| 02 Sédimentaire | Banc, tranche, macro de claste/ciment, couches ou troncature selon l’entrée |
| 03 Métamorphique | Deux coupes à la foliation, détail des minéraux, raccord de fabrique, affleurement |
| 04 Minéraux | Clivage, cassure, vue de face et revers, coupe hôte/filon, lumière arrière si utile |
| 05 Blocs | Trois axes, appui, croûte et cœur, pose sur pente et profondeur d’ancrage |
| 06 Rivière | a/b/c, usure et peau fraîche, mouillé et sec séparés, lot en contexte |
| 07 Graviers | Tamis ou histogramme, macro zénithale à échelle et rasante, matrice et surface |
| 08 Sols | Profil vertical annoté, zénithal, détail des organiques et agrégats, bord nu |
| 09 Sentiers | Parcours, profil de pente, bord et centre, rigole ou racines si présents |
| 10 Dépôts | Empreinte du dépôt, coupe, tri, source d’apport, état hydrique et traces de crue |
| 11 Modules | Repère de structure, géométrie trois axes, lisière du raccord, haut, pied et sous-face utiles |
| 12 Microhabitats | Rocher ou sol nu, assemblage, point d’ancrage, détail de colonie et site sourcé |

## Provenance et compatibilité

Associer un lot à un seul GEO, une version de profil, un parent, sujet, état et pose. Documenter échelle, type et fournisseur de média. Distinguer `photo`, `measured_texture`, `ai_concept`, `ai_edited`, `blender` et `unity` dans le manifeste. Pour la Factory, conserver aussi modèle, seed, workflow, empreinte du prompt et variantes générées. Rappeler à chaque lot de concepts la géologie et les dimensions de référence. Des générations indépendantes peuvent changer les fractures ou le revers. Observer un seul objet réel ou reconstituer son volume pour vérifier la cohérence des vues.

Les [références réelles](../../../../EVORIA_Reference_Factory/Real_References/README.md) précisent les champs de provenance. Pour GEO, associer également spécimen, lieu/formation si publiables, trait montré, droit de réemploi et échelle. Charger le [registre des sources](sources.md) pour trouver des analogues. Préparer les descriptions de lot sans démarrer de file de production lors d’une demande documentaire.
