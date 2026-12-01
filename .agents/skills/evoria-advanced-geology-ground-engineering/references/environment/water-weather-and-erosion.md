# Eau, altération et états de surface

Caler la surface sèche au studio avant de tester météo et fluide. La matière possède albédo, grain, microrelief et roughness de référence. Elle lit champs et expositions. Le relief de la scène et la géométrie restent les bases de la circulation de l’eau. Consulter les [contrats](contracts.md).

| État | Relation et résultat attendu |
|---|---|
| Pluie et ruissellement | Appliquer une réponse de roughness et de teinte selon le milieu, à partir de la pluie et de l’humidité fournie. Orienter traces temporaires vers un exutoire par topographie. |
| Sec, humide et saturé | Utiliser l’état de wetness et de rétention du fournisseur. La réponse visuelle dépend de la matière et de l’épaisseur de film, avec assombrissement et reflets localisés si témoin. Essayer sécheresse/averse/arrêt/séchage et comparer surfaces à l’abri. |
| Immersion | Lire niveau/volume local et profondeur dans le même repère. Distinguer matériau humide au-dessus et eau responsable de réfraction, absorption, caustiques et réflexions. La ligne suit le changement de niveau. |
| Neige, givre, glace | Employer température, abri, orientation et rétention. Respecter les surfaces immergées et verticales selon le dépôt. Un dépôt qui modifie le contour peut nécessiter un module. Choisir état et fonte cohérents avec l’horloge du système. |
| Jour/nuit et vent | Lire lumière et exposition via HDRP, avec scènes diffuses et rasantes comparées. Le champ de vent affecte les éléments flexibles, les particules ou l’eau via les systèmes qui les possèdent. |
| Érosion et dépôts | Conserver masques de dépôt et surface dans le profil artistique. Les phénomènes évolutifs de transport, évacuation et boue mobile appartiennent au solveur des fluides. Les variantes géométriques représentent une section ou un événement défini. |

Pour un banc, choisir d’abord zones protégées, couche transportée et zones d’ombre hydrologique fournies. Vérifier altitudes du chenal, points de rupture et géométrie avec le responsable de terrain. Pour une résurgence, la précipitation minérale requiert composition et analogue documentés. Pour la boue, sec fissuré, humide et saturé peuvent demander une silhouette ou hauteur réellement différente. La dynamique du flux conserve son propriétaire.

Prendre une vue proche depuis la rive, une vue plongeante et une séquence de visite. Comparer niveau d’eau, matité, reflets et détails de pierre. Isoler l’influence de l’eau et du matériau pour repérer les reflets cumulés. Au laboratoire, étiqueter la scène, le fournisseur et les valeurs. [RG-24–32](../validation/scenarios.md#rg-24)
