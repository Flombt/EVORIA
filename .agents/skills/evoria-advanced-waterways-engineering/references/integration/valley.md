# Première vallée et séquence de production

La conception hydrologique suit, de l’amont à l’aval, une émergence sous un sommet, des tronçons de forêt, un passage en ravin, un seuil ou une chute, un bassin inférieur puis un exutoire explicite. Choisir la résurgence, les lithologies et les supports selon les observations et le [profil géologique de vallée](../../../evoria-advanced-geology-ground-engineering/references/geology/valley-profiles.md). Les captures de la Fondation décrivent la scène technique `L_PrototypeValley`. [README du projet](../../../../../README.md) · [Jalon](../../../../../docs/ROADMAP.md) · [Architecture](../../../../../docs/ARCHITECTURE_TECHNIQUE.md)

Le cahier des charges propose 512 × 512 m de carte et environ 100 m de dénivelé. Le dépôt propose environ 256 × 256 m pour l’aire explorable. Traiter ces nombres comme hypothèses de périmètres séparés, à faire confirmer pour une future réalisation. Le catalogue et les contrats utilisent des mesures locales et un datum. Les grands lacs, la mer et les marées littorales concernent d’autres biomes.

1. Caler une coupe et un profil de débit sur WAT-001 ou WAT-002, WAT-013 et WAT-014, puis le virage WAT-016. Valider d’abord un module Blender animé en vue 3D. Préparer son profil pour la future intégration.
2. Tester les transitions WAT-035 et WAT-036 si les sections changent. Ajouter WAT-047, puis WAT-048 si la hauteur requiert un gabarit distinct. Raccorder le bassin de réception WAT-062, le bassin calme WAT-067 et l’exutoire WAT-078 selon leurs rôles.
3. Comparer les raccords dans les deux sens de parcours et après variation de l’éclairage interactif. Ajouter ensuite berges, caustiques, végétaux et brume, selon supports et variants disponibles.
4. Étendre par paires puis en réseau. Garder la carte principale séparée des scènes de production. Une donnée ou un asset absent produit un rapport de manque, avec son impact sur la portion concernée.

[Vérification de la chaîne](../validation/water-laboratory.md) · [Index WAT](../index.md)
