# SOIL-059 — Bord de sentier naturel

**Alias · P1**

NAT-06-12 garde le profil et l’identité canoniques du bord de sentier. Les GEO couvrent les variantes herbe ou gravier–litière. [NAT-06-12](../../../evoria-forest-ground-assembly/references/catalog/NAT-06-12/README.md) · [GEO-126](../../../evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-126-grass-to-earth-trail-edge/README.md) · [GEO-127](../../../evoria-advanced-geology-ground-engineering/references/catalog/09-paths/GEO-127-gravel-to-litter-trail-edge/README.md) · [Prompt propriétaire](../../../evoria-forest-ground-assembly/references/catalog/NAT-06-12/PROMPT.md)

## Contexte et échelle

Coupe transversale du passage à sa marge. Largeur, inclinaison et hauteur suivent les contraintes du sentier et de la station.

## Géométrie, matière et variante

- **Structure.** Composer compaction au centre, microdéfauts à la limite irrégulière et regroupements de mottes ou clastes sur le bord.
- **PBR.** Varier matériau et rugosité selon compaction, organiques et exposition. Poursuivre la matrice à travers la limite.
- **Variante.** Permettre une marge herbeuse, graveleuse ou à litière au sein de la composition existante.

## Implantation et contrôle

Exposer distance au passage, largeur utile, appuis et port transversal. Restreindre les poses qui empiètent sur le chemin. Regarder l’arrivée le long de l’axe et la coupe en travers. Le tassement se lit dans le relief et les bords restent naturels.

**Contrôle V2.** Comparer grain et compaction de part et d’autre du passage. En macro, vérifier la marge érodée et les pieds des herbes au bord utile du sentier.

## Prompt individuel

> Applique SOIL-059 dans NAT-06-12. Forme le passage tassé puis une marge irrégulière qui récupère des mottes, gravillons ou litière selon le profil. Compare coupes, largeur utile et bases des touffes sur la bande de raccord. Réemploie la source propriétaire si elle répond au contrôle. Lorsque sa création ou sa reprise est demandée, travaille sous l’ID et dans la source canonique en MODEL_ONLY.

[Contrat modulaire](../modular-surface-contract.md) · [Contrat de pose](../vegetation-contact-and-transitions.md) · [Géométrie granulaire](../granular-geometry-and-aggregates.md) · [Critères MODEL_ONLY](../quality-and-performance.md)
