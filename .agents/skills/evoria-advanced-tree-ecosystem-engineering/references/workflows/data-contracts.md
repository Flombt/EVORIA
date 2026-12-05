# Contrats d’échange et preuves de production

Ces formats servent aux échanges structurés, aux audits et aux remises demandés. En `MODEL_ONLY`, intégrer les données utiles au `.blend` suivant le [standard Model First](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). Le [registre Unity](../../../../../docs/art/trees/catalog.json) garde les IDs et statuts publiés. Le profil existant exprime les mesures et décisions propres à une révision. `null` signifie « à renseigner » ou « pas de preuve disponible ». Documenter « sans objet » lorsque l’application le permet. Enregistrer toute mesure avec unité et protocole. Les chemins des gabarits se résolvent depuis le dossier de mission ou par la racine explicitement nommée. Les profils de catalogue emploient des chemins depuis la racine EVORIA. Pour un manifeste rempli, lancer `rtk proxy python scripts/tree_catalog.py check-manifest <fichier.json> --root <racine>` depuis le skill. Le contrôle vérifie la présence, la taille et l’empreinte des fichiers et le GUID des imports enregistrés. [Exemple d’audit du chêne](../migration/oak-asset-manifest.json)

| Gabarit | Champs utiles et conditions |
|---|---|
| [species-profile](../../assets/templates/species-profile.json) | ID, taxon, famille, origines des dimensions, statut et cas à qualifier. Les [profils livrés](../catalog-index.md) gardent les exigences artistiques et les chemins connus. |
| [reference-record](../../assets/templates/reference-record.json) | ID, chemin ou source, type `photo`, `ai_generated`, `ai_edited`, `blender`, `unity` ou `contact_sheet`, taxon et confiance. Auteur, licence, URL, dimensions, hashes, date, sélection, échelle et angle selon la preuve. |
| [reference-selection](../../assets/templates/reference-selection.json) | Mission, actif de référence, ID de chaque image ouverte, structure, observation, confiance, décision et statut. Relier la preuve comparative à la version. |
| [asset-manifest](../../assets/templates/asset-manifest.json) | Identité, révision, source, versions, fichiers poids/SHA/GUID, dépendances, réglages, collections, scripts, clones, effets d’export et droits. |
| [reuse-decision](../../assets/templates/reuse-decision.json) | Niveau pièce, décision KEEP, ADAPT, REBUILD, MISSING ou BLOCKED, observation, ID de preuve, action autorisée et test comparatif. |
| [render-review](../../assets/templates/render-review.json) | Asset/révision, source de lumière, caméra, échelle, exposition, colorimétrie, moteur, preuves A/B et attribution. |
| [placement-profile](../../assets/templates/placement-profile.json) | Version, GUID, mode d’admission, variantes approuvées, géométrie mesurée, emprise et contraintes. En absence de preuve ou de compatibilité, l’actif ne peut servir à la sélection. |
| [validation-report](../../assets/templates/validation-report.json) | Déclencheur, versions et matrice T, preuve et attendu, résultat mesuré, défauts et décision de retest. `PASS` et `FAIL` requièrent une preuve. `BLOCKED` désigne la dépendance indisponible. |
| [handoff](../../assets/templates/handoff.json) | Identité/version, entrée et destination, pièces protégées, tâches autorisées et exclues, preuves, défauts, seuils et prochaine action locale. [Note de reprise](../../assets/templates/HANDOFF.md) |

## Fournisseurs

| Donnée | Producteur → consommateur | Unité, cadence et repli |
|---|---|---|
| Morphologie, collet, géométrie, surfaces, attaches, matériaux | Arbres → HDRP, flore, faune, générateur | Mètres et repère local, révision à chaque changement autorisé. En cas d’empreinte inconnue, vérifier l’asset avant placement. |
| Profil de sol et relief | [Terrain](../../../evoria-terrain-worldbuilding/SKILL.md) et [géologie](../../../evoria-advanced-geology-ground-engineering/SKILL.md) → arbres et placement | Pente en degrés, hauteur m, substrat et humidité selon producteur, même révision de carte. Repli par station à qualifier. |
| Niveau, courant et submersion | [Fluides](../../../evoria-advanced-fluid-engineering/SKILL.md) et [eau des paysages](../../../evoria-water-simulation/SKILL.md) → racines, film, état de rive | m, m/s, fractions documentées, fréquence du producteur, interpolation remise à zéro après saut. Fixture explicite au laboratoire. |
| Heure, saison, astronomie, vent, eau déposée et précipitations | [Atmosphère avancée](../../../evoria-advanced-atmosphere-weather-engineering/SKILL.md) → arbre, fluides, lumière | Instant et révision partagés, m/s, unités de dépôt du contrat météo. Conserver un état neutre documenté si l’entrée manque. |
| Sources, ombres, reflets, transport et calibration | [Éclairage](../../../evoria-advanced-lighting-engineering/SKILL.md) et [HDRP](../../../evoria-hdrp-rendering/SKILL.md) → scène et vues de preuve | Lux pour direct normal, vecteurs et révision du snapshot. Employer les matériaux et passes compatibles, repli documenté. |
| Réglages d’observation | [Caméra](../../../evoria-advanced-first-person-immersion/SKILL.md) → laboratoire et Player | Pose m, rotation, FOV, EV100 si pertinent, instant de rendu. Fixer pour comparer ou signaler une prise non calibrée. |
| Habitat et organismes | [Flore](../../../evoria-advanced-forest-flora-engineering/SKILL.md) et [faune](../../../evoria-wildlife-animation/SKILL.md) → attaches et état local | Tags de support, version et transformation locale avec borne. Omettre l’accessoire non qualifié. |
| Placement et variation | Génération procédurale → instance d’arbre | Seed, coordonnées, ID approuvé, version catalogue et station. Signaler l’absence d’un candidat conforme. |

À la publication d’un état runtime éventuel, identifier validité, unité, temps et révision ensemble. Les contrats et fixtures documentent des propositions quand le service n’existe pas encore. Le laboratoire peut substituer une fixture identifiée et borner les conclusions.
