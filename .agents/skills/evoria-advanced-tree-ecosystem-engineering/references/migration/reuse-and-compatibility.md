# Migration V2 et compatibilité

| Partie existante | Décision V2 |
|---|---|
| Nom du skill, chemins des références et métadonnées UI | Conserver le nom repo, les liens des compétences associées et les documents existants. `SKILL.md` porte désormais le routage catalogue puis preuve et mode. |
| Atlas dendrologique et validateur d’origine | Conserver l’[atlas exploratoire de 68 taxons](../../assets/atlas/tree-species.json) et son export. Les fiches de production couvrent les 18 références historiques et les trois propositions alpines. Les variantes déjà au registre ont un alias de recherche. |
| Anatomie, enracinement, écorce, feuilles, climat, faune et guides Unity | Ouvrir les références existantes par décision. V2 relie la fiche individuelle à la sélection visuelle et au parcours de vérification. [Index technique](../routing.md) |
| Modèles, licences, images et bakes déjà produits | Inventorier et conserver dans leurs dossiers. Enrichir les liaisons et relever chemins, copies, versions et confirmations explicites. [Inventaire](inventory.md) |
| PBR, plateau blanc et export | Appliquer les standards communs déjà présents. Le profil arbre fournit traits intrinsèques et réponse locale. La lumière prend en charge les sources et le transport. |
| Ordre court V1 et demandes de production anciennes | Remplacer le point d’entrée pour établir d’abord l’état réel et les composants à conserver. Les priorités d’origine restent dans leurs sources et leur historique Git. |
| Références HDRP 17.6 et disponibilité des fichiers de laboratoire | Documenter l’écart d’éditeur et de packages. Conserver les preuves héritées avec leur configuration et qualifier les options sur la version réellement ouverte. |

## Configuration vérifiée le 1er décembre 2026

Le dépôt principal déclare Unity `6000.2.13f1`. Le manifest demande HDRP `17.6.0`, tandis que lock et cache indiquent `17.2.0` pour HDRP et ses bibliothèques de rendu. Le checkout imbriqué déclare Unity `6000.6.2f1` et résout HDRP `17.6.0`. La scène technique et plusieurs rapports d’arbres documentent des essais historiques sous 17.6. Vérifier Packages, Graphics/Quality, HDRP Asset, Frame Settings, Volume, matériau et API avant de promettre une passe. [Matrice lumière](../../../evoria-advanced-lighting-engineering/references/compatibility.md)

Blender 5.2.1 LTS a ouvert la source du chêne avec les scripts intégrés désactivés. Les API `bpy.data`, `bpy.path.abspath` et l’accès aux collections et images empaquetées ont servi au relevé. Les versions et extensions effectivement prises en charge pour une production se vérifient dans le Blender qui ouvre le fichier, avec catalogue des nodes, librairies, caches et exporteur choisi. Avec HLSL ou Shader Graph, examiner motion vectors, shadow caster et import au package résolu. [Audit du chêne](../../../../../docs/validation/trees/TREE_OAK_HERO_01_V2_READONLY.md)

L’inventaire et les deux nouveaux scripts ont été exécutés avec Python 3.14.7. Le décodage et les planches ont été contrôlés avec Python 3.13.18 et Pillow 13.0.0 de la Factory. CPU, GPU et budget suivent le [protocole de revue](../workflows/review-handoff.md).
