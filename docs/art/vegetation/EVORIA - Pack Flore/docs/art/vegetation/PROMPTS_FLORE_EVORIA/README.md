# EVORIA — Prompts de production de la flore forestière

**152 prompts prêts à copier, un par entrée du skill de flore d’EVORIA.**

Ouvre la racine de ce dossier de partage dans Codex. Choisis une catégorie, puis copie le bloc du taxon à produire. Chaque bloc demande une planche botanique sourcée, un blockout Blender éditable et des vues de contrôle adaptées.

## Sommaire

| Catégorie | Prompts | Contenu |
| --- | ---: | --- |
| [Fougères, herbes et laîches](fougeres-et-herbes/README.md) | 32 | Frondes, prêles, touffes d’herbe et grands feuillages herbacés |
| [Plantes basses et couvre-sols](plantes-basses-et-couvre-sols/README.md) | 14 | Tapis de sous-bois, plantes rampantes et rosettes de roche |
| [Fleurs](fleurs/README.md) | 30 | Floraisons du sous-bois, des clairières, des lisières et des pelouses |
| [Arbustes et grimpantes](arbustes-et-grimpantes/README.md) | 22 | Arbustes, ronces, petits ligneux et lianes |
| [Berges et plantes aquatiques](berges-et-plantes-aquatiques/README.md) | 32 | Fleurs de berge, roseaux, plantes flottantes et plantes immergées |
| [Mousses et hépatiques](mousses-et-hepatiques/README.md) | 12 | Tapis, coussins et mousses immergées |
| [Lichens et champignons](lichens-et-champignons/README.md) | 10 | Lichens de sol, d’écorce et de roche, champignons du sol et du bois |

Les catégories suivent la silhouette ou le milieu de placement. Les fleurs de berge et les plantes à fleurs flottantes se trouvent dans le dossier des berges.

[Skill et méthode](../../../../.agents/skills/evoria-advanced-forest-flora-engineering/SKILL.md) · [Index et 25 priorités](../../../../.agents/skills/evoria-advanced-forest-flora-engineering/references/catalog-index.md#première-série) · [Prompts complémentaires](#prompts-complémentaires)

## Gabarit de la fougère

La couronne adulte de référence mesure **61 cm de haut dans Blender**. [Dossier et mesures de la fougère mâle](../FLORA_MALE_FERN_BLOCKOUT_01.md)

Pour composer la même strate, compare les plantes au stade choisi dans les fiches.

- Fougères du sous-bois. [Fougère mâle](fougeres-et-herbes/README.md#fougère-mâle--dryopteris-filix-mas) · [Fougère femelle](fougeres-et-herbes/README.md#fougère-femelle--athyrium-filix-femina) · [Polystic à soies](fougeres-et-herbes/README.md#polystic-à-soies--polystichum-setiferum)
- Herbes à comparer en hauteur. [Laîche des bois](fougeres-et-herbes/README.md#laîche-des-bois--carex-sylvatica) · [Pâturin des bois](fougeres-et-herbes/README.md#pâturin-des-bois--poa-nemoralis) · [Canche cespiteuse](fougeres-et-herbes/README.md#canche-cespiteuse--deschampsia-cespitosa)
- Silhouette fleurie ou de berge. [Campanule à feuilles d’ortie](fleurs/README.md#campanule-à-feuilles-dortie--campanula-trachelium) · [Jonc épars](berges-et-plantes-aquatiques/README.md#jonc-épars--juncus-effusus)

## Prompts complémentaires

### Planche botanique

Pour demander la planche seule, ajoute le nom scientifique, l’identifiant et les caractères utiles du taxon à la suite de ce bloc.

```text
Utilise $evoria-advanced-forest-flora-engineering dans le dossier ouvert pour réaliser la planche botanique
du taxon indiqué ci-dessous. Montre le port, l’attache, le stade et les détails anatomiques choisis.
Attribue les références avec auteur, source et licence. Indique les dimensions sourcées, les données
ouvertes et les critères de revue du futur modèle.
```

### Production photoréaliste dans Blender

Ajoute ce bloc au prompt du taxon pour demander le modèle détaillé.

```text
Poursuis la production du taxon en partant de sa planche et de son blockout. Développe la
silhouette, les organes en macro, les variantes du biotope et les matériaux PBR. Prépare les UV, les
bakes et les niveaux de détail. Préserve les caractères diagnostiques et le point d’ancrage à chaque
niveau.

Produis des rendus de revue en ensemble et en macro sous des éclairages adaptés. Inspecte-les,
corrige les défauts et rejoue les contrôles du taxon. Livre le .blend éditable, les cartes et
exports utiles, ainsi que les preuves de vérification.
```

### Reprise et contrôle du modèle

Ajoute ce bloc pour retravailler un modèle présent dans EVORIA.

```text
Inspecte les sources, la planche et les rendus déjà disponibles pour ce taxon. Conserve la première
version et ses réglages de revue. Corrige les écarts constatés avec la fiche, puis compare les deux
versions dans les vues du prompt à échelle et lumière constantes. Livre la révision éditable et les
preuves qui permettent de reproduire la vérification.
```

### Intégration Unity HDRP

Ajoute ce bloc pour intégrer un modèle dont la revue Blender est terminée.

```text
Vérifie les versions de Unity et HDRP résolues dans la copie de travail. Intègre ce taxon comme
prefab indépendant, avec matériaux, LOD, pivot et données de placement. Branche les réactions utiles
aux systèmes existants selon le milieu et préserve les GUID.

Dans une scène d’essai, vérifie l’échelle, l’ancrage, les vues de référence et les transitions de
LOD. Mesure le coût si la scène ou le Player de référence sont disponibles. Livre le prefab et le
relevé des vérifications réellement effectuées.
```
