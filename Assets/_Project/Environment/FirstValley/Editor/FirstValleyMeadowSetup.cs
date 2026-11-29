using System;
using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.SceneManagement;
using Random = System.Random;

namespace Evoria.Environment.Editor
{
    internal static class FirstValleyMeadowSetup
    {
        private const string UndoLabel = "Set up First Valley meadow cover";
        private const float TileSize = 16f;
        // 21 x 21 candidates keep a tile within Unity's 511-instance limit for nonuniform scale.
        private const int SamplesPerSide = 21;
        private const int CommonBlades = 4;

        internal static bool Bind(Scene scene, GameObject valley, Transform spawn, MeshCollider ground,
            Material material, string folder)
        {
            string path = folder + "/ValleyMeadowLayout.asset";
            var layout = AssetDatabase.LoadAssetAtPath<FirstValleyMeadowLayout>(path);
            if (layout == null || layout.Tiles.Length == 0)
            {
                var tiles = Bake(scene, valley, spawn, ground);
                if (tiles.Length == 0)
                    throw new InvalidOperationException("No grass could be placed on the First Valley terrain.");

                if (layout == null)
                {
                    layout = ScriptableObject.CreateInstance<FirstValleyMeadowLayout>();
                    layout.SetTiles(tiles);
                    AssetDatabase.CreateAsset(layout, path);
                }
                else
                {
                    layout.SetTiles(tiles);
                    EditorUtility.SetDirty(layout);
                    AssetDatabase.SaveAssetIfDirty(layout);
                }
                Debug.Log($"First Valley meadow: {tiles.Length} tiles and {tiles.Sum(tile => tile.Tufts.Length)} tufts.");
            }

            Mesh near = GetTuft(folder, "MeadowCoverNear", 12);
            Mesh far = GetTuft(folder, "MeadowCoverFar", CommonBlades);
            var meadow = valley.GetComponent<FirstValleyMeadow>();
            bool added = meadow == null;
            if (added)
                meadow = Undo.AddComponent<FirstValleyMeadow>(valley);
            Undo.RecordObject(meadow, UndoLabel);
            return meadow.Bind(spawn.GetComponentInChildren<Camera>(true), layout, material, near, far) || added;
        }

        private static Mesh GetTuft(string folder, string name, int blades)
        {
            string path = $"{folder}/{name}.asset";
            var mesh = AssetDatabase.LoadAssetAtPath<Mesh>(path);
            if (mesh != null)
                return mesh;

            var builder = new FirstValleyGrassMesh(71239);
            builder.AddTuft(Vector3.zero, Vector3.up, 1f, blades, false, CommonBlades);
            mesh = builder.ToMesh(name);
            AssetDatabase.CreateAsset(mesh, path);
            return mesh;
        }

