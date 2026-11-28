# Rendu Ultra de The First Valley

- **Date** 29 novembre 2026.
- **Responsable** Codex, rendu HDRP de la vallée.
- **État** À intégrer.
- **Branche ou pull request** `codex/unity-first-valley`, [pull request #3](https://github.com/Flombt/EVORIA/pull/3).
- **Périmètre** Outillage d’assemblage et de rendu de The First Valley, profil de la vallée, bassin, soleil et documentation de validation.

## Vérifications au départ

- La scène d’exploration de la Fondation et les réglages de qualité existants servent de référence. L’intégration Unity de la vallée en revue fournit le HDRI, les matériaux et le bassin.
- Les pull requests ouvertes ont été relues. Le chantier de rendu s’ajoute à la branche d’intégration Unity de la vallée.

## Avancement et décisions

- Ajout d’un réglage Ultra à la génération de L_FirstValley et d’une commande pour l’appliquer à une vallée déjà créée.
- Le bassin reçoit une sonde de réflexion planaire et un matériau HDRP avec réfraction peu profonde. Le soleil reçoit des ombres à quatre cascades, des ombres de contact et un flare sensible à l’occlusion, avec un bloom léger.
- Les réglages et les vues de contrôle sont documentés dans le [pipeline graphique](../GRAPHICS_PIPELINE.md#premier-réglage-ultra-de-la-vallée).

## Vérifications et suite

- Vérification de la syntaxe des scripts C#, des références côté Unity 6.6 et des métadonnées.
- Unity `6000.6.2f1` était absent de ce Mac. Exécuter la génération, contrôler le bassin et le soleil en mouvement et mesurer le coût GPU sous DirectX 12 et Metal.
