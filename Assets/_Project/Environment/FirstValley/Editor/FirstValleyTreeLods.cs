using System;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;

namespace Evoria.Environment.Editor
{
    internal static class FirstValleyTreeLods
    {
        public static void Add(MeshRenderer original, Mesh mesh, string model, string output, int foliageSlots,
            Dictionary<Mesh, Mesh[]> cache)
        {
            if (!cache.TryGetValue(mesh, out Mesh[] levels))
            {
                if (foliageSlots == 0)
                    throw new InvalidOperationException($"No foliage materials found on {model}.");

                var crown = ReadCrown(mesh, foliageSlots);
                levels = new[] { LoadOrCreate(1, 28), LoadOrCreate(2, 8) };
                cache.Add(mesh, levels);

                Mesh LoadOrCreate(int level, int retainedPercent)
                {
                    string path = $"{output}/{model}_LOD{level}.asset";
                    var imported = AssetDatabase.LoadAssetAtPath<Mesh>(path);
                    if (imported != null)
                        return imported;
                    var simplified = BuildMesh(mesh, crown, foliageSlots, retainedPercent);
                    AssetDatabase.CreateAsset(simplified, path);
                    return simplified;
                }
            }

            var lods = new LOD[3];
            lods[0] = new LOD(.15f, new Renderer[] { original });
            for (int index = 0; index < levels.Length; index++)
            {
                var child = new GameObject("LOD" + (index + 1));
                child.transform.SetParent(original.transform, false);
                child.AddComponent<MeshFilter>().sharedMesh = levels[index];
                var renderer = child.AddComponent<MeshRenderer>();
                renderer.sharedMaterials = original.sharedMaterials;
                renderer.receiveShadows = original.receiveShadows;
                renderer.lightProbeUsage = original.lightProbeUsage;
                renderer.reflectionProbeUsage = original.reflectionProbeUsage;
                renderer.shadowCastingMode = index == 0 ? original.shadowCastingMode : ShadowCastingMode.Off;
                lods[index + 1] = new LOD(index == 0 ? .055f : .016f, new Renderer[] { renderer });
            }

            var group = original.gameObject.AddComponent<LODGroup>();
            group.fadeMode = LODFadeMode.CrossFade;
            group.animateCrossFading = true;
            group.SetLODs(lods);
            group.RecalculateBounds();
        }

        private static int[] ReadCrown(Mesh mesh, int foliageSlots)
        {
            // Leaves and needle cards are disconnected from their branches. Keep complete cards,
            // retaining the same subset of crown components across the three levels.
            var component = new int[mesh.vertexCount];
            for (int index = 0; index < component.Length; index++)
                component[index] = index;

            for (int submesh = 0; submesh < mesh.subMeshCount; submesh++)
            {
                if ((foliageSlots & (1 << submesh)) == 0)
                    continue;
                var triangles = mesh.GetTriangles(submesh);
                for (int index = 0; index < triangles.Length; index += 3)
                {
                    Join(component, triangles[index], triangles[index + 1]);
                    Join(component, triangles[index], triangles[index + 2]);
                }
            }
            for (int index = 0; index < component.Length; index++)
                component[index] = Find(component, index);
            return component;
        }

        private static void Join(int[] parents, int a, int b)
        {
            int first = Find(parents, a);
            int second = Find(parents, b);
            parents[Math.Max(first, second)] = Math.Min(first, second);
        }

        private static int Find(int[] parents, int root)
        {
            while (parents[root] != root)
            {
                parents[root] = parents[parents[root]];
                root = parents[root];
            }
            return root;
        }

        private static uint CardScore(int component)
        {
            uint hash = unchecked((uint)component * 2654435761u);
            return (hash ^ (hash >> 16)) % 100u;
        }

        private static Mesh BuildMesh(Mesh source, int[] component, int foliageSlots, int retainedPercent)
        {
            var positions = source.vertices;
            var normals = source.normals;
            var tangents = source.tangents;
            var uv = source.uv;
            var remap = new int[positions.Length];
            Array.Fill(remap, -1);

            var lodPositions = new List<Vector3>();
            var lodNormals = new List<Vector3>();
            var lodTangents = new List<Vector4>();
            var lodUv = new List<Vector2>();
            var lodTriangles = new List<int>[source.subMeshCount];
            for (int submesh = 0; submesh < source.subMeshCount; submesh++)
            {
                bool foliage = (foliageSlots & (1 << submesh)) != 0;
                var retained = new List<int>();
                var triangles = source.GetTriangles(submesh);
                int fallback = triangles.Length == 0 ? -1 : component[triangles[0]];
                if (foliage)
                {
                    foreach (int vertex in triangles)
                    {
                        if (CardScore(component[vertex]) < CardScore(fallback))
                            fallback = component[vertex];
                    }
                }
                for (int index = 0; index < triangles.Length; index += 3)
                {
                    int island = component[triangles[index]];
                    if (foliage && island != fallback && CardScore(island) >= retainedPercent)
                        continue;
                    for (int corner = index; corner < index + 3; corner++)
                    {
                        int vertex = triangles[corner];
                        if (remap[vertex] == -1)
                        {
                            remap[vertex] = lodPositions.Count;
                            lodPositions.Add(positions[vertex]);
                            if (normals.Length > 0)
                                lodNormals.Add(normals[vertex]);
                            if (tangents.Length > 0)
                                lodTangents.Add(tangents[vertex]);
                            if (uv.Length > 0)
                                lodUv.Add(uv[vertex]);
                        }
                        retained.Add(remap[vertex]);
                    }
                }
                lodTriangles[submesh] = retained;
            }

            var mesh = new Mesh
            {
                name = source.name + "_foliage" + retainedPercent,
                indexFormat = lodPositions.Count > ushort.MaxValue ? IndexFormat.UInt32 : IndexFormat.UInt16
            };
            mesh.SetVertices(lodPositions);
            if (lodNormals.Count > 0)
                mesh.SetNormals(lodNormals);
            if (lodTangents.Count > 0)
                mesh.SetTangents(lodTangents);
            if (lodUv.Count > 0)
                mesh.SetUVs(0, lodUv);
            mesh.subMeshCount = source.subMeshCount;
            for (int submesh = 0; submesh < lodTriangles.Length; submesh++)
                mesh.SetTriangles(lodTriangles[submesh], submesh, false);
            if (lodNormals.Count == 0)
                mesh.RecalculateNormals();
            mesh.RecalculateBounds();
            return mesh;
        }
    }
}
