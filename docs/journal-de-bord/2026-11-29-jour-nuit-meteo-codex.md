# Cycle jour-nuit et météo de The First Valley

- **Date** 29 novembre 2026.
- **Responsable** Codex, environnement runtime et intégration Unity.
- **État** À intégrer.
- **Branche ou pull request** `codex/unity-first-valley`, [pull request #3](https://github.com/Flombt/EVORIA/pull/3).
- **Périmètre** La scène de vallée générée, son état environnemental, les effets de pluie, l’eau, les ambiances et leur documentation.

## Vérifications au départ

- Les pull requests ouvertes et la référence HDRP ont été relues. La vallée dispose d’un ciel HDRI fixe, d’un soleil, d’un bassin et d’ambiances sur sa branche d’intégration.
- La demande ajoute un cycle dynamique à la scène de vallée. Les réglages de référence en lumière fixe restent utilisables pour les comparaisons graphiques.

## Avancement et décisions

- Ajout d’une horloge configurable, d’un soleil et d’une lune mobiles, d’une exposition liée à l’heure et d’une météo progressive entre temps clair, couvert, pluie et éclaircie.
- La phase météo commande les nuages, la brume, la dérive des gouttes, le vent sonore, les ondulations de l’eau et l’humidification puis le séchage des rochers proches du bassin.
- La [boucle de pluie du pack audio](https://github.com/Flombt/EVORIA/pull/4) a été reprise avec sa notice et ses métadonnées. Le module Particle System livré par Unity permet de créer les gouttes dans la scène.

## Vérifications et suite

- La syntaxe C#, les références HDRP, la continuité du cycle et la correspondance de la boucle de pluie avec l’original ont été vérifiées hors moteur.
- L’éditeur Unity `6000.6.2f1` était absent de ce Mac. Tester la génération, les transitions et le coût du rendu dans les Players Windows et macOS selon le [protocole de la vallée](../../docs/GRAPHICS_PIPELINE.md#cycle-jour-nuit-et-météo).