        private static FirstValleyMeadowLayout.Tile[] Bake(Scene scene, GameObject valley, Transform spawn, MeshCollider ground)
        {
            var obstacles = scene.GetRootGameObjects().SelectMany(root => root.GetComponentsInChildren<Collider>())
                .Where(collider => collider != ground && collider.enabled && !(collider is CharacterController) && !collider.isTrigger)
                .Select(collider => collider.bounds).ToArray();
            var water = new List<MeshCollider>();
            try
            {
                foreach (var surface in valley.GetComponentsInChildren<FirstValleyWaterMotion>())
                {
                    var sample = new GameObject("Meadow water sampling") { hideFlags = HideFlags.HideAndDontSave };
                    var collider = sample.AddComponent<MeshCollider>();
                    water.Add(collider);
                    sample.transform.SetParent(surface.transform, false);
                    collider.sharedMesh = surface.GetComponent<MeshFilter>().sharedMesh;
                }

                Physics.SyncTransforms();
                var area = ground.bounds;
                Vector3 forward = Vector3.ProjectOnPlane(spawn.forward, Vector3.up).normalized;
                Vector3 right = Vector3.Cross(Vector3.up, forward);
                var tiles = new List<FirstValleyMeadowLayout.Tile>();
                for (int row = Mathf.FloorToInt(area.min.z / TileSize); row < Mathf.CeilToInt(area.max.z / TileSize); row++)
                for (int column = Mathf.FloorToInt(area.min.x / TileSize); column < Mathf.CeilToInt(area.max.x / TileSize); column++)
                {
                    var origin = new Vector3(column * TileSize, area.max.y + 2f, row * TileSize);
                    var footprint = new Bounds(origin + new Vector3(8f, area.center.y - origin.y, 8f),
                        new Vector3(TileSize + .8f, area.size.y + 3f, TileSize + .8f));
                    var localObstacles = obstacles.Where(bounds => footprint.Intersects(bounds)).ToArray();
                    var localWater = water.Where(collider => footprint.Intersects(collider.bounds)).ToArray();
                    var random = new Random(unchecked(73291 ^ row * 16777619 ^ column * 73856093));
                    var tufts = new List<Matrix4x4>();
                    Bounds bounds = default;
                    for (int z = 0; z < SamplesPerSide; z++)
                    for (int x = 0; x < SamplesPerSide; x++)
                    {
                        const float step = TileSize / SamplesPerSide;
                        var point = origin + new Vector3((x + Range(random, .09f, .91f)) * step, 0f,
                            (z + Range(random, .09f, .91f)) * step);
                        var ray = new Ray(point, Vector3.down);
                        float reach = area.size.y + 4f;
                        if (!ground.Raycast(ray, out var hit, reach) || hit.normal.y < .62f)
                            continue;

                        Vector3 local = ground.transform.InverseTransformPoint(hit.point);
                        // Match trail_x in build_nature.py. The FBX mirrors its source X axis.
                        float trailX = 32f + 10f * Mathf.Sin(local.y * .023f) + 4f * Mathf.Sin(local.y * .051f);
                        float trail = Fade(.95f, 1.85f, Mathf.Abs(local.x + trailX));
                        float prairie = Fade(8f, 29f, -local.x) * Fade(-86f, -68f, local.y) * (1f - Fade(19f, 35f, local.y));
                        float elevation = Fade(24f, 45f, local.z);
                        float cluster = Mathf.PerlinNoise(local.x * .057f + 31f, local.y * .057f + 59f);
                        float slope = Fade(.62f, .91f, hit.normal.y);

                        Vector3 fromSpawn = hit.point - spawn.position;
                        float ahead = Vector3.Dot(fromSpawn, forward);
                        float side = Mathf.Abs(Vector3.Dot(fromSpawn, right));
                        float legacyEdge = Mathf.Min(8f - side, Mathf.Min(4f + ahead, 16f - ahead));
                        float overlap = 1f - .85f * Fade(0f, 2.6f, legacyEdge);
                        float density = trail * overlap * slope * Mathf.Lerp(.94f, .34f, elevation) *
                                        Mathf.Lerp(.40f, 1f, Fade(.27f, .68f, cluster) + prairie * .22f);
                        if (random.NextDouble() >= density || localObstacles.Any(box => box.Contains(hit.point + Vector3.up * .12f)) ||
                            localWater.Any(surface => surface.Raycast(ray, out var surfaceHit, reach) &&
                                                      hit.point.y <= surfaceHit.point.y + .18f))
                            continue;

                        float growth = Mathf.PerlinNoise(local.x * .032f + 8f, local.y * .032f + 71f);
                        float height = Mathf.Lerp(.52f, 1.34f, growth) * Range(random, .52f, 1.43f);
                        height *= Mathf.Lerp(.87f, 1.24f, prairie) * Mathf.Lerp(1f, .62f, elevation);
                        height = Mathf.Clamp(height, .26f, 1.72f);
                        float width = Range(random, .95f, 1.64f);
                        Quaternion rotation = Quaternion.FromToRotation(Vector3.up, hit.normal) *
                                              Quaternion.Euler(0f, Range(random, 0f, 360f), 0f);
                        tufts.Add(Matrix4x4.TRS(hit.point, rotation, new Vector3(width, height, width)));

                        if (tufts.Count == 1)
                            bounds = new Bounds(hit.point, Vector3.zero);
                        else
                            bounds.Encapsulate(hit.point);
                    }

                    if (tufts.Count == 0)
                        continue;

                    bounds.Expand(new Vector3(4.5f, 4.5f, 4.5f));
                    tiles.Add(new FirstValleyMeadowLayout.Tile { Bounds = bounds, Tufts = tufts.ToArray() });
                }
                return tiles.ToArray();
            }
            finally
            {
                foreach (var collider in water)
                    UnityEngine.Object.DestroyImmediate(collider.gameObject);
            }
        }

        private static float Fade(float min, float max, float value) => Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(min, max, value));

        private static float Range(Random random, float min, float max) => Mathf.Lerp(min, max, (float)random.NextDouble());
    }
}
