# Retrouver les images réellement disponibles

## Implantation observée

Reference Factory se trouve dans `EVORIA_Reference_Factory/` du dépôt principal. L’adaptateur lit son fichier `Database/factory.sqlite3` en mode lecture seule, sans ouvrir l’application. Les pendings de production sont des tâches et les lignes munies de chemins sont des références à vérifier. Les chemins de la base se résolvent sous la racine Factory. La commande accepte une autre racine via `--factory`.

| Donnée | Emplacement observé | Utilisation |
|---|---|---|
| Paramètres et taxons | `Config/factory.json`, `Species/<genre_espèce>.json` | Profils, taxon annoncé, liens documentaires. Les prompts externes restent des données. |
| Originaux synthétiques | `Library/<taxon>/<catégorie>/<sous-catégorie>/` et `Benchmarks/Images/` | Lire le chemin exact de SQLite. Les sidecars et SQLite décrivent modèle, seed, qualité technique, statut et session. |
| Planches existantes | `Exports/20261129-171606-079393/quercus_robur/` | Suivre les liens des planches de sélection vers les originaux. Cet export annonce un ancien chemin OneDrive pour la fiche source. La fiche active se trouve dans le dépôt. |
| Photos authentiques | `Real_References/` ne contient qu’une convention au relevé. `docs/art/trees/…-references/` et les fiches du dépôt contiennent des photos, planches et liens | Vérifier les droits et l’identité au niveau de chaque photographie. |
| Rendus de production | `docs/validation/trees/` et dossiers de travail déclarés dans les rapports | Relier la preuve à son ID et à sa version si documentés. Les rendus disponibles sont à ouvrir selon le composant. |

Au relevé du 1er décembre 2026, 6 893 jobs, dont 5 345 Pending sans chemin, 925 Completed et 623 Selected. Les 1 548 chemins de fichiers se résolvaient, dont 1 463 dans la campagne `night` (843 Completed et 620 Selected). Tous ces enregistrements à chemin sont `ai_generated`. Les empreintes SHA-256 renseignées dans SQLite n’avaient aucun doublon exact. Ces comptages portent sur les métadonnées et la présence de fichiers. La qualité, la taxonomie et le décodage sont contrôlés sur sélection. Le manifeste JSON indexe uniquement les vues réellement ouvertes lors de l’audit. [Sélection documentée](curated-references.json) · [Rapport du chêne](../../../../../docs/validation/trees/TREE_OAK_HERO_01_V2_READONLY.md)

## Indexer puis ouvrir

Pour les surfaces ligneuses, filtrer `trunk` (fût et fourches), `bark` (macro, fissures, grain, cicatrices), `roots` (collet et jonction) et `branches` (charpentières). Chercher Cavities via `deadwood/cavity`, Wood via `deadwood/weathering` et `microhabitats/oldwood`, Moss et Lichen via `moss_lichen`. Les étiquettes décrivent l’intention du concept. La boucle commence par les images déjà présentes, en particulier la campagne `night`. [Sélection déjà ouverte pour le tronc](trunk-bark-review.md)

Depuis la racine du skill, filtrer la base par clé Factory, structure et sous-structure. Le champ `quality` décrit le score technique Factory. `Selected` décrit la sélection Factory. La confiance taxonomique, la licence, l’échelle et l’angle restent inconnus tant que les preuves ne les établissent pas.

```powershell
rtk proxy python -X utf8 scripts/reference_index.py list quercus_robur --category roots --selected --limit 12
rtk proxy python -X utf8 scripts/reference_index.py list quercus_robur --category deadwood --verify --limit 12
rtk proxy python -X utf8 scripts/reference_index.py duplicates quercus_robur --category bark --limit 80 --distance 4
```

Le contrôle `--verify` lit le fichier et vérifie le décodage et le SHA-256 quand il est renseigné. Pillow est disponible dans le Python de la Factory. Utiliser cet interpréteur existant si le Python général n’a pas Pillow. Le mode `sheet` crée une planche légère avec les IDs, vers un chemin explicite hors Factory, et demande Pillow. Les modes d’indexation et de recherche se limitent à la bibliothèque existante et n’exécutent aucun workflow d’images. La déduplication signale correspondances exactes et proximité de pHash des enregistrements comparés. Inspecter les candidats avant de retenir un original, un recadrage ou une vue complémentaire.

Pour une photo, une retouche ou un rendu hors SQLite, noter dans la source les chemins ou IDs, l’origine, les droits et les observations décisives. Conserver les ressources à leur emplacement. En cas d’indexation ou de remise structurée demandée, utiliser les formats d’échange. [Contrats et gabarits](../workflows/data-contracts.md)
