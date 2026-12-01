# Contrôles du catalogue et des gabarits

Depuis la racine EVORIA, utiliser Python 3.10+ avec bibliothèque standard. Le premier fichier d’entrée de production est le README ciblé.

```powershell
python -X utf8 .agents/skills/evoria-advanced-waterways-engineering/scripts/waterway_catalog.py find "ruisseau" "pente"
python -X utf8 .agents/skills/evoria-advanced-waterways-engineering/scripts/waterway_catalog.py show WAT-047
python -X utf8 .agents/skills/evoria-advanced-waterways-engineering/scripts/waterway_catalog.py validate
```

Le contrôle couvre la correspondance avec l’annexe, les métadonnées YAML simples des fiches, les catégories et fichiers, les scénarios, les dix taxons aquatiques, l’héritage du standard WAT V2 et les liens locaux. Pour actualiser l’index lisible après mise à jour des données, exécuter `index --write`. Après avoir changé la structure ou les métadonnées du skill, exécuter aussi le validateur officiel de `skill-creator`.

## Profils et ports de pose

```powershell
$skill = ".agents/skills/evoria-advanced-waterways-engineering"
$profile = "$skill/assets/module-profile-template.json"
python -X utf8 "$skill/scripts/waterway_catalog.py" profile $profile
python -X utf8 "$skill/scripts/waterway_catalog.py" connect $profile $profile --second-offset 0 -0.12 6
```

Le second appel compare la sortie du WAT-014 illustratif à l’entrée d’une seconde copie translatée. Le contrôle utilise les normales opposées, la cohérence des tangentes nominales, des niveaux, de la section, de la largeur et des débits signés selon les tolérances de classe. Deux axes réversibles peuvent partager une orientation de référence inversée. Les arguments de pose parlent en mètres et en degrés de yaw autour de Y. Pour reproduire un refus, passer un décalage d’entrée hors cote, par exemple `--second-offset 0 -0.02 6`. Le script retourne un code d’erreur pour les cas rejetés.

Le [schéma JSON](../../assets/module-profile.schema.json) et le [contrat des ports](../modular/ports-and-profiles.md) complètent ces tests physiques. Les exemples livrés dans le skill sont v2. Le script accepte les anciens profils v1 compatibles avec le schéma historique. Si le profil se trouve dans le fichier, lire la propriété Blender `evoria_wat_profile_json` et employer un fichier temporaire pour le test en ligne de commande. L’essai de ports ne remplace pas l’examen de la forme complète des sections, du champ de vitesse, du terrain, des matériaux et du raccord en scène réelle. [Validation T17 à T32](scenarios.md#t17)

## Chute, bassin et lit humide

Le [profil WAT-047](../../assets/examples/WAT-047-low-fall.json) représente une chute illustrative de 0,50 m, avec un domaine d’impact distinct du port bas. Le [profil WAT-062](../../assets/examples/WAT-062-plunge-pool.json) localise le même impact dans son repère et déclare un stockage et un exutoire. La couture du port est après la chute. Une surface unique par zone active évite le recouvrement.

```powershell
$fall = "$skill/assets/examples/WAT-047-low-fall.json"
$pool = "$skill/assets/examples/WAT-062-plunge-pool.json"
python -X utf8 "$skill/scripts/waterway_catalog.py" connect $profile $fall --second-offset 0 -0.12 6
python -X utf8 "$skill/scripts/waterway_catalog.py" connect $fall $pool --second-offset 0 -0.50 1.20
python -X utf8 "$skill/scripts/waterway_catalog.py" profile "$skill/assets/examples/WAT-088-wet-bed-state.json"
```

Une fois ces valeurs placées dans le même repère, comparer aussi l’impact et la zone de recouvrement en coupe et à vitesse réelle. Dans le repère local de la chute, les centres concordent à (0, −0,50, 0,72) m. La paire aval est un contrôleur de section après le pied, et les temps de chute, effet du jet, stockage et calculs de turbulence demandent encore la scène animée. Le [profil WAT-088](../../assets/examples/WAT-088-wet-bed-state.json) conserve un lit porteur et applique une courbe d’humidité sur 120 s illustratifs (frames 1–3 601 à 30 i/s). L’état attendu `Dry` s’inscrit dans le profil.
