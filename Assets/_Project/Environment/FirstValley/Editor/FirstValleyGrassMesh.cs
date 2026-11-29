using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
using Random = System.Random;

namespace Evoria.Environment.Editor
{
    internal sealed class FirstValleyGrassMesh
    {
        private static readonly float[] Sections = { 0f, .20f, .43f, .66f, .85f, 1f };

        private readonly List<Vector3> positions = new List<Vector3>();
        private readonly List<Vector4> bladeUV = new List<Vector4>();
        private readonly List<Vector4> rootUV = new List<Vector4>();
        private readonly List<int> triangles = new List<int>();
        private readonly Random random;

        internal FirstValleyGrassMesh(int seed) => random = new Random(seed);

        internal void AddTuft(Vector3 center, Vector3 groundNormal, float scale, int bladeCount, bool seeds,
            int commonBlades = 0)
        {
            float tuftHue = Range(.04f, .55f);
            for (int i = 0; i < bladeCount; i++)
            {
                float azimuth = Range(0f, Mathf.PI * 2f);
                var heading = new Vector3(Mathf.Cos(azimuth), 0f, Mathf.Sin(azimuth));
                float radius = Mathf.Sqrt(Range(0f, 1f)) * scale * .26f;
                Vector3 groundOffset = new Vector3(heading.x * radius, 0f, heading.z * radius);
                groundOffset.y = -Vector3.Dot(groundOffset, groundNormal) / groundNormal.y;
                Vector3 root = center + groundOffset - Vector3.up * .026f;
                bool stem = seeds && i < 2;
                float height = scale * (stem ? Range(.52f, .72f) : Range(.17f, .53f));
                float width = scale * (stem ? Range(.003f, .005f) : Range(.007f, .018f));
                float lean = stem ? Range(.06f, .17f) : Range(.24f, .90f);
                float hue = stem ? Range(.75f, .94f) :
                    (Range(0f, 1f) < .12f ? Range(.72f, .93f) : Mathf.Clamp01(tuftHue + Range(-.11f, .23f)));
                float lod = commonBlades == 0 ? 0f : i < commonBlades ? 8f : 16f;
                AddBlade(root, heading, height, width, lean, hue, Range(-1.1f, 1.1f), stem, lod);
            }
        }

        private void AddBlade(Vector3 root, Vector3 heading, float height, float width, float lean, float hue,
            float twist, bool stem, float lod)
        {
            Vector3 side = Vector3.Cross(Vector3.up, heading);
            var pivot = new Vector4(root.x, root.y, root.z, Range(0f, Mathf.PI * 2f) + lod);
            int previous = -1;
            foreach (float t in Sections)
            {
                Vector3 center = root + heading * (height * lean * t * t) +
                                 Vector3.up * (height * (t - .30f * lean * t * t * t));
                float angle = twist * t;
                Vector3 across = side * Mathf.Cos(angle) + heading * Mathf.Sin(angle);
                float taper = Mathf.Lerp(.86f, .29f, t * t) * (1f + .17f * Mathf.Sin(t * Mathf.PI));
                float halfWidth = width * .5f * taper;
                if (stem)
                    halfWidth = width * (t >= .85f ? 1.27f : .39f);

                int row = positions.Count;
                if (t == 1f)
                {
                    AddVertex(center, .5f, t, height, hue, pivot);
                    triangles.Add(previous);
                    triangles.Add(row);
                    triangles.Add(previous + 1);
                    triangles.Add(previous + 1);
                    triangles.Add(row);
                    triangles.Add(previous + 2);
                    break;
                }

                AddVertex(center - across * halfWidth, 0f, t, height, hue, pivot);
                AddVertex(center + Vector3.Cross(across, Vector3.up) * (halfWidth * .32f) * t,
                    .5f, t, height, hue, pivot);
                AddVertex(center + across * halfWidth, 1f, t, height, hue, pivot);
                if (previous >= 0)
                {
                    AddQuad(previous, row);
                    AddQuad(previous + 1, row + 1);
                }
                previous = row;
            }
        }

        private void AddVertex(Vector3 position, float width, float progress, float height, float hue, Vector4 pivot)
        {
            positions.Add(position);
            bladeUV.Add(new Vector4(width, progress, height, hue));
            rootUV.Add(pivot);
        }

        private void AddQuad(int lower, int upper)
        {
            triangles.Add(lower);
            triangles.Add(upper);
            triangles.Add(lower + 1);
            triangles.Add(lower + 1);
            triangles.Add(upper);
            triangles.Add(upper + 1);
        }

        private float Range(float min, float max) => Mathf.Lerp(min, max, (float)random.NextDouble());

        internal Mesh ToMesh(string name, bool importedZUp = false)
        {
            if (importedZUp)
            {
                // The assembled FBX keeps its local Z up under a rotated parent.
                for (int i = 0; i < positions.Count; i++)
                {
                    Vector3 point = positions[i];
                    positions[i] = new Vector3(point.x, -point.z, point.y);
                    Vector4 root = rootUV[i];
                    rootUV[i] = new Vector4(root.x, -root.z, root.y, root.w);
                    Vector4 blade = bladeUV[i];
                    bladeUV[i] = new Vector4(blade.x, blade.y, -blade.z, blade.w);
                }
            }

            var mesh = new Mesh { name = name };
            if (positions.Count > ushort.MaxValue)
                mesh.indexFormat = IndexFormat.UInt32;
            mesh.SetVertices(positions);
            mesh.SetUVs(0, bladeUV);
            mesh.SetUVs(2, rootUV);
            mesh.SetTriangles(triangles, 0);
            mesh.RecalculateNormals();
            mesh.RecalculateTangents();

            // Include the worst-case wind and contact displacement in every render pass.
            var bounds = mesh.bounds;
            bounds.Expand(importedZUp ? new Vector3(1.92f, 1.92f, .82f) : new Vector3(1.92f, .82f, 1.92f));
            mesh.bounds = bounds;
            return mesh;
        }
    }
}
