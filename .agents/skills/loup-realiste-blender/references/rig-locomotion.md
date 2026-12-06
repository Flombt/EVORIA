# Rig, appuis et animation quadrupède

## Construire un rig pour l’appui et le déplacement

- Sépare le contrôle de déplacement global du contrôle de masse, du bassin et de la cage thoracique. Répartis l’extension et la flexion sur plusieurs segments de colonne et de cou. Prévois des contrôles de scapulas, carpes, jarrets, phalanges et roulement des pieds. Place les axes articulaires d’après le corps nu, avec une place pour le mouvement visible de l’omoplate sous la peau.
- Équipe les quatre membres de contrôles IK pour tenir les appuis, de contrôles de direction des articulations et de suffisamment de contrôle en suspension pour poser les segments et les doigts. Ajoute une commutation IK/FK si elle simplifie l’édition des actions dans ton approche. Vérifie les poses extrêmes et les transitions, notamment la perte de stabilité des plans articulaires à pleine extension.
- Articule la queue de la base à la pointe. Prévois des contrôles indépendants pour oreilles, regard, paupières, mâchoire, tête et nuque. Donne au thorax un mouvement respiratoire faible et dissocie la stabilisation de la tête du mouvement de la colonne. Crée des correctifs en pose si l’épaule, l’aisselle, la cuisse, le carpe ou le jarret forment des plis ou perdent leur volume.
- Contrôle la mise en charge des coussinets et l’écartement discret des doigts à l’appui. Éprouve la profondeur du sol, les amplitudes et la répartition des contacts en affichant la peau nue avant d’activer le pelage.

## Relever les allures sur des séquences réelles

Choisis pour chaque allure une prise avec au moins deux cycles visibles et des contacts lisibles, idéalement de côté, puis une prise frontale, arrière ou de trois quarts pour le transfert latéral. Inscris URL, timecodes, cadence publiée ou estimée, pente, type de terrain et limites de la prise. Sur un relevé image par image, inscris pour chaque patte le début d’appui, la fin d’appui et le début du cycle suivant. Repère aussi le sommet du mouvement de l’épaule, du bassin et de la tête. Une empreinte indique le placement au sol et ne remplace pas l’information temporelle de la vidéo. Si le plan ne révèle pas une patte, ajoute une seconde vue ou marque le contact comme incertain. [Vidéothèque de Yellowstone](https://www.nps.gov/yell/learn/photosmultimedia/vl_wolf.htm) · [Variantes d’allures et empreintes, Washington Department of Fish and Wildlife](https://wdfw.wa.gov/sites/default/files/2021-10/trackingwolves.pdf#page=2)

| Action à livrer | Relevé et contrôle |
|---|---|
| `Repos` | Boucle calme avec respiration, redistribution subtile de poids et queue au repos. Regarde et cligne avec des intervalles irréguliers dans une version de démonstration. |
| `Marche` | Quatre contacts distincts par cycle. Analyse la séquence visible, l’avancée des épaules, les transferts de charge, les recouvrements d’appuis et le placement de l’arrière par rapport à l’empreinte de l’avant. |
| `Trot` | Organisation par bipèdes diagonaux. Mesure leur synchronisation, les décalages visibles et l’éventuelle suspension. Garde une faible oscillation du tronc en accord avec la vidéo. |
| `Galop` | Allure asymétrique avec succession et portée des appuis, extension puis rassemblement axial, et suspension quand elle est visible. Relève le côté directeur et les phases sur la prise choisie. |
| `Demarrage_Arret` | Place intentionnellement les pieds avant et après le changement de vitesse. Fais passer la charge vers l’avant au freinage puis laisse revenir la tête et la queue. |
| `Virage` | Oriente progressivement le regard, l’avant-train et le bassin. Ajuste largeur et durée de foulée pour l’intérieur et l’extérieur du virage. |

Choisis et documente une cadence de scène. Établis la vitesse du déplacement à partir de la longueur d’un cycle entier au sol divisée par sa durée. Garde des variantes sur place si elles aident à éditer les boucles. Vérifie les contacts dans la version qui avance, en coordonnées du monde, avec le déplacement global réellement activé. N’interprète pas les distances d’une vidéo non calibrée comme des mesures absolues.

## Assembler et contrôler

Crée une plage de démonstration dans la timeline ou le NLA avec le repos, le départ, plusieurs foulées, un virage et l’arrêt. Conserve les six actions individuellement réutilisables et associe chaque cache au montage et à ses images. Vérifie les changements de rythme en continu, l’absence de ruptures de tangente au raccord des boucles, la continuité d’orientation du rig et l’absence de double déplacement lié à l’addition des actions au NLA.

Superpose des marqueurs de contact, compare en vue latérale, frontale et de trois quarts, et examine les appuis, le roulement des pieds, les croisements de membres et les silhouettes en extension. Sur terrain plat dans l’action avec déplacement, vise un glissement tangentiel d’au plus 1 cm pour le point de contact d’un pied verrouillé pendant sa phase stable, hors roulé intentionnel. Il s’agit d’un seuil de contrôle du projet. Si l’appui roule, suis le point porteur qui reste en contact pendant la portion stable. Contrôle aussi l’absence de pénétration visible du sol, de flottement et de détente brutale du carpe ou du jarret. Documente la mesure, la plage et les poses inspectées.
