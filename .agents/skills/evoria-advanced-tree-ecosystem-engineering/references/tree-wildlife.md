# Faune arboricole, insectes et toiles

## Publier des supports aux organismes mobiles

L’arbre fournit un graphe de parcours, jointures, perchoirs, attaches à une branche et volumes de cavité. Un point utile possède pose locale, largeur d’appui, clearance et identifiant stable. Oiseaux posés, écureuils en ascension, chauves-souris en cavité, papillons et pollinisateurs utilisent les supports dans leur comportement. Le système de faune garde les déplacements et l’occupation. Pour une branche fléchie, applique la pose de branche aux attaches actives et définis un repli à la suppression de l’axe. [Animation de la faune Evoria](../../evoria-wildlife-animation/SKILL.md)

| Indice | Production ciblée |
|---|---|
| Fourmis, coléoptères et larves visibles | Trajectoires locales et signaux de support, quelques individus proches et groupes distants |
| Chenilles, papillons, coccinelles | Accroche au rameau, phases et traces liées au taxon, mouvement à faible échelle |
| Cocons, galeries et trous de sortie | Détails distribués sur le bois ou feuillage approprié. Galeries internes visibles seulement si la surface est ouverte. |
| Araignées et toiles | Ancrages aux racines, branches et saillies, forme de réseau en fonction du type observé, fils en tension et rosée locale |
| Oiseaux, petits mammifères et chauves-souris | Accès, taille et saison du biotope. Éviter la co-occupation systématique d’une seule attache. |

## Rendre une toile stable

Place des ancrages qui survivent aux LOD adjacents, puis construis une structure rayonnante, en nappe ou irrégulière selon la référence d’espèce. Garde une petite variation d’épaisseur, quelques reflets et gouttes plus visibles à lumière rasante. Utilise rubans fins, imposteur de proximité ou couverture filtrée. Amortis les petits mouvements en fonction du déplacement des attaches. Mesure visibilité en déplacement, sur fond sombre et à contre-jour. Réduis les fils sous-pixel ou leur contraste en plan éloigné pour préserver une silhouette stable. Les gouttes lisent un état de condensation ou de pluie. [Capillarité](../../evoria-advanced-fluid-engineering/references/capillary-effects.md) · [Météo des arbres](tree-weather-interactions.md)

Vérifie contact et déplacement vers deux attaches après un changement de LOD. Les animations de petits organismes s’éteignent progressivement quand la distance ou le budget le demande. [LOD](tree-lod-impostors.md) · [Audio](tree-audio.md)
