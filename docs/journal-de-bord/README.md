# Journal de bord d'EVORIA

Ce dossier permet aux deux équipes de voir qui travaille sur quoi et de retrouver les décisions, essais et erreurs. Au début d’une intervention, relire les fichiers et les fiches sur `main` et les branches en revue avant de publier son périmètre. [Consignes du dépôt](../../AGENTS.md)

## Une fiche par tâche

Créer un fichier daté avec un nom distinct, par exemple `AAAA-MM-JJ-sujet-contributeur.md`. Mettre à jour la même fiche au fil des sessions. Le responsable est la personne référente ou un nom d'agent permettant de distinguer les sessions.

| État | Signification |
| --- | --- |
| En cours | La fiche publiée indique le périmètre occupé et la branche de travail. |
| Bloqué | Le périmètre reste occupé. La fiche décrit le blocage et la suite attendue. |
| À intégrer | Les modifications sont prêtes ou en revue. Le périmètre reste occupé. |
| Terminé | Le résultat est intégré ou consigné dans le journal. Le périmètre est disponible. |
| Libéré | La tâche est interrompue et le périmètre est disponible. |

Le graphisme et le scénario peuvent avancer en parallèle sur des chemins distincts. Si les deux travaux demandent une modification de la même scène Unity, réserver la scène à une seule tâche et noter le besoin d'intégration dans l'autre fiche.

## Modèle de fiche

```markdown
# Titre de la tâche

- **Début** AAAA-MM-JJ
- **Responsable**
- **État** En cours
- **Branche ou pull request**
- **Objectif**
- **Périmètre** Chemins et dépendances partagées à modifier.

## Avancement et décisions

- Changements réalisés, décisions prises et révision de référence.

## Vérifications

- Ce qui fonctionne, avec la commande ou les étapes et la plateforme.
- Ce qui échoue, avec le résultat obtenu, l'erreur pertinente et le contexte.
- Ce qui reste à tester, notamment sur macOS ou Windows si la tâche les concerne.

## Suite

- Blocage éventuel, prochaine action et responsable du relais.
```
