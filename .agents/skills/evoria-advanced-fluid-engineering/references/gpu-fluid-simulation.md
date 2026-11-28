# Solveurs GPU et reconstruction de surface

## Organiser les données et le pas

- Sur grille 2D/3D, privilégie un stockage échantillonnable et un ping-pong pour chaque champ dont le voisinage est lu. En particules, sépare les canaux si les kernels lisent des sous-ensembles distincts. Définis le stride exact, les types 32 bits de référence, le repère et la capacité avant de choisir `GraphicsBuffer`, `ComputeBuffer` ou texture UAV. Enregistre la mémoire du pic de redimensionnement, qui peut garder deux ensembles en vie.
- Pour les voisins de rayon `r`, génère une clé de cellule et l’indice de particule. À maille `r`, inspecte au plus 27 cellules en 3D avant filtre de distance. Choisis tri par clé et intervalles contigus, ou histogramme puis somme préfixe et scatter. En hash non injectif, vérifie les coordonnées complètes de cellule. Compte l’occupation maximale, les collisions de hash et les dépassements de capacité. Les fortes concentrations peuvent dominer le coût malgré le tri.
- Séquence intégration, contraintes, collisions, compactage et reconstruction selon leurs dépendances. Une barrière de groupe synchronise les threads de ce groupe. Utilise des dispatches distincts pour les dépendances globales et vérifie les synchronisations entre files compute et graphics. Les réductions de vitesse maximale, masse ou anomalies peuvent rester sur le GPU jusqu’à une lecture asynchrone ponctuelle. Vérifie support, erreurs, latence et durée de vie du buffer de staging.
- Interroge `GetKernelThreadGroupSizes` côté C#, arrondis au supérieur, saute le dispatch vide et borne tous les index. Choisis un chemin compatible avec les formats UAV et les limites de chaque API. Compare DirectX 12 et Metal dans les Players concernés. Une boucle graphique peut consommer un résultat en retard d’un tick si le contrat et l’effet le permettent. [Compute shaders Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/materials-and-shaders/shaders/writing-custom/class-compute-shader) · [AsyncGPUReadback](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/rendering/asyncgpureadback)

### Exemple HLSL de transfert borné

Ce kernel de vérification montre une passe à source et destination distinctes en `float4`. Il préserve `w` et applique un amortissement fourni par le propriétaire du pas, entre 0 et 1. Il se prête à un essai avec zéro, un et 65 éléments, et à la comparaison à un calcul CPU.

```hlsl
#pragma kernel ApplyDamping

StructuredBuffer<float4> _VelocityIn;
RWStructuredBuffer<float4> _VelocityOut;
uint _Count;
float _Damping;

[numthreads(64, 1, 1)]
void ApplyDamping(uint3 dispatchID : SV_DispatchThreadID)
{
    uint index = dispatchID.x;
    if (index >= _Count)
        return;

    float4 sample = _VelocityIn[index];
    _VelocityOut[index] = float4(sample.xyz * _Damping, sample.w);
}
```

Avec une barrière de groupe, utilise un indicateur d’index valide, charge l’identité dans les lanes inactives et fais atteindre la barrière à toutes les lanes. Convertis des coefficients en s⁻¹ en facteurs par pas, par exemple `exp(-rate * dt)`. Le wrapper Unity appartient au propriétaire existant de la simulation.

## Reconstruire la surface visible

| Observable | Technique | Contrôles |
|---|---|---|
| Surface à une hauteur par colonne | Heightfield, maillage statique déplacé ou tessellation bornée | Cohérence des normales avec le déplacement et couture entre tuiles. Gradients en unités monde. |
| Silhouette libre visible de plusieurs angles | Isosurface de densité lissée ou SDF, extraction Marching Cubes | Coût du champ et nombre de triangles, contrôle du seuil et des ambiguïtés de cellules, capacité du buffer et étanchéité aux bords. Aligner les tuiles et partager les voxels de bord. |
| Petit volume opaque ou translucide raccordé à des gouttes | Champ implicite ou metaballs, puis maillage ou ray marching borné | Agrégats de billes si les rayons sont trop petits, iso-surface qui gonfle si le seuil baisse. Garder un masque stable par particule et comparer le volume reconstruit à celui de simulation. |
| Fluide proche avec caméra et budgets maîtrisés | Splat de profondeur frontale en espace écran, épaisseur accumulée et lissage préservant les bords | Normales depuis positions reconstruites et dérivées, occlusion par opaque, validité par caméra. L’épaisseur projetée peut superposer des couches séparées. Les reflets hors écran et la silhouette à distance exigent un repli approprié. |

Pour la reconstruction écran, lisse la profondeur linéaire avec un filtre bilatéral ou une évolution de courbure bornée. Calcule les normales dans un espace cohérent, rejette les voisins au-delà d’une rupture de profondeur et utilise l’épaisseur en mètres dans le modèle optique. Géométrie et profondeur du liquide doivent convenir à la passe qui consomme le résultat. Valide fin de cadre, recouvrement transparent, TAA, zoom dynamique et stéréo si elle fait partie des cibles. [Reconstruction par flot de courbure](https://wstahw.win.tue.nl/edu/2IV06/andrei/particle_rendering/provided/p91-van_der_laan.pdf)

Un SDF orienté fournit distance signée et normale via `∇d` pour un solide fermé. Fixe la convention de signe, les mètres par voxel et une bande autour de l’interface. À la collision, pousse hors de la zone interdite de la distance requise, résous la vitesse relative au solide et traite arêtes et tunnels par maillage plus fin, primitives ou balayage. [Diagnostic](fluid-debugging.md) · [Coûts](fluid-performance.md)
