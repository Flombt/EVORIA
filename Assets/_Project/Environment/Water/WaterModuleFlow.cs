using System;
using System.Collections.Generic;
using Evoria.Exploration;
using UnityEngine;

namespace Evoria.Environment
{
    /// <summary>
    /// Anime les surfaces d'eau d'un module du pack 3D (assets 69 à 76) et fournit leur hauteur à la locomotion.
    /// Les UV des surfaces d'eau sont en mètres : U en travers, V vers l'aval. Faire défiler l'offset V à une
    /// vitesse en m/s déplace donc les normales dans le sens du courant, de façon continue d'un module à l'autre
    /// et du ruisseau jusque dans la lame de chute.
    /// </summary>
    [DisallowMultipleComponent]
    public sealed class WaterModuleFlow : LocomotionWater
    {
        [Serializable]
        public struct FlowLayer
        {
            public Renderer renderer;
            public int materialIndex;
            [Tooltip("Vitesse de défilement le long de V, en m/s.")]
            public float speed;
            [Tooltip("Répétitions de la carte principale par mètre (U, V).")]
            public Vector2 tiling;
            [Tooltip("Répétitions de la carte de détail par mètre (U, V).")]
            public Vector2 detailTiling;
            [Tooltip("Vitesse de la carte de détail le long de V, en m/s.")]
            public float detailSpeed;
        }

        private static readonly int BaseColorMapST = Shader.PropertyToID("_BaseColorMap_ST");
        private static readonly int DetailMapST = Shader.PropertyToID("_DetailMap_ST");

        [SerializeField] private FlowLayer[] layers = Array.Empty<FlowLayer>();
        [SerializeField] private MeshFilter walkableSurface;
        [SerializeField] private int[] walkableSubmeshes = Array.Empty<int>();

        private MaterialPropertyBlock block;
        private Vector3[] points;
        private int[] triangles;
        private Bounds bounds;

        public IReadOnlyList<FlowLayer> Layers => layers;
        public bool HasWalkableSurface => walkableSurface != null && walkableSubmeshes.Length > 0;

        /// <summary>Remplace les couches animées et la surface utilisée pour la hauteur d'eau.</summary>
        public void Configure(FlowLayer[] flowLayers, MeshFilter surface, int[] submeshes)
        {
            layers = flowLayers ?? Array.Empty<FlowLayer>();
            walkableSurface = surface;
            walkableSubmeshes = submeshes ?? Array.Empty<int>();
        }

        private void OnEnable()
        {
            block ??= new MaterialPropertyBlock();
            Apply(0f);
            CacheWalkableTriangles();
        }

        private void LateUpdate() => Apply(Time.timeSinceLevelLoad);

        private void OnDisable()
        {
            foreach (var layer in layers)
            {
                if (layer.renderer != null)
                    layer.renderer.SetPropertyBlock(null, layer.materialIndex);
            }
            points = null;
            triangles = null;
        }

        private void Apply(float time)
        {
            foreach (var layer in layers)
            {
                if (layer.renderer == null || layer.materialIndex >= layer.renderer.sharedMaterials.Length)
                    continue;

                layer.renderer.GetPropertyBlock(block, layer.materialIndex);
                float baseOffset = Mathf.Repeat(-layer.speed * layer.tiling.y * time, 1f);
                float detailOffset = Mathf.Repeat(-layer.detailSpeed * layer.detailTiling.y * time, 1f);
                block.SetVector(BaseColorMapST, new Vector4(layer.tiling.x, layer.tiling.y, 0f, baseOffset));
                block.SetVector(DetailMapST, new Vector4(layer.detailTiling.x, layer.detailTiling.y, .37f, detailOffset));
                layer.renderer.SetPropertyBlock(block, layer.materialIndex);
            }
        }

        private void CacheWalkableTriangles()
        {
            points = null;
            triangles = null;
            if (!HasWalkableSurface)
                return;

            var mesh = walkableSurface.sharedMesh;
            if (mesh == null || !mesh.isReadable)
            {
                Debug.LogWarning("Activez Read/Write sur le modèle d'eau pour fournir sa hauteur à la locomotion.", this);
                return;
            }

            var source = mesh.vertices;
            points = new Vector3[source.Length];
            var local = walkableSurface.transform;
            for (int i = 0; i < source.Length; i++)
                points[i] = local.TransformPoint(source[i]);

            var indices = new List<int>();
            foreach (int submesh in walkableSubmeshes)
            {
                if (submesh >= 0 && submesh < mesh.subMeshCount)
                    indices.AddRange(mesh.GetTriangles(submesh));
            }
            triangles = indices.ToArray();
            bounds = new Bounds(points.Length > 0 ? points[0] : transform.position, Vector3.zero);
            foreach (int index in triangles)
                bounds.Encapsulate(points[index]);
        }

        /// <summary>
        /// Hauteur de la surface d'eau à la verticale de <paramref name="position"/>. Quand deux nappes se superposent
        /// (bief amont au-dessus de la cuvette d'une cascade), la plus basse qui n'est pas sous les pieds est retenue.
        /// </summary>
        public override bool TryGetHeight(Vector3 position, out float height)
        {
            height = 0f;
            if (triangles == null)
                CacheWalkableTriangles();
            if (triangles == null || position.x < bounds.min.x || position.x > bounds.max.x ||
                position.z < bounds.min.z || position.z > bounds.max.z)
                return false;

            bool found = false;
            float below = float.NegativeInfinity;
            float above = float.PositiveInfinity;
            for (int i = 0; i < triangles.Length; i += 3)
            {
                Vector3 a = points[triangles[i]];
                Vector3 b = points[triangles[i + 1]] - a;
                Vector3 c = points[triangles[i + 2]] - a;
                Vector3 p = position - a;
                float determinant = b.x * c.z - b.z * c.x;
                if (Mathf.Abs(determinant) < .00001f)
                    continue;

                float u = (p.x * c.z - p.z * c.x) / determinant;
                float v = (b.x * p.z - b.z * p.x) / determinant;
                if (u < -.00001f || v < -.00001f || u + v > 1.00001f)
                    continue;

                float candidate = a.y + u * b.y + v * c.y;
                found = true;
                if (candidate >= position.y - .25f)
                    above = Mathf.Min(above, candidate);
                else
                    below = Mathf.Max(below, candidate);
            }

            if (!found)
                return false;
            height = float.IsPositiveInfinity(above) ? below : above;
            return true;
        }

        // Les modules n'ont pas de carte de sillage dynamique : les pas gardent leur son d'eau sans onde dessinée.
        public override void EmitWake(Vector3 position, float strength)
        {
        }
    }
}
