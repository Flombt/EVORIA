# Performance visuelle des assets EVORIA

**Quality First, Performance by Design.** Appliquer ce standard à toute conception, création, modification ou composition d’assets 3D. Le [Skill de performance visuelle](../../.agents/skills/evoria-advanced-visual-performance-engineering/SKILL.md) sélectionne les méthodes. Les skills métier portent l’anatomie, la physique et la qualité attendue. L’éclairage maintient les profils d’aperçu, la météo fournit les champs d’environnement et le générateur possède la sélection et le placement.

## Optimisation non destructive

`NON_DESTRUCTIVE_OPTIMIZATION` est le mode d’optimisation par défaut d’EVORIA. Partir de la source visuellement approuvée et conserver silhouettes, finesse, densité, distribution, couleurs, matériaux, normales, transmission, microreliefs, contacts et mouvement. Mutualiser les ressources à l’identique et préévaluer les calculs statiques si ces opérations conservent le résultat et facilitent une opération mesurée. Valider chaque changement séparément à cadrage, lumière, frame et qualité équivalents. Écarter toute intervention qui dégrade l’apparence, indépendamment du gain chiffré.

Une simplification susceptible de changer l’apparence, une approximation de matière ou un nouveau LOD de jeu nécessite une mission distincte et explicitement autorisée. Enregistrer le `.blend` avec la véritable géométrie détaillée et ses matériaux d’origine visibles dès l’ouverture. Un mode technique facultatif garde ces ressources et reste désactivé à l’ouverture. Si la précision lumineuse varie pendant un déplacement, retrouver automatiquement la qualité approuvée dès que l’observation se stabilise.

## Avant de multiplier

1. **Avant création ou reprise.** Fixer l’usage, l’échelle, les vues cibles, la densité ou le nombre d’occurrences, les fonctions physiques, l’animation et les dépendances. Chercher un modèle prêt et définir un budget adapté à la famille, à la représentation et à l’assemblage.
2. **Sur une unité représentative.** Vérifier l’apparence et le coût d’une source ou d’un petit échantillon avant réplication, par exemple une touffe puis 1 m² de prairie avec ses appuis, son couvert et son vent. Pour une opération risquée, estimer le pic suivant à partir de mesures utiles et vérifier la marge disponible.
3. **Pendant la construction.** Partager les sources, matériaux, cartes et calculs invariants. Contrôler le coût aux changements d’échelle, avant réalisation d’instances, subdivision dense ou bake lourd. Sauvegarder un état reprenable avant l’opération. En cas de pression mémoire ou d’instabilité, ajuster la zone ou la représentation avant de poursuivre. [Budgets et garde-fou](../../.agents/skills/evoria-advanced-visual-performance-engineering/references/diagnostic-et-reprise.md#budget-et-garde-fou)
4. **Avant livraison.** Rouvrir la source et vérifier les [observables essentiels](ASSET_PRODUCTION_STANDARD.md#vérifications-essentielles) dans Blender. Comparer les révisions à cadrage, distance, lumière, frame et qualité équivalents. Rejouer le symptôme ciblé et relever le gain observé, les écarts visibles et les mesures indisponibles.

## Préserver la qualité

Conserver la source haute définition et ses dépendances utiles. Préserver silhouettes, volumes, proportions, couverture, reliefs et contacts, transmission, animation et raccords physiques. Garder les sorties de travail et les sauvegardes hors de la bibliothèque prête jusqu’aux contrôles d’admission.

| Intervention | Condition |
|---|---|
| Conservation | Partager les datablocks strictement identiques, garder les instances et précalculer les résultats invariants validés. Contrôler attributs, transformations, dépendances, matériaux et actions animées. |
| Aperçu de travail facultatif | Employer les mêmes ressources. Mesurer séparément la navigation et la qualité de référence. |
| Variante visuelle ou LOD | Traiter dans une mission distincte explicitement autorisée. Garder la référence et valider les nouvelles représentations aux distances et sous les lumières prévues. |

La couverture dense, la macro du sol nu, le relief structurant des troncs, la lumière transmise par les feuilles et l’écoulement animé restent des critères quand ils font partie du modèle. Choisir la représentation de chaque détail d’après son effet mesurable sur ces observables et son coût.

## Livrer et vérifier

Garder un aperçu stable au démarrage et un accès direct à la qualité de référence et à la macro locale. En `MODEL_ONLY`, livrer le `.blend` éditable et les seules dépendances utiles, dont les bakes PBR et caches employés. Les contrôles ciblés se font dans Blender. Les rendus et vidéos, rapports individuels, exports et benchmarks Unity relèvent des livrables explicites. [Model First](ASSET_PRODUCTION_STANDARD.md#model-first) · [Profils de viewport](../../.agents/skills/evoria-advanced-lighting-engineering/references/blender-asset-preview.md#modes-de-performance-du-viewport)

Pour les assets à forte répétition, réutiliser les métadonnées du `.blend` ou du [registre](../ASSET_REGISTER.md). Retenir les champs utiles au cas, avec l’ID existant, la source, la représentation, l’échelle, la densité, les géométries, matériaux et cartes uniques, le coût et sa méthode, les options de mutualisation, les LOD, les profils d’aperçu, les dépendances et l’état de validation. Distinguer estimations, mesures et inconnues.

Si le budget est dépassé ou si l’équivalence visuelle reste à vérifier, conserver la source. Une révision stable peut être remise avec la limite précise et l’arbitrage restant. Pour une optimisation existante, la validation repose sur une amélioration mesurée du goulot et une qualité comparable dans son domaine d’usage. La qualification Unity repose sur un Player et un matériel identifiés. [Protocole Player](../../.agents/skills/evoria-performance-engineering/SKILL.md)
