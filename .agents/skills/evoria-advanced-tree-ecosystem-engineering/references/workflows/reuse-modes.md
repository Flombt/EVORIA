# Auditer, conserver et corriger un seul arbre

## Modes

| Mode | Déclencheur | Sortie attendue |
|---|---|---|
| AUDIT | État, écart ou statut demandé, source déjà présente | Inventaire, vues si autorisées, références ouvertes et décisions motivées par composant. Lecture seule sur les entrées. |
| REPAIR | Défaut reproduit et correction autorisée | Copie de travail, patch local, même caméra, même état, diff de paramètres et résultats, possibilité de revenir au fichier de référence. |
| CREATE | Absence identifiée et production de l’ID demandée | Un individu éditable dérivé des preuves du taxon. Une référence candidate demande son approbation. Vérifier l’ID et la destination avant toute création. |
| VARIANT | Changer âge, stade, station ou état avec besoin démontré | Profil dérivé, identifiant distinct selon le registre, liens vers composants source compatibles et preuves des différences. |
| OPTIMIZE | Coût mesuré ou transition de LOD à corriger | Baseline, objectif par passe, une modification ciblée, vues et mesures avant/après, retest de silhouette, ombres et vent. |

## Boucle d’audit

1. Repère la racine Unity effectivement demandée et le fichier précis du modèle. Enregistre ID, révision, source, dépendances, provenance, empreinte et GUID d’export. Un fichier Git LFS pointeur, un cache, un FBX historique ou un builder de prefab ne prouvent pas la présence d’une source Blender éditable. Indique les fichiers concrets manquants.
2. Dans Blender, vérifie scènes, unités, collections, état d’édition, instances, courbes/sources de construction, modifiers, node groups, liens et caches. Vérifie pour chaque image si elle est empaquetée ou externe et accessible. Rejoue l’ouverture sur une copie si les réglages ou chemins fragiles l’exigent. Désactive l’auto-exécution avant d’ouvrir. Lis le code d’un générateur et sa destination avant de l’utiliser.
3. Mets le modèle à l’échelle et isole silhouette nue, collet, axes, feuillage, racines et modules. Compare avec les photos et guides de la fiche. Enregistre la pose réelle et la distance. Un cadrage non calibré sert à comparer des traits et des proportions générales, sans calcul de déformation à partir d’une superposition.
4. Classe chaque composant, y compris les détails qui pourraient passer dans une autre mission. Décris défaut, preuve, impact, ordre de correction et critère de retest dans [le relevé](../../assets/templates/reuse-decision.json). Après une correction autorisée, vérifier les parties voisines et l’import. Voir le [dossier de revue](review-handoff.md).

| Décision | Critère et action |
|---|---|
| KEEP | Élément identifié et contrôlé pour l’usage en question. Conserver source, retouches et réglages avec leur version. |
| ADAPT | Bonne base et problème local reproductible. Retoucher par couche ou isoler la zone concernée, puis comparer. |
| REBUILD | Écart concret de structure, format ou topologie que la réparation locale ne résout pas. Limiter la reconstruction au composant défectueux. |
| MISSING | Élément attendu absent de la source vérifiée ou d’un emplacement déclaré. Désigner la livraison manquante. |
| BLOCKED | Référence, fichier, dépendance ou capacité de contrôle indisponible. Consigner ce qui manque avant de décider. |

Les champs de validation du registre décrivent un état de production. Une décision KEEP concerne le contrôle indiqué. Partage les scripts, ateliers, techniques de bake et matériaux compatibles. Conserve les contraintes du taxon pour feuilles, racines, branches, écorce et organes reproducteurs. Les opérateurs procéduraux acceptent profil/seed versionnés et destination explicite. Maintiens les retouches manuelles accessibles par collection ou méthode documentée. [Audit du chêne](../../../../../docs/validation/trees/TREE_OAK_HERO_01_V2_READONLY.md)
