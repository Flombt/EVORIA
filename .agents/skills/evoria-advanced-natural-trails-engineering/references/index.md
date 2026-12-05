# Catalogue des sentiers naturels TRL

Les entrées TRL-001 à TRL-072 sont des **références candidates**. Une entrée peut désigner une surface de marche, un profil, une pose, un état, un raccord ou un assemblage. Ouvrir la fiche et le prompt ciblés. Vérifier la compatibilité et le statut des sources GEO, SOIL, NAT et WAT au [registre des assets](../../../../docs/ASSET_REGISTER.md#bibliothèque-blender-prête) avant une production ou un assemblage.

**Priorités** · P1 première forêt · P2 enrichissement · P3 extension conditionnelle. Les conditions de substrat ou de disponibilité de la fiche s’appliquent aussi aux entrées P1.

## Choisir une référence

- **Tracé, type de sentier ou terrain** · les [tracés](#traces) couvrent clairière, sous-bois, courbes, pentes et obstacles. Les [raccords](#raccords) couvrent jonctions, transitions de largeur et interfaces.
- **Substrat ou matériau parent** · croiser les [substrats](#substrats) avec les [microdétails](#microdetails). Pour un sol nu en dehors d’un sentier, chercher dans le [catalogue SOIL](../../evoria-advanced-soil-earth-engineering/references/catalog/index.md).
- **Milieu et couvert** · chercher dans les [bordures](#bordures) par forêt ombragée, clairière, pied de tronc, talus ou berge.
- **Fréquentation et eau** · les [états](#usure-drainage) relient la terre et le couvert à l’usure, l’humidité, l’érosion ou la saison. Les raccords terre–eau renvoient à leur interface WAT.
- **Premier assemblage** · [TRL-072](#trl-072) définit le protocole et le maître Blender pour la future demande de production.

## Méthodes spécialisées

| Décision à prendre | Lecture |
|---|---|
| Propriétaire d’une donnée, réemploi d’une source ou composant absent | [Responsabilités et réemploi](integration/ownership.md) |
| Route, coupe et passage praticable | [Tracé et relief](design/route-and-profiles.md) |
| Agrégats, pierres enchâssées, racines et matière | [Substrat et PBR](soil/surface-and-materials.md) |
| Litière, couverture, exclusions ou fréquence de passage | [Bords et usure](ecology/edges-and-wear.md) |
| Pentes d’écoulement, état humide, berge ou gué | [Drainage local](hydrology/drainage-and-crossings.md) |
| Ports, échelle, tuiles et pose déterministe | [Contrat d’assemblage](modular/assembly-contract.md) |
| Construction paramétrique et ouverture du modèle | [Blender et aperçu](blender/assembly-and-preview.md) |
| Échantillon, charge de travail, coût cumulé ou LOD | [Performance](performance/production-gates.md) |
| Contrôles de livraison et passage au registre | [Admission](validation/acceptance.md) |

<a id="traces"></a>

## A — Tracés et géométries de passage

| Identifiant et référence | Priorité | Nature | Milieu et substrat | Usure ou interface | Production |
|---|---|---|---|---|---|
| <a id="trl-001"></a>[TRL-001 — Sentier forestier ordinaire](catalog/01-layout/TRL-001/README.md) | P1 | Module | Sous-bois tempéré · terre locale | Passage régulier | [Prompt](catalog/01-layout/TRL-001/PROMPT.md) |
| <a id="trl-002"></a>[TRL-002 — Trace pédestre étroite](catalog/01-layout/TRL-002/README.md) | P1 | Module | Sous-bois ou prairie · sol peu remanié | Passage rare | [Prompt](catalog/01-layout/TRL-002/PROMPT.md) |
| <a id="trl-003"></a>[TRL-003 — Sentier de clairière](catalog/01-layout/TRL-003/README.md) | P1 | Module | Clairière · terre de prairie ou de lisière | Passage régulier · gradient ouvert | [Prompt](catalog/01-layout/TRL-003/PROMPT.md) |
| <a id="trl-004"></a>[TRL-004 — Chemin de sous-bois dense](catalog/01-layout/TRL-004/README.md) | P1 | Module | Sous-bois dense · humus et litière | Passage régulier · exclusions d’arbres | [Prompt](catalog/01-layout/TRL-004/PROMPT.md) |
| <a id="trl-005"></a>[TRL-005 — Courbe gauche naturelle](catalog/01-layout/TRL-005/README.md) | P1 | Module | Sous-bois · sol à raccorder | Courbe gauche · ports et tangentes | [Prompt](catalog/01-layout/TRL-005/PROMPT.md) |
| <a id="trl-006"></a>[TRL-006 — Courbe droite naturelle](catalog/01-layout/TRL-006/README.md) | P1 | Module | Versant boisé · sol local | Courbe droite · emprises | [Prompt](catalog/01-layout/TRL-006/PROMPT.md) |
| <a id="trl-007"></a>[TRL-007 — Sentier sinueux en S](catalog/01-layout/TRL-007/README.md) | P1 | Module | Boisement ou clairière · matrice continue | S · inflexion et branches proches | [Prompt](catalog/01-layout/TRL-007/PROMPT.md) |
| <a id="trl-008"></a>[TRL-008 — Montée douce forestière](catalog/01-layout/TRL-008/README.md) | P1 | Module | Versant forestier doux · terre apparente | Montée · pente et drainage | [Prompt](catalog/01-layout/TRL-008/PROMPT.md) |
| <a id="trl-009"></a>[TRL-009 — Montée en lacet](catalog/01-layout/TRL-009/README.md) | P2 | Module | Versant raide · substrat du site | Lacet · stabilité des sections | [Prompt](catalog/01-layout/TRL-009/PROMPT.md) |
| <a id="trl-010"></a>[TRL-010 — Contournement d'un arbre](catalog/01-layout/TRL-010/README.md) | P1 | Module | Sous-bois · terre au collet | Contournement · emprise racinaire | [Prompt](catalog/01-layout/TRL-010/PROMPT.md) |
| <a id="trl-011"></a>[TRL-011 — Contournement d'un bloc rocheux](catalog/01-layout/TRL-011/README.md) | P1 | Module | Affleurement ou sous-bois · terre et roche parent | Contournement · emprise rocheuse | [Prompt](catalog/01-layout/TRL-011/PROMPT.md) |
| <a id="trl-012"></a>[TRL-012 — Passage entre deux obstacles](catalog/01-layout/TRL-012/README.md) | P2 | Module | Rochers rapprochés, racines ou talus · terre locale | Goulot · largeur et hauteur libres | [Prompt](catalog/01-layout/TRL-012/PROMPT.md) |

<a id="substrats"></a>

## B — Substrats et états de surface

| Identifiant et référence | Priorité | Nature | Milieu et substrat | Usure ou interface | Production |
|---|---|---|---|---|---|
| <a id="trl-013"></a>[TRL-013 — Terre brune tassée](catalog/02-substrates/TRL-013/README.md) | P1 | Profil | Sentier sec · terre brune organo-minérale | Terre tassée · passage régulier à fréquent | [Prompt](catalog/02-substrates/TRL-013/PROMPT.md) |
| <a id="trl-014"></a>[TRL-014 — Terre meuble friable](catalog/02-substrates/TRL-014/README.md) | P1 | Profil | Chemin secondaire · terre meuble sèche | Friable · passage faible | [Prompt](catalog/02-substrates/TRL-014/PROMPT.md) |
| <a id="trl-015"></a>[TRL-015 — Humus forestier sombre](catalog/02-substrates/TRL-015/README.md) | P1 | Profil | Sous-bois · humus forestier sombre | Organique · litière incorporée | [Prompt](catalog/02-substrates/TRL-015/PROMPT.md) |
| <a id="trl-016"></a>[TRL-016 — Terre sablo-limoneuse](catalog/02-substrates/TRL-016/README.md) | P2 | Profil | Station sablo-limoneuse · grains et fines | Cohésion variable · sec ou frais | [Prompt](catalog/02-substrates/TRL-016/PROMPT.md) |
| <a id="trl-017"></a>[TRL-017 — Arène granitique](catalog/02-substrates/TRL-017/README.md) | P1 si géologie compatible | Profil | Pente granitique · arène du matériau parent | Parent granitique requis | [Prompt](catalog/02-substrates/TRL-017/PROMPT.md) |
| <a id="trl-018"></a>[TRL-018 — Terre limoneuse compacte](catalog/02-substrates/TRL-018/README.md) | P2 | Profil | Station limoneuse · sol compact | Croûte et agrégats · tassement | [Prompt](catalog/02-substrates/TRL-018/PROMPT.md) |
| <a id="trl-019"></a>[TRL-019 — Terre argileuse humide](catalog/02-substrates/TRL-019/README.md) | P2 | Profil | Station argileuse · terre humide cohésive | Mouillage local · rugosité | [Prompt](catalog/02-substrates/TRL-019/PROMPT.md) |
| <a id="trl-020"></a>[TRL-020 — Sentier caillouteux naturel](catalog/02-substrates/TRL-020/README.md) | P1 | Profil | Montée ou pierrier voisin · matrice caillouteuse | Granulométrie continue · appui FPS | [Prompt](catalog/02-substrates/TRL-020/PROMPT.md) |
| <a id="trl-021"></a>[TRL-021 — Gravier diffus mêlé à la terre](catalog/02-substrates/TRL-021/README.md) | P1 | Profil | Sentier minéral · gravier dispersé dans la terre | Couverture partielle · passage régulier | [Prompt](catalog/02-substrates/TRL-021/PROMPT.md) |
| <a id="trl-022"></a>[TRL-022 — Sentier à dalle affleurante](catalog/02-substrates/TRL-022/README.md) | P1 | Profil | Pente rocheuse · dalle et terre | Affleurement · interface roche mère | [Prompt](catalog/02-substrates/TRL-022/PROMPT.md) |
| <a id="trl-023"></a>[TRL-023 — Sol humide non saturé](catalog/02-substrates/TRL-023/README.md) | P1 | État | Sous-bois frais · terre non saturée | Humidité graduée · aucune eau libre | [Prompt](catalog/02-substrates/TRL-023/PROMPT.md) |
| <a id="trl-024"></a>[TRL-024 — Sentier boueux localisé](catalog/02-substrates/TRL-024/README.md) | P2 | État | Zone de rétention · terre fine ou graveleuse | Boue localisée · dépression | [Prompt](catalog/02-substrates/TRL-024/PROMPT.md) |

<a id="microdetails"></a>

## C — Granulats, racines et microdétails

| Identifiant et référence | Priorité | Nature | Milieu et substrat | Usure ou interface | Production |
|---|---|---|---|---|---|
| <a id="trl-025"></a>[TRL-025 — Microagrégats de passage](catalog/03-micro-details/TRL-025/README.md) | P1 | Composant | Terre de passage · agrégats de matrice | Variation meuble–tassée | [Prompt](catalog/03-micro-details/TRL-025/PROMPT.md) |
| <a id="trl-026"></a>[TRL-026 — Grains minéraux fins](catalog/03-micro-details/TRL-026/README.md) | P1 | Composant | Matrice minérale · fines et grains | Détail optique métrique | [Prompt](catalog/03-micro-details/TRL-026/PROMPT.md) |
| <a id="trl-027"></a>[TRL-027 — Petits gravillons enchâssés](catalog/03-micro-details/TRL-027/README.md) | P1 | Composant | Sentier terreux · granules et gravillon fin | Enfouissement · GEO-091 et GEO-092 | [Prompt](catalog/03-micro-details/TRL-027/PROMPT.md) |
| <a id="trl-028"></a>[TRL-028 — Mélange de gravillons moyens](catalog/03-micro-details/TRL-028/README.md) | P1 | Composant | Bord caillouteux · gravillons moyens et grossiers | Variation locale de densité | [Prompt](catalog/03-micro-details/TRL-028/PROMPT.md) |
| <a id="trl-029"></a>[TRL-029 — Pierres saillantes isolées](catalog/03-micro-details/TRL-029/README.md) | P1 | Composant | Sol caillouteux · pierres ponctuelles | Saillie · gabarit de marche | [Prompt](catalog/03-micro-details/TRL-029/PROMPT.md) |
| <a id="trl-030"></a>[TRL-030 — Petits fragments rocheux anguleux](catalog/03-micro-details/TRL-030/README.md) | P2 | Composant | Affleurement · éclats anguleux du parent | Exposition et dépôt d’éclats | [Prompt](catalog/03-micro-details/TRL-030/PROMPT.md) |
| <a id="trl-031"></a>[TRL-031 — Radicelles superficielles](catalog/03-micro-details/TRL-031/README.md) | P1 | Composant | Épaule ou microcoupe · matrice à racines fines | Contact ligneux superficiel | [Prompt](catalog/03-micro-details/TRL-031/PROMPT.md) |
| <a id="trl-032"></a>[TRL-032 — Racine apparente traversante](catalog/03-micro-details/TRL-032/README.md) | P1 | Composant | Sous-bois · racine d’un arbre voisin | Racine traversante · marche | [Prompt](catalog/03-micro-details/TRL-032/PROMPT.md) |
| <a id="trl-033"></a>[TRL-033 — Réseau de racines partiellement enfouies](catalog/03-micro-details/TRL-033/README.md) | P2 | Composant | Sous-bois · terre à réseau ligneux | Exposition alternée et raccord au substrat | [Prompt](catalog/03-micro-details/TRL-033/PROMPT.md) |
| <a id="trl-034"></a>[TRL-034 — Fragment d'écorce incorporé](catalog/03-micro-details/TRL-034/README.md) | P1 | Composant | Sous-bois · matrice organo-minérale | Fragment d’écorce incorporé | [Prompt](catalog/03-micro-details/TRL-034/PROMPT.md) |
| <a id="trl-035"></a>[TRL-035 — Brindilles fines de lisière](catalog/03-micro-details/TRL-035/README.md) | P1 | Composant | Lisière forestière · litière | Brindilles sèches, cassées ou incorporées | [Prompt](catalog/03-micro-details/TRL-035/PROMPT.md) |
| <a id="trl-036"></a>[TRL-036 — Litière piétinée et décomposée](catalog/03-micro-details/TRL-036/README.md) | P1 | Composant | Feuillus ou conifères · horizons organiques | Litière piétinée · plusieurs stades | [Prompt](catalog/03-micro-details/TRL-036/PROMPT.md) |

<a id="bordures"></a>

## D — Bordures et transitions végétales

| Identifiant et référence | Priorité | Nature | Milieu et substrat | Usure ou interface | Production |
|---|---|---|---|---|---|
| <a id="trl-037"></a>[TRL-037 — Bord herbe-terre progressif](catalog/04-edges/TRL-037/README.md) | P1 | Profil | Clairière ou lisière · herbe et terre | Gradient de couvert et de hauteur | [Prompt](catalog/04-edges/TRL-037/PROMPT.md) |
| <a id="trl-038"></a>[TRL-038 — Bord gravier-litière](catalog/04-edges/TRL-038/README.md) | P1 | Profil | Sous-bois · gravier et litière | Transition organique et minérale | [Prompt](catalog/04-edges/TRL-038/PROMPT.md) |
| <a id="trl-039"></a>[TRL-039 — Lisière d'herbe très dense](catalog/04-edges/TRL-039/README.md) | P1 | Assemblage | Lisière herbeuse · sol évalué | Couverture dense · cœur dégagé | [Prompt](catalog/04-edges/TRL-039/PROMPT.md) |
| <a id="trl-040"></a>[TRL-040 — Lisière de hautes herbes](catalog/04-edges/TRL-040/README.md) | P1 | Assemblage | Lisière ouverte ou humide · herbes hautes | Vent et enveloppe de passage | [Prompt](catalog/04-edges/TRL-040/PROMPT.md) |
| <a id="trl-041"></a>[TRL-041 — Bordure de fougères](catalog/04-edges/TRL-041/README.md) | P1 | Assemblage | Sous-bois humide et ombragé · humus | Fougères · garde des frondes | [Prompt](catalog/04-edges/TRL-041/PROMPT.md) |
| <a id="trl-042"></a>[TRL-042 — Bordure fleurie naturelle](catalog/04-edges/TRL-042/README.md) | P1 | Assemblage | Clairière ou lisière · sous-bois fleuri selon station | Petites communautés florales | [Prompt](catalog/04-edges/TRL-042/PROMPT.md) |
| <a id="trl-043"></a>[TRL-043 — Bordure de mousse sur pierres](catalog/04-edges/TRL-043/README.md) | P1 | Assemblage | Lisière rocheuse · support humide | Masques roche, terre et mousse | [Prompt](catalog/04-edges/TRL-043/PROMPT.md) |
| <a id="trl-044"></a>[TRL-044 — Bordure de bois mort](catalog/04-edges/TRL-044/README.md) | P2 | Assemblage | Bois mort au bord · sol humifère | Appuis, fragmentation et colonisation | [Prompt](catalog/04-edges/TRL-044/PROMPT.md) |
| <a id="trl-045"></a>[TRL-045 — Bordure au pied d'un tronc](catalog/04-edges/TRL-045/README.md) | P1 | Profil | Pied de tronc · terre au collet | Ancrage et bord asymétrique | [Prompt](catalog/04-edges/TRL-045/PROMPT.md) |
| <a id="trl-046"></a>[TRL-046 — Bordure sur talus doux](catalog/04-edges/TRL-046/README.md) | P1 | Profil | Talus doux · terre de versant | Implantation en pente · raccord terrain | [Prompt](catalog/04-edges/TRL-046/PROMPT.md) |
| <a id="trl-047"></a>[TRL-047 — Transition de clairière à sous-bois](catalog/04-edges/TRL-047/README.md) | P1 | Profil | Clairière vers sous-bois · terre et litière | Transition de communauté et de couvert | [Prompt](catalog/04-edges/TRL-047/PROMPT.md) |
| <a id="trl-048"></a>[TRL-048 — Épaule irrégulière avec végétation résiduelle](catalog/04-edges/TRL-048/README.md) | P1 | Profil | Épaule de sentier · substrat du milieu | Îlots résiduels · variation d’usage | [Prompt](catalog/04-edges/TRL-048/PROMPT.md) |

<a id="usure-drainage"></a>

## E — Usure, drainage et évolution

| Identifiant et référence | Priorité | Nature | Milieu et substrat | Usure ou interface | Production |
|---|---|---|---|---|---|
| <a id="trl-049"></a>[TRL-049 — Passage rare](catalog/05-wear-drainage/TRL-049/README.md) | P2 | État | Chemin secondaire · sol peu tassé | Fréquentation rare | [Prompt](catalog/05-wear-drainage/TRL-049/PROMPT.md) |
| <a id="trl-050"></a>[TRL-050 — Passage régulier](catalog/05-wear-drainage/TRL-050/README.md) | P1 | État | Sentier ordinaire · terre et litière | Fréquentation régulière | [Prompt](catalog/05-wear-drainage/TRL-050/PROMPT.md) |
| <a id="trl-051"></a>[TRL-051 — Passage fréquent](catalog/05-wear-drainage/TRL-051/README.md) | P1 | État | Passage marqué · terre compacte | Fréquentation forte | [Prompt](catalog/05-wear-drainage/TRL-051/PROMPT.md) |
| <a id="trl-052"></a>[TRL-052 — Sentier ancien en recolonisation](catalog/05-wear-drainage/TRL-052/README.md) | P2 | État | Tracé ancien · recolonisation sur sol hérité | Reprise végétale progressive | [Prompt](catalog/05-wear-drainage/TRL-052/PROMPT.md) |
| <a id="trl-053"></a>[TRL-053 — Empreintes anciennes discrètes](catalog/05-wear-drainage/TRL-053/README.md) | P3 | État | Terre fine compatible · passage ponctuel | Empreinte ancienne facultative | [Prompt](catalog/05-wear-drainage/TRL-053/PROMPT.md) |
| <a id="trl-054"></a>[TRL-054 — Petite rigole longitudinale](catalog/05-wear-drainage/TRL-054/README.md) | P1 | Interface | Sentier humide · terre à micro-rigole | Drainage longitudinal · sortie | [Prompt](catalog/05-wear-drainage/TRL-054/PROMPT.md) |
| <a id="trl-055"></a>[TRL-055 — Ruissellement transversal](catalog/05-wear-drainage/TRL-055/README.md) | P2 | Interface | Versant traversant le chemin · matrice locale | Drainage transversal · continuité du flux | [Prompt](catalog/05-wear-drainage/TRL-055/PROMPT.md) |
| <a id="trl-056"></a>[TRL-056 — Dépôt derrière une pierre ou racine](catalog/05-wear-drainage/TRL-056/README.md) | P2 | Profil | Pied d’un obstacle · dépôts de fines et débris | Accumulation guidée par flux ou vent | [Prompt](catalog/05-wear-drainage/TRL-056/PROMPT.md) |
| <a id="trl-057"></a>[TRL-057 — Microdépression humide](catalog/05-wear-drainage/TRL-057/README.md) | P1 | Profil | Creux de terre · sol à microdépressions | Rétention et humidité graduée | [Prompt](catalog/05-wear-drainage/TRL-057/PROMPT.md) |
| <a id="trl-058"></a>[TRL-058 — Flaque peu profonde sur chemin](catalog/05-wear-drainage/TRL-058/README.md) | P2 | Interface | Cuvette de chemin · terre humide et eau libre | Flaque stationnaire · niveau WAT | [Prompt](catalog/05-wear-drainage/TRL-058/PROMPT.md) |
| <a id="trl-059"></a>[TRL-059 — Raccourci roche-terre érodé](catalog/05-wear-drainage/TRL-059/README.md) | P2 | Profil | Versant rocheux · dalle, fragments et terre amincie | Raccourci local · érosion | [Prompt](catalog/05-wear-drainage/TRL-059/PROMPT.md) |
| <a id="trl-060"></a>[TRL-060 — État saisonnier froid](catalog/05-wear-drainage/TRL-060/README.md) | P3 | État | Sentier froid · sol, neige ou gel selon station | Gel, neige et dégel partagés | [Prompt](catalog/05-wear-drainage/TRL-060/PROMPT.md) |

<a id="raccords"></a>

## F — Raccords, réseaux et ensembles réutilisables

| Identifiant et référence | Priorité | Nature | Milieu et substrat | Usure ou interface | Production |
|---|---|---|---|---|---|
| <a id="trl-061"></a>[TRL-061 — Raccord de deux tronçons droits](catalog/06-connections/TRL-061/README.md) | P1 | Interface | Chemin ordinaire · même profil terrain | Port droit–droit | [Prompt](catalog/06-connections/TRL-061/PROMPT.md) |
| <a id="trl-062"></a>[TRL-062 — Raccord droit-courbe](catalog/06-connections/TRL-062/README.md) | P1 | Interface | Sentier de sous-bois · matrice continue | Port droit–courbe | [Prompt](catalog/06-connections/TRL-062/PROMPT.md) |
| <a id="trl-063"></a>[TRL-063 — Transition de largeur](catalog/06-connections/TRL-063/README.md) | P1 | Interface | Trace ou sentier · même substrat local | Transition de largeur | [Prompt](catalog/06-connections/TRL-063/PROMPT.md) |
| <a id="trl-064"></a>[TRL-064 — Transition de pente](catalog/06-connections/TRL-064/README.md) | P1 | Interface | Versant · peau du terrain | Transition de pente et de niveau | [Prompt](catalog/06-connections/TRL-064/PROMPT.md) |
| <a id="trl-065"></a>[TRL-065 — Transition terre-gravier](catalog/06-connections/TRL-065/README.md) | P1 | Interface | Lisière minérale · terre et gravier local | Transition de fractions minérales | [Prompt](catalog/06-connections/TRL-065/PROMPT.md) |
| <a id="trl-066"></a>[TRL-066 — Transition sec-humide](catalog/06-connections/TRL-066/README.md) | P1 | Interface | Pente ou cuvette · même sol de base | Transition sec–humide | [Prompt](catalog/06-connections/TRL-066/PROMPT.md) |
| <a id="trl-067"></a>[TRL-067 — Bifurcation en Y](catalog/06-connections/TRL-067/README.md) | P2 | Module | Réseau forestier · profil compatible sur trois branches | Bifurcation Y · fusion des masques | [Prompt](catalog/06-connections/TRL-067/PROMPT.md) |
| <a id="trl-068"></a>[TRL-068 — Jonction latérale en T](catalog/06-connections/TRL-068/README.md) | P2 | Module | Sous-bois · sentier principal et trace secondaire | Jonction T · priorité du parcours | [Prompt](catalog/06-connections/TRL-068/PROMPT.md) |
| <a id="trl-069"></a>[TRL-069 — Élargissement naturel de passage](catalog/06-connections/TRL-069/README.md) | P2 | Module | Clairière, coude ou obstacle · terre existante | Élargissement naturel ponctuel | [Prompt](catalog/06-connections/TRL-069/PROMPT.md) |
| <a id="trl-070"></a>[TRL-070 — Sentier au bord d'un ruisseau](catalog/06-connections/TRL-070/README.md) | P1 si eau disponible | Module | Rive de ruisseau · terre de berge | Berge · eaux et végétation riveraine | [Prompt](catalog/06-connections/TRL-070/PROMPT.md) |
| <a id="trl-071"></a>[TRL-071 — Interface de gué naturel](catalog/06-connections/TRL-071/README.md) | P3 | Interface | Ruisseau franchissable · fond et appuis minéraux | Gué · profondeurs et courant qualifiés | [Prompt](catalog/06-connections/TRL-071/PROMPT.md) |
| <a id="trl-072"></a>[TRL-072 — Tronçon forestier maître](catalog/06-connections/TRL-072/README.md) | P1 | Assemblage | Sous-bois tempéré · terre brune V2 et gravillons | Prototype multi-modules · profil et raccord | [Prompt](catalog/06-connections/TRL-072/PROMPT.md) |
