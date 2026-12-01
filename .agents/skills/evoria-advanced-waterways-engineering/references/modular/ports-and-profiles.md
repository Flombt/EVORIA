# Contrat métrique de profils et de ports

Le contrat métrique V2 s’intègre dans Blender, en mètres. Utiliser Z vertical et +Y vers l’aval local pour un tronçon droit, avec un pivot de module et un datum renseignés. Le profil de pose utilise le repère Unity Y vertical et +Z aval. Pour une intégration ultérieure, vérifier les trois axes, leur sens et l’échelle avec un repère asymétrique. Conserver transformations et conventions. Les données sont transportables vers le runtime lors d’une demande distincte.

## Profil du module

- Identité `assetId`, `variantId`, type, version, statut, emprise et plages d’entrées. Séparer gabarit de pose, état instantané et ressource liée. Pour une transition, établir l’intervalle aux deux extrémités. Une déformation dépasse le gabarit si elle fait sortir les niveaux, courbures, hauteurs ou débits de la zone validée.
- Géométrie, matériaux PBR des supports, paramètres physiques du fluide et profil optique, masques (mouillage, écume), collisions et emprises, audio, axes de tracé, dépendances et statut. Les références simples de données ou de VFX utilisent un domaine, des entrées, des ancrages et leur démonstration animée. Une rive indique la ligne de contact et sa relation à la bathymétrie. Les liens de lecture du catalogue sont des exemples et comparateurs. Les dépendances de build sont explicitement choisies, versionnées et vérifiées sans circuit lors de la production.
- Exemples des types `Source`, `Reach`, `Transition`, `Junction`, `Fall`, `Reservoir`, `Outlet`, `Bank`, `Bed`, `Effect`, `StateProfile`, `FloraInterface`. Les autres formes comprennent `WetlandZone`, `OpticalProfile`, `TidalProfile`, `MarineSurface`. Un réservoir connecté décrit zones et ports, un réservoir isolé déclare son bilan et ses conditions de sortie.
- Définir les variantes de débit et d’optique indépendamment des meshes. Versionner le domaine en `lengthM`, largeur, hauteur ou profondeur, pente, courbure, débits et limites d’étirement. Après variation validée, recalculer coupe, collider, UV, champ de vitesse, niveau, transition d’émission et animation. Un cache de liquide possède un gabarit fixe.

## Données dans le .blend

Mettre sur l’objet racine `WAT_ROOT` l’ID, la variante et le profil structuré. Pour conserver le format des tableaux de coupes, intégrer le profil JSON comme propriété personnalisée `evoria_wat_profile_json`. Garder les contrôles d’artiste accessibles via des propriétés scalaires ou des sockets Geometry Nodes. Les valeurs d’édition restent cohérentes avec celles du profil à la validation. Les `Empty` de ports portent ID, rôle et orientation. Leur position en Blender représente l’interface de surface. Un effet ou état peut porter seulement ses ancrages et son hôte.

```python
import json

root["evoria_wat_profile_json"] = json.dumps(profile, ensure_ascii=False)
root["evoria_asset_id"] = profile["assetId"]
```

En V2, `viewport` décrit plage, cadence, lecture et caches nécessaires. Les preuves peuvent renvoyer à `Text:EVORIA_WAT_INSPECTION`. Dans `editPolicy`, distinguer réglages immédiats, paramètres à recalculer, paramètres exigeant un nouveau bake et gabarits fixes. Par exemple, changer rugosité optique en direct, recalculer surface, section et champ après changement de courbure, et rebaker quand les conditions aux limites ou les collisions d’un domaine précalculé changent. La présence d’un contrôle dans l’interface ne rend pas un ancien cache valide.

## Champs du port

| Champ | Mesure |
| --- | --- |
| `id`, `role`, `connectionClass`, `crossSectionId` | Identifiant unique dans le module. `inlet`, `outlet` ou `bidirectional`. La classe regroupe les paramètres compatibles et sa tolérance étalonnée. |
| `positionM`, `outwardNormal`, `flowTangent` | Centre de l’interface à la cote de la surface moyenne. Normale orientée vers l’extérieur du domaine. Tangente unitaire dans le sens nominal du flux et exprimée dans le même référentiel. Un port tidal garde sa tangente de référence lors de la renverse. |
| `widthM`, `bedYM`, `waterYM`, `depthM`, `sectionAreaM2` | Largeur en surface, cotes du thalweg et de la surface moyenne, profondeur au thalweg et aire de la coupe mouillée. La section de référence contient les échantillons ordonnés et la rive gauche et droite vus vers l’aval. |
| `outwardDischargeM3S`, `outwardMeanSpeedMps` | Valeurs moyennes signées, positives vers l’extérieur, négatives vers l’intérieur. Différent de la vitesse locale. `Q = A v_normal`. Un port réversible peut changer de signe. |
| `fluxRangeM3S` et objet `tolerances` (position, normale, tangente, largeur, cote d’eau, fond, aire, profondeur, débit et vitesse) | Gabarit et tolérances versionnés par classe. Donner aussi tolérances de fond, profil, phase et normales de rendu selon le test. |

Un `inlet` nominal porte `Q ≤ 0`, un `outlet` `Q ≥ 0`. Sur le réseau, transformer les deux ports dans une même base et jeter un œil aux vecteurs, puis vérifier numériquement leur opposition et le débit signé. Une issue de validation contient l’emplacement, les IDs, les valeurs comparées et leur tolérance. Pour une jonction, contrôler `Σ Q_sortant + dV/dt − Q_sources + Q_pertes ≈ 0`.

### Gabarits

- [Profil annoté par son schéma](../../assets/module-profile.schema.json) et [exemple WAT-014](../../assets/module-profile-template.json) avec valeurs synthétiques.
- [Port autonome](../../assets/port-template.json) et [manifest de livraison](../../assets/manifest-template.json). Utiliser les champs requis dans les données intégrées à la source. Le schéma reste compatible avec les profils documentaires V1 existants.
- Les exemples [WAT-047](../../assets/examples/WAT-047-low-fall.json) et [WAT-062](../../assets/examples/WAT-062-plunge-pool.json) donnent un point d’impact partagé et un stockage avec relation cote–volume. [WAT-088](../../assets/examples/WAT-088-wet-bed-state.json) donne un état et sa courbe de mouillage pour un hôte, sans solide exporté ni port propre.
- [Vérifier le profil et une paire de ports](../validation/catalog-checks.md#profils-et-ports-de-pose) avec des transforms effectives et les tolérances retenues.
