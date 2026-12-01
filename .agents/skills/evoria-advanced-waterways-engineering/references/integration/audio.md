# Audio spatial et perception de l’eau

Les données se préparent dans le .blend. Si une mission audio est demandée, le propriétaire audio choisit prises, droits, spatialisation, occlusion, mixage et réverbération. Le module WAT livre des emprises et signaux datés, dont débit, hauteur de chute, vitesse locale, points d’impact, distance à la rive et état d’immersion valide. Pour un effet isolé, publier ses événements et bornes de domaine. [Audio d’environnement](../../../evoria-environmental-audio/SKILL.md) · [Fluides et génération des événements](../../../evoria-advanced-fluid-engineering/references/fluid-audio.md)

| Cas | Ancrage et observable à livrer |
| --- | --- |
| Source et filet | Point de sortie et petite zone de collecte. Intensité douce liée au débit local. |
| Ruisseau et rivière | Zones le long du passage, lissées par distance. Contraste entre veine, obstacle et marge calme. |
| Rapide et cascade | Groupes distincts pour la chute, le pied et les impacts secondaires utiles. L’énergie disponible peut être estimée par `ρgQΔz` à titre de paramètre de pilotage. |
| Bassin et lac | Événements de petites vagues aux rives, zones abritées et apports locaux. |
| Pluie et embruns | Les impacts proches s’attachent à l’eau. La pluie ambiante est pilotée par le mix global pour éviter un doublon. |
| Immersion | Utiliser l’état de caméra, seuils et profil de transition partagés. Caler le filtrage sur les prises de test. |

Tester un parcours amont–aval reproductible en jeu et mesurer le raccord audible aux frontières. Comparer étiage, débit nominal et pluies à même position. Conserver source des enregistrements et état des couches dans le rapport. Un extrait Blender de validation peut être silencieux. [Requêtes](../unity/hdrp-and-queries.md) · [Scène Water Laboratory](../validation/water-laboratory.md)
