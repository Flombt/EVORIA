using System;
using System.Collections.Generic;
using System.Linq;
using Evoria.Exploration;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Random = System.Random;

namespace Evoria.Environment.Editor
{
    internal static class FirstValleyGrassSetup
    {
        private const string GrassShader = FirstValleySetup.Art + "/Vegetation/FirstValleyGrass.shadergraph";
        private const string PatchName = "Meadow ground cover";
        private const string UndoLabel = "Set up First Valley grass";
        private const string MotionVectors = "MotionVectors";
        private const int VariantCount = 4;
        private const float TileSize = 4f;

        internal static bool Bind(Scene scene, GameObject valley, ExplorationCamera rig, MeshCollider ground)
        {
            var shader = AssetDatabase.LoadAssetAtPath<Shader>(GrassShader);
            if (shader == null || ShaderUtil.ShaderHasError(shader))
                throw new InvalidOperationException($"Could not import the First Valley grass shader at {GrassShader}.");

            string folder = FirstValleySetup.Output + "/Meadow";
            if (!AssetDatabase.IsValidFolder(folder))
                AssetDatabase.CreateFolder(FirstValleySetup.Output, "Meadow");
            var material = AssetDatabase.LoadAssetAtPath<Material>(folder + "/M_MeadowGrass.mat");
            if (material == null)
            {
                material = new Material(shader) { enableInstancing = true };
                HDMaterial.ValidateMaterial(material);
                AssetDatabase.CreateAsset(material, folder + "/M_MeadowGrass.mat");
            }
            if (!material.GetShaderPassEnabled(MotionVectors))
            {
                // HDRP initializes Shader Graph materials with vertex animation vectors disabled.
                material.SetShaderPassEnabled(MotionVectors, true);
                AssetDatabase.SaveAssetIfDirty(material);
            }

            var cycle = scene.GetRootGameObjects().Select(root => root.GetComponent<FirstValleyEnvironmentCycle>())
                .FirstOrDefault(component => component != null);
            var interaction = rig.GetComponent<FirstValleyGrassMotion>();
            bool changed = interaction == null;
            if (interaction == null)
                interaction = Undo.AddComponent<FirstValleyGrassMotion>(rig.gameObject);
            Undo.RecordObject(interaction, UndoLabel);
            changed |= interaction.Bind(cycle);

            var meshes = new Mesh[VariantCount];
            foreach (var filter in valley.GetComponentsInChildren<MeshFilter>(true))
            {
                if (FirstValleySetup.OriginalAssetName(filter.name) != "MeadowGrass")
                    continue;

                uint hash = 2166136261;
                foreach (char character in filter.name)
                    hash = unchecked((hash ^ character) * 16777619);
                int variant = (int)(hash % VariantCount);
                meshes[variant] ??= GetTuft(folder, variant);
                var renderer = filter.GetComponent<MeshRenderer>();
                if (filter.sharedMesh == meshes[variant] && renderer.sharedMaterial == material)
                    continue;

                Undo.RecordObjects(new UnityEngine.Object[] { filter, renderer }, UndoLabel);
                filter.sharedMesh = meshes[variant];
                renderer.sharedMaterial = material;
                changed = true;
            }

            if (valley.transform.Find(PatchName) == null)
            {
                PlantGroundCover(scene, valley.transform, ground, rig.transform, material, folder);
                changed = true;
            }
            changed |= FirstValleyMeadowSetup.Bind(scene, valley, rig.transform, ground, material, folder);
            return changed;
        }

        private static Mesh GetTuft(string folder, int variant)
        {
            string name = $"MeadowTuft{variant}";
            string path = $"{folder}/{name}.asset";
            var mesh = AssetDatabase.LoadAssetAtPath<Mesh>(path);
            if (mesh != null)
                return mesh;

            var builder = new FirstValleyGrassMesh(8137 + variant * 19);
            builder.AddTuft(Vector3.zero, Vector3.up, 1f, 24, variant % 2 == 0);
            mesh = builder.ToMesh(name, importedZUp: true);
            AssetDatabase.CreateAsset(mesh, path);
            return mesh;
        }

