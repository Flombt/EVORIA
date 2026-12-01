# Distribution, contacts et ancrage

Lire le [profil de carte](../geology/valley-profiles.md), le type de source, l’aptitude des clastes au transport, pente et surface réelle. Le terrain fournit relief, repère, données d’exposition et placement runtime. La géologie fournit parent, forme, zones candidates, pivot, paramètres de dépôt et attaches. [Terrain](../../../evoria-terrain-worldbuilding/SKILL.md) · [Génération procédurale](../../../evoria-procedural-generation/SKILL.md)

| Cas | Facteurs de sélection et exclusions |
|---|---|
| Socle en place | Pente, épaisseur de sol, continuité structurale et accès. Rotation déterminée par l’unité et les joints. |
| Blocs de pente | Position sous source, gravité, granulométrie et capacité de support. Exclure zones de passage incompatibles et appuis sans support. |
| Galets et dépôts | Distance au chenal, dépôt ou transit fourni, courants et niveaux, matière du bassin, structure de la matrice. Exclure les zones étrangères au processus. |
| Sol, litière et sentier | Couvert, exposition, épaisseur, drainage, compaction et usage. Séparer axes de ruissellement, clairières et bord de couvert. |
| Microhabitat | Rugosité de support, attaches, exposition, hydrologie et présence de partenaires. Garder masques d’exclusion racines et zones de fluctuation d’eau. |

Pour le scatter, appliquer d’abord les exclusions du parcours et du substrat. Pondérer ensuite les candidats par classes de pente, proximité au parent et hydrographie. Définir champ de densité inégal, clusters et distances minimales par taille. Déduire les graines d’une cellule stable, attribuer ID d’instance et conserver les positions forcées. Tester les deux côtés d’une bordure de tuile en générant chaque tuile indépendamment. Les rochers repères restent placés et validés manuellement.

### Pose

Relever au moins une surface porteuse et quelques points de contact dans le modèle. Fixer un pivot reproductible, définir profondeur d’enfouissement et domaine d’angles admissibles. Tester plusieurs rayons de contact et collisions de scène, avec un rayon adapté à la taille. Sur sol en pente, conserver l’axe porteur et corriger selon appuis plutôt que coller tous les objets à la normale échantillonnée. Un plan de joint en place garde le repère du massif. Un claste détaché gagne plus de liberté suivant gravité et historique.

Placer un volume réel sous la surface pour l’enfouissement ou le raccord. Ajouter le mélange de matière après le vrai contact. Inspecter depuis plusieurs angles rasants et en coupe puis depuis l’œil. Tester le point après variation d’échelle, LOD et changement de pente. Chercher interpénétrations visibles, pied nu, halo noir, plants traversant et biais de rotation. Pour les petites tailles, favoriser proxy continu et marcher au Player avant d’activer des détails collisionnants. [RG-14](../validation/scenarios.md#rg-14) · [RG-15](../validation/scenarios.md#rg-15) · [RG-37](../validation/scenarios.md#rg-37)
