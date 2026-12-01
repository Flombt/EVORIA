---
name: evoria-terrain-worldbuilding
description: >-
  Construire ou ajuster le relief, les heightmaps, les surfaces, les pentes, les sentiers et les berges de la vallée Evoria avec Unity Terrain et des maillages locaux.
---

# Relief et parcours naturel

Pour un sol, un affleurement ou un module de terrain livré en .blend, appliquer l’[aperçu Blender commun](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) et le contrôle rasant du profil roches.

Pour les couches de terrain, les modules géologiques et leurs états de surface, appliquer le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Place les grands plans avant de peupler. Prends environ 256 × 256 m comme ordre de grandeur de la future zone explorable. Esquisse les crêtes, les dépressions, la ligne de partage des eaux et le parcours clairière–ruisseau–belvédère. Contrôle les distances et les pentes avec la capsule de caméra et ses réglages réels.
2. Sculpte le macrorelief, puis les vallons et irrégularités de taille intermédiaire. Utilise Unity Terrain pour les reliefs représentables par une hauteur unique et des maillages locaux pour surplombs ou berges qui dépassent cette représentation. Applique une érosion légère seulement après avoir vérifié le profil et les écoulements.
3. Pour une heightmap, explicite dimensions en mètres, amplitude verticale, origine, profondeur de bits et ordre des octets à l’export/import. Vérifie les points repères, la continuité des bords et l’alignement entre rendu et collision. Mesure la résolution des tuiles et les distances de détail sur le parcours avant de densifier.
4. Construis les transitions terre, herbe, roche, boue, gravier et mousse par pente, altitude, exposition et humidité. Décline ces données en masques de végétation et d’exclusion le long des chemins et sous l’eau. Laisse les berges et les ouvertures marquées modifiables à la main.

## Exemple et validation

Bloque une section de ruisseau avec un profil descendant, une rive haute et une rive accessible. Vérifie en marchant que les changements de pente ne bloquent pas le trajet et que l’eau rejoint le bassin. Recherche à hauteur d’yeux les cassures, marches d’import, contacts flottants et répétitions de texture. Regarde depuis le belvédère si le bassin versant et les limites du parcours se lisent.

Associe `evoria-water-simulation` pour caler le niveau et le courant, `evoria-procedural-generation` pour exploiter les masques et `evoria-cinematic-camera` pour les collisions. [Plan technique de la vallée](../../../docs/ARCHITECTURE_TECHNIQUE.md), [Terrain Unity](https://docs.unity.com/en-us/engine/6000.6/manual/creating-environments/script-terrain)
