# Admission et contrôle du sentier

Dans une production autorisée, vérifier d’abord une unité avec son sol évalué. Comparer ensuite le tronçon ou l’assemblage réel. Inspecter une courbe et, quand ils font partie du livrable, un raccord et un cheminement de l’eau. Les critères s’appliquent aux vues utiles, selon distance et fonction. [Configurer le viewport](../blender/assembly-and-preview.md#préparer-puis-vérifier-laperçu)

| Domaine | Accepter après observation | Défaut à corriger |
|---|---|---|
| Tracé et relief | Le passage relie des destinations, suit le relief, contourne les obstacles et revient progressivement au terrain. | Ruban arbitraire, courbes répétitives, plateforme flottante, bande coplanaire ou talus artificiel. |
| Terre nue | Grains, agrégats, vrais pores, fibres, fissures et microreliefs à l’échelle. Lire la structure à 5–20 cm en solide, diffus, latéral et rasant. | Matrice lisse, volumes sphériques répétés, fréquence de motif ou taille de grain qui change au raccord. |
| Pierres et matière organique | Provenance, tailles, enchâssement, stade et accumulation liés au site et à l’usure. | Clastes posés comme des billes, cernes peints, trames de confettis ou appuis flottants. |
| Racines et bordures | Raccord anatomique ou reste ligneux plausible, collets et substrat préservés, couvert asymétrique avec appuis crédibles. | Tuyaux indépendants, collet enseveli, limites parallèles nettes, herbes flottantes ou corridor fermé. |
| Circulation | Largeur utile, continuité de surface, dévers, pentes, ressauts et hauteur libre selon le contexte de marche. | Passage bloqué, marche involontaire, pente incompatible, différence entre appuis et proxy de collision. |
| Drainage | Lire pente, cuvette ou collecte, retenue éventuelle, point de surverse et exutoire. | Eau libre sur pente en stagnation, rigole aveugle, chenal bouché ou gué sans conditions qualifiées. |
| Raccord | Ports alignés, cotes et normales continues, matière à la même échelle, une peau et des poses à propriétaire unique. | Coutures, double surface, duplication de débris, saut de masque ou changement de densité en bord de tuile. |
| Matériaux et lumière | Relief cohérent sous changement de lumière, section de référence lisible et Base Color indépendante de l’aperçu. | Photo étirée, reflets ou ombres inscrits, matière répétitive ou sol lisible uniquement grâce au cadrage. |
| Charge et stabilité | Ouverture et navigation adaptées à la source, coût utile observé et marge conforme au poste pour l’opération. | Réalisation massive, subdivision globale, instabilité, mesure interprétée hors de son contexte. |

## Livraison

Appliquer [MODEL_ONLY](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). Après vérification dans Blender, livrer le `.blend` éditable avec ses seules dépendances indispensables. Rouvrir depuis la destination. Contrôler cadrage au démarrage, repères, échelle, surfaces, collections, profils, liens Blender, caches relatifs `//` et textures incorporées quand le format le permet. Préserver les sources, identifiants et dépendances historiques.

Les sentiers prêts rejoignent `ASSETS_3D_READY/Ground/` et le [registre existant](../../../../../docs/ASSET_REGISTER.md#bibliothèque-blender-prête). Les travaux expérimentaux occupent l’espace de travail défini par Model First. Les profils documentaires demeurent dans le catalogue. Le livrable ordinaire est le modèle. Réserver rendus, séquences externes, rapports individuels, copies de scripts, exports et qualification HDRP aux travaux qui les demandent explicitement.

Donner dans le chat les vérifications réellement effectuées, les sources employées et les limites observées. Indiquer les contrôles indisponibles, notamment interaction, budget GPU et gabarit FPS, et l’état réel d’admission. Le premier assemblage de référence à produire sur demande figure dans la [fiche TRL-072](../catalog/06-connections/TRL-072/README.md).
