---
name: evoria-documentation-management
description: >-
  Mettre à jour la documentation, l’index de compétences ou les décisions d’Evoria après un changement, et vérifier que les procédures et preuves restent alignées avec le dépôt.
---

# Documentation vivante d’Evoria

Pour les règles de production graphique, renvoyer au [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md) et rattacher chaque statut aux preuves propres à l’asset.

1. Vérifie le changement dans les sources et ses preuves. Identifie le document propriétaire de chaque information. Le [README](../../../README.md) décrit la vision, le démarrage et l’état. La [feuille de route](../../../docs/ROADMAP.md) porte les jalons et critères. Les décisions structurantes figurent dans le [journal du projet](../../../docs/PROJECT_FOUNDATION.md#journal-des-décisions).
2. Maintiens les méthodes dans leur document technique. Documente frontières et dépendances dans [l’architecture](../../../docs/ARCHITECTURE.md), intentions dans la [direction artistique](../../../docs/ART_DIRECTION.md), profils et protocoles dans le [pipeline graphique](../../../docs/GRAPHICS_PIPELINE.md), provenance dans le [registre](../../../docs/ASSET_REGISTER.md) et résultats mesurés dans [VALIDATION.md](../../../docs/VALIDATION.md).
3. Donne à chaque changement de statut sa preuve. Distingue ce qui est implémenté, ce qui est prévu et ce qui reste à vérifier. Lie la source principale depuis les documents voisins. Vérifie les noms, chemins, ancres et commandes depuis le répertoire prévu.
4. Lors d’un changement de compétence, mets à jour sa description et l’entrée de [l’index](../../../docs/SKILLS_INDEX.md). Vérifie que le scénario visé sélectionne les capacités utiles et teste une demande proche qui relève d’une autre compétence.

## Exemple et validation

Après un essai de rendu d’eau, décris le choix de méthode dans le plan technique et joins au rapport le build, l’API, les captures et les métriques effectivement recueillies. Mets à jour le jalon seulement si son critère a été vérifié. Un lecteur doit pouvoir refaire l’essai et retrouver l’origine des réglages sans versions contradictoires du même résultat.

Associe `evoria-technical-architecture` pour une décision de conception et `evoria-testing-debugging` ou `evoria-performance-engineering` pour qualifier une preuve. [Spécification des Agent Skills](https://agentskills.io/specification)