        private static void PlantGroundCover(Scene scene, Transform valley, MeshCollider ground, Transform spawn,
            Material material, string folder)
        {
            Physics.SyncTransforms();
            var roots = scene.GetRootGameObjects();
            var water = valley.GetComponentsInChildren<FirstValleyWaterMotion>()
                .Select(surface => surface.GetComponent<MeshRenderer>().bounds).ToArray();
            var obstacles = roots.SelectMany(root => root.GetComponentsInChildren<Collider>())
                .Where(collider => collider != ground && !(collider is CharacterController) && !collider.isTrigger)
                .Select(collider => collider.bounds).ToArray();
            var tiles = new List<(Mesh Mesh, Vector3 Origin)>();

            Vector3 forward = Vector3.ProjectOnPlane(spawn.forward, Vector3.up).normalized;
            Vector3 right = Vector3.Cross(Vector3.up, forward);
            for (int row = -1; row < 4; row++)
            for (int column = -2; column < 2; column++)
            {
                string name = $"MeadowCover_{column + 2}_{row + 1}";
                Vector3 origin = spawn.position + TileSize * (row * forward + column * right);
                var builder = new FirstValleyGrassMesh(9221 + row * 23 + column * 7);
                var random = new Random(491 + row * 11 + column);
                int count = 0;

                for (int i = 0; i < 160; i++)
                {
                    float x = (float)random.NextDouble() * TileSize;
                    float z = (float)random.NextDouble() * TileSize;
                    // Let the outer edge thin gradually and break up the cover in clusters.
                    float edge = Mathf.Min(8f - Mathf.Abs(column * TileSize + x),
                        Mathf.Min(4f + row * TileSize + z, 16f - row * TileSize - z));
                    float density = Mathf.Clamp01(edge / 2.6f) *
                                    (.75f + .25f * Mathf.Sin((column * TileSize + x) * 1.7f + (row * TileSize + z) * .9f));
                    if (random.NextDouble() > density)
                        continue;

                    Vector3 point = origin + right * x + forward * z;
                    point.y = ground.bounds.max.y + 1f;
                    if (!ground.Raycast(new Ray(point, Vector3.down), out var hit, ground.bounds.size.y + 2f) ||
                        hit.normal.y < .83f || obstacles.Any(bounds => bounds.Contains(hit.point + Vector3.up * .09f)) ||
                        water.Any(bounds => NearWater(hit.point, bounds)))
                        continue;

                    float scale = Mathf.Lerp(.48f, 1.13f, (float)random.NextDouble());
                    builder.AddTuft(hit.point - origin, hit.normal, scale, 14, i % 23 == 0);
                    count++;
                }

                if (count == 0)
                    continue;

                var mesh = builder.ToMesh(name);
                string path = $"{folder}/{name}.asset";
                var existing = AssetDatabase.LoadAssetAtPath<Mesh>(path);
                if (existing == null)
                {
                    AssetDatabase.CreateAsset(mesh, path);
                }
                else
                {
                    EditorUtility.CopySerialized(mesh, existing);
                    EditorUtility.SetDirty(existing);
                    UnityEngine.Object.DestroyImmediate(mesh);
                    mesh = existing;
                }
                tiles.Add((mesh, origin));
            }

            var patch = new GameObject(PatchName);
            Undo.RegisterCreatedObjectUndo(patch, UndoLabel);
            Undo.SetTransformParent(patch.transform, valley, UndoLabel);
            foreach (var (mesh, origin) in tiles)
            {
                var tile = new GameObject(mesh.name, typeof(MeshFilter), typeof(MeshRenderer));
                Undo.RegisterCreatedObjectUndo(tile, UndoLabel);
                Undo.SetTransformParent(tile.transform, patch.transform, UndoLabel);
                tile.transform.position = origin;
                tile.GetComponent<MeshFilter>().sharedMesh = mesh;
                var renderer = tile.GetComponent<MeshRenderer>();
                renderer.sharedMaterial = material;
                renderer.shadowCastingMode = ShadowCastingMode.Off;
                renderer.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
            }
        }

        private static bool NearWater(Vector3 point, Bounds water) =>
            point.y < water.max.y + .20f &&
            point.x >= water.min.x && point.x <= water.max.x &&
            point.z >= water.min.z && point.z <= water.max.z;
    }
}
