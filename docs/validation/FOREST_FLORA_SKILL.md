# Validation du skill de flore forestière

**29 novembre 2026 · EVORIA · `evoria-advanced-forest-flora-engineering`**

Le skill est installé dans `D:/EVORIA/.agents/skills/evoria-advanced-forest-flora-engineering/`. `D:/EVORIA` est le dépôt Git principal qui contient les skills existants, la Fondation Unity et la Reference Factory. Le dossier `C:/Users/mauba/OneDrive/Desktop/EVORIA` associé au chat était vide. Codex a trouvé le skill avec une portée `repo` active depuis `D:/EVORIA`. [Skill](../../.agents/skills/evoria-advanced-forest-flora-engineering/SKILL.md) · [Chargement local dans Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

## Inventaire livré

| Ressources | Contenu |
|---|---|
| Entrée et métadonnées | `SKILL.md` route les demandes et `agents/openai.yaml` donne le libellé Codex |
| Catalogue | `references/source-catalog.md` conserve l’annexe, `references/catalog-index.json` indexe les 152 entrées et `references/catalog-index.md` explique la recherche et liste les 25 priorités |
| Fiches | 152 fichiers sous `references/species/`, avec clés, caractères, écologie, construction, LOD, animations, placement et provenance. L’index indique chaque chemin |
| Botanique et construction | `anatomy-phenology.md`, `botanical-evidence.md`, `vascular-modeling.md`, `microhabitat-modeling.md`, `blender-pipeline.md`, `materials.md` |
| Milieux, interfaces et livraison | `placement.md`, `environment-response.md`, `project-integration.md`, `unity-delivery.md`, `performance.md` |
| Contrôles | `validation.md`, `laboratory-scenarios.md` et ses 37 protocoles, dont la parcelle 30 × 30 m |
| Schémas et modèles | `assets/species-profile.schema.json`, `assets/asset-manifest.schema.json`, profil Dryopteris, manifeste de départ, planche de références et rapport de revue |
| Outils | `scripts/flora_catalog.py` recherche, contrôle de l’index et des liens, lint sémantique. `scripts/audit_blender.py` inspection métrique et contrôle des meshes évalués à l’export |
| Navigation EVORIA | Une entrée dans le [guide du dépôt](../../AGENTS.md) et une ligne de compétence et de sélection dans le [catalogue général](../SKILLS_INDEX.md) |

L’étiquetage et les règles sont locaux au dépôt. Les artefacts documentaires restent dans la copie de travail Git.

## Couverture botanique

| Groupe | Fiches |
|---|---:|
| Fougères et prêles | 14 |
| Fleurs et herbacées de sous-bois | 22 |
| Herbes, graminées et laîches forestières | 12 |
| Arbustes et petits ligneux | 16 |
| Plantes grimpantes et rampantes | 8 |
| Fleurs de clairières et lisières | 16 |
| Berges, sources et zones humides | 22 |
| Plantes aquatiques flottantes et immergées | 10 |
| Rochers, sommet et sols peu profonds | 10 |
| Mousses et hépatiques | 12 |
| Compléments du microécosystème, dont 6 champignons et 4 lichens | 10 |
| **Total** | **152** |

Chaque fiche renvoie à une source par taxon ou agrégat. 150 fiches ont plusieurs liens et l’index en recense 321 distincts. Info Flora et la Flora Helvetica 2018 fournissent les portraits des 130 entrées vasculaires. Les rapprochements exacts dans GBIF couvrent 150 noms, avec les deux agrégats maintenus sous leur libellé d’origine. La British and Irish Bryological Society documente les 12 bryophytes et hépatiques. La British Lichen Society, le CBN de Brest, les herbiers et les études mycologiques complètent les fiches concernées. Les liens et la portée de chaque document sont indiqués dans les fiches. [Méthode et références](../../.agents/skills/evoria-advanced-forest-flora-engineering/references/botanical-evidence.md) · [Specimens GBIF et API de nomenclature](https://techdocs.gbif.org/en/openapi/v1/species)

L’index porte **130 dossiers documentés** et **22 à préciser**. Les caractères sourcés restent disponibles dans les deux états. Les 22 dossiers signalent notamment des complexes, des noms de rang différent, une ambiguïté de provenance ou un témoin à confirmer. La vigne sauvage garde son rang d’origine, le rhytidiadelphe garde l’alias historique. Les deux agrégats restent au niveau de groupe. Les chiffres d’altitude, de profondeur ou de période publiés sont régionaux. Les cotes et tolérances manquantes restent ouvertes. Les traits d’art et les prescriptions de placement sont indiqués dans des sections dédiées. [Index et priorités](../../.agents/skills/evoria-advanced-forest-flora-engineering/references/catalog-index.md)

## Contrôles exécutés

### Structure et découverte

- `quick_validate.py` de skill-creator et lecture du front matter et des métadonnées UI en UTF-8. Format, nom, longueur de la description et disponibilité de l’invocation implicite vérifiés.
- `skills/list` par le serveur d’applications local de Codex CLI 0.166.0 avec rescan depuis les deux chemins. Le skill est détecté et activé dans `D:/EVORIA`.
- Essai indépendant de lecture du bassin avec `Nymphaea alba` et `Nuphar lutea`, puis mousse de courant `Fontinalis antipyretica`. L’audit d’une feuille de hêtre a routé vers le skill arbres et son guide de transmission. L’essai a conduit à corriger les clôtures Markdown, la recherche « nénuphars » et le lien sur les valeurs de Landolt. L’activation par description a été revue avec les scénarios d’usage, la découverte par le serveur et l’invocation explicite dans l’essai indépendant. [Format Agent Skills](https://agentskills.io/specification)

### Catalogue et données

- Comparaison du texte intégral archivé avec l’annexe jointe. 152 fiches et 11 catégories, ordre, 25 priorités, noms français et taxons source, unicité et rangs contrôlés. Chemins et ancres relatifs vérifiés.
- Huit cas de recherche, comprenant fougère mâle, laîche espacée, nénuphars, fontinale, ronce et l’alias `Rhytidiadelphus triquetrus`. Les cas feuille de hêtre et jardinage ne renvoient aucune fiche. Un identifiant dupliqué et une provenance de caractère inconnue ont été rejetés.
- Schémas JSON 2020-12 et modèles relus avec `Test-Json` dans PowerShell. Les deux modèles sont conformes et une clé invalide est rejetée dans chaque schéma. Le linter sémantique accepte les deux modèles de départ.

### Géométrie Blender

- `audit_blender.py --self-test` exécuté sous Blender 5.2.1 LTS. Le depsgraph a accepté une sonde de 0,5 m avec UV et couleur de sommet, puis signalé une hauteur hors tolérance et un attribut absent. La sonde était en mémoire.

## Décisions d’intégration et validations futures

Le disque de travail indique Unity 6000.2.13f1 avec HDRP/Core/Shader Graph/VFX Graph 17.2.0 dans le verrou et le cache. Le manifest demande 17.6.0 et le README indique Unity 6000.6.2f1. Les deux éditeurs sont installés. Le guide conserve les deux constats et demande une vérification dans la copie de production avant tout import. Les scripts d’arbres existants donnent des exemples de vent et d’humidité locaux. Le branchement de champs communs de météo et d’hydrologie reste à vérifier dans le projet de production. La Reference Factory actuelle contient des profils d’arbres. Son guide de flore décrit un passage par lots isolés et une provenance traçable pour les photographies et pour les concepts IA. [Contrats d’intégration](../../.agents/skills/evoria-advanced-forest-flora-engineering/references/project-integration.md)

La scène `VegetationLaboratory`, les captures HDRP, les tests en Play Mode et les mesures CPU/GPU/VRAM attendent la production des premiers assets. Les seuils de débit, de profondeur, de lumière ou de placement restent à calibrer pour la région et la scène. Les sources photographiques sont référencées par liens et plan d’observation. Les images retenues en production demanderont un contrôle de droits par fichier.

## Utiliser le skill

Ouvrir le dépôt `D:/EVORIA` dans Codex et invoquer `$evoria-advanced-forest-flora-engineering`. Pour parcourir le catalogue en local, lancer ces commandes depuis le dépôt.

```powershell
rtk proxy python .agents/skills/evoria-advanced-forest-flora-engineering/scripts/flora_catalog.py find "Fougère mâle"
rtk proxy python .agents/skills/evoria-advanced-forest-flora-engineering/scripts/flora_catalog.py validate
```

Exemple de tâche « Utilise `$evoria-advanced-forest-flora-engineering` pour préparer la fougère mâle. Propose d’abord la planche de référence, le blockout Blender d’une couronne adulte et les contrôles du dessous des frondes aux cas FL-01 et FL-02. »
