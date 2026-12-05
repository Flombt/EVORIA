# Notes à intégrer à la source WAT

En `MODEL_ONLY`, intégrer les rubriques utiles dans un bloc Texte ou les propriétés du `.blend`.

Utiliser un bloc Texte `EVORIA_WAT_INSPECTION` ou l’information équivalente dans les propriétés du fichier. Garder une note courte.

- **Cas.** ID, variante, version Blender, date, objet de l’essai, dimensions, repère, scène et hypothèses.
- **Méthode.** Couche simulée, approchée ou visuelle, réglages ciblés et provenance. Pour un cache obligatoire, chemin relatif, plage et procédure de lecture.
- **Observables.** Échelle, angles de vue 3D, frames, sections, trajectoires, matériaux et écarts mesurés. Donner les valeurs attendues et les limites.
- **Résultat.** Scénarios exécutés, mesures et statuts `NotTested`, `Pass`, `Fail` ou `Blocked`. Indiquer la cause si une preuve manque.
- **Reproduction.** Paramètres modifiables, paramètres qui demandent un recalcul, comportement de réouverture et coût de prévisualisation si mesuré.

[Contrôles en viewport](../references/validation/viewport.md) · [Scénarios](../references/validation/scenarios.md)
