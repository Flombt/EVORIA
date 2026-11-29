using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace Evoria.Environment.Editor
{
    internal sealed class ValleyAssetPackImporter : AssetPostprocessor
    {
        private void OnPreprocessModel()
        {
            if (!assetPath.StartsWith(ValleyAssetPack.Models + "/", StringComparison.Ordinal))
                return;

            var importer = (ModelImporter)assetImporter;
            importer.globalScale = 1f;
            importer.useFileUnits = true;
            importer.bakeAxisConversion = true;
            importer.importCameras = false;
            importer.importLights = false;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportViaMaterialDescription;
        }
    }

    internal static class ValleyAssetPack
    {
        internal const string Models = "Assets/_Project/Environment/AssetPack/Models";
        internal const string RootName = "First Valley supplied assets";
        private const string UndoLabel = "Place First Valley supplied assets";
        private const float GoldenAngle = 2.39996323f;

        private readonly struct Placement
        {
            public readonly GameObject Model;
            public readonly Vector3 Ground;
            public readonly Quaternion Rotation;
            public readonly bool Solid;

            public Placement(GameObject model, Vector3 ground, Quaternion rotation, bool solid)
            {
                Model = model;
                Ground = ground;
                Rotation = rotation;
                Solid = solid;
            }
        }

        internal static bool Populate(Scene scene, MeshCollider terrain, Bounds basin, Bounds stream)
        {
            var root = scene.GetRootGameObjects().FirstOrDefault(go => go.name == RootName);
            var upstream = Vector3.ProjectOnPlane(stream.center - basin.center, Vector3.up).normalized;
            var side = Vector3.Cross(Vector3.up, upstream);
            var origins = new Dictionary<string, Vector3>
            {
                ["Wildlife"] = basin.center + 48f * upstream - 34f * side,
                ["TreesAndWood"] = basin.center + 31f * upstream + 32f * side,
                ["PlantsAndFungi"] = basin.center - 8f * upstream + 25f * side,
                ["RocksAndGround"] = basin.center + 17f * upstream - 24f * side,
                ["Ruins"] = basin.center + 65f * upstream + 39f * side
            };

            var existing = new HashSet<string>(StringComparer.Ordinal);
            var occupied = scene.GetRootGameObjects().SelectMany(go => go.GetComponentsInChildren<Collider>())
                .Where(collider => collider != terrain && collider.enabled)
                .Select(collider => collider.bounds).ToList();
            if (root != null)
            {
                foreach (Transform child in root.transform)
                {
                    var source = PrefabUtility.GetCorrespondingObjectFromSource(child.gameObject);
                    if (source != null)
                        existing.Add(AssetDatabase.GetAssetPath(source));
                    if (child.gameObject.activeInHierarchy && child.GetComponentInChildren<MeshRenderer>() != null)
                        occupied.Add(GetBounds(child.gameObject));
                }
            }

            var plan = new List<Placement>();
            var paths = Directory.GetFiles(Models, "*.fbx", SearchOption.AllDirectories);
            if (paths.Length == 0)
                throw new InvalidOperationException("The First Valley 3D models are missing from the project.");
            Physics.SyncTransforms();
            foreach (string file in paths.OrderBy(path => Path.GetFileName(path), StringComparer.Ordinal))
            {
                string path = file.Replace('\\', '/');
                if (existing.Contains(path))
                    continue;

                var model = AssetDatabase.LoadAssetAtPath<GameObject>(path);
                if (model == null || model.GetComponentInChildren<MeshFilter>() == null)
                    throw new InvalidOperationException($"Could not import {path}. Check that Git LFS downloaded the FBX.");
                string family = Path.GetFileName(Path.GetDirectoryName(path));
                string filename = Path.GetFileNameWithoutExtension(path);
                int id = int.Parse(filename.Substring(0, filename.IndexOf('_')));
                bool solid = id is 20 or 21 or 23 || id >= 45 && id <= 49 || id >= 57 && id != 62;
                Bounds bounds = GetBounds(model);
                float radius = Mathf.Max(.20f, new Vector2(bounds.extents.x, bounds.extents.z).magnitude);
                Vector3 origin = id is 9 or 10 ? basin.center + 18f * upstream + 17f * side : origins[family];
                float spacing = family == "Wildlife" ? 3.8f : family == "Ruins" ? 3.2f : 1.9f;
                Vector3 point = FindGround(terrain, basin, stream, occupied, origin, id, radius, bounds.size.y,
                    spacing, solid);
                occupied.Add(Footprint(point, radius, bounds.size.y));
                plan.Add(new Placement(model, point, Quaternion.Euler(0f, id * 137.508f, 0f), solid));
            }

            if (plan.Count == 0)
                return false;

            Undo.IncrementCurrentGroup();
            int group = Undo.GetCurrentGroup();
            Undo.SetCurrentGroupName(UndoLabel);
            try
            {
                if (root == null)
                {
                    root = new GameObject(RootName);
                    if (root.scene != scene)
                        SceneManager.MoveGameObjectToScene(root, scene);
                    Undo.RegisterCreatedObjectUndo(root, UndoLabel);
                }

                foreach (var placement in plan)
                {
                    var instance = (GameObject)PrefabUtility.InstantiatePrefab(placement.Model, scene);
                    Undo.RegisterCreatedObjectUndo(instance, UndoLabel);
                    Undo.SetTransformParent(instance.transform, root.transform, UndoLabel);
                    instance.transform.rotation = placement.Rotation;
                    Bounds bounds = GetBounds(instance);
                    instance.transform.position += placement.Ground - new Vector3(bounds.center.x, bounds.min.y, bounds.center.z);
                    PrefabUtility.RecordPrefabInstancePropertyModifications(instance.transform);
                    if (placement.Solid)
                        AddSolidColliders(instance);
                }
            }
            catch
            {
                Undo.RevertAllDownToGroup(group);
                throw;
            }
            finally
            {
                Undo.CollapseUndoOperations(group);
            }

            Debug.Log($"Placed {plan.Count} supplied models in {scene.name}.");
            return true;
        }

        private static Vector3 FindGround(MeshCollider terrain, Bounds basin, Bounds stream, List<Bounds> occupied,
            Vector3 origin, int id, float radius, float height, float spacing, bool solid)
        {
            for (int i = 0; i < 360; i++)
            {
                float angle = (id * 13 + i) * GoldenAngle;
                float distance = spacing * Mathf.Sqrt(i + 1f);
                var point = origin + new Vector3(Mathf.Cos(angle) * distance, 0f, Mathf.Sin(angle) * distance);
                point.y = terrain.bounds.max.y + 2f;
                if (!terrain.Raycast(new Ray(point, Vector3.down), out var hit, terrain.bounds.size.y + 4f) ||
                    hit.normal.y < (solid ? .91f : .83f))
                    continue;

                if (NearWater(hit.point, basin, radius) || NearWater(hit.point, stream, radius))
                    continue;

                var footprint = Footprint(hit.point, radius, height);
                if (!occupied.Any(other => other.Intersects(footprint)))
                    return hit.point;
            }

            throw new InvalidOperationException($"Could not place supplied model {id:00} on clear ground.");
        }

        private static Bounds Footprint(Vector3 ground, float radius, float height)
        {
            float verticalSize = Mathf.Max(.35f, height + .18f);
            return new Bounds(ground + Vector3.up * (verticalSize * .5f - .08f),
                new Vector3(2f * radius + .26f, verticalSize, 2f * radius + .26f));
        }

        private static bool NearWater(Vector3 point, Bounds water, float radius) =>
            point.y <= water.max.y + .22f &&
            point.x >= water.min.x - radius && point.x <= water.max.x + radius &&
            point.z >= water.min.z - radius && point.z <= water.max.z + radius;

        private static Bounds GetBounds(GameObject model)
        {
            var renderers = model.GetComponentsInChildren<MeshRenderer>();
            if (renderers.Length == 0)
                throw new InvalidOperationException($"The supplied model {model.name} has no mesh renderer.");
            Bounds bounds = renderers[0].bounds;
            for (int i = 1; i < renderers.Length; i++)
                bounds.Encapsulate(renderers[i].bounds);
            return bounds;
        }

        private static void AddSolidColliders(GameObject instance)
        {
            foreach (var filter in instance.GetComponentsInChildren<MeshFilter>())
            {
                if (filter.sharedMesh == null || filter.GetComponent<MeshCollider>() != null)
                    continue;

                var collider = Undo.AddComponent<MeshCollider>(filter.gameObject);
                collider.sharedMesh = filter.sharedMesh;
                PrefabUtility.RecordPrefabInstancePropertyModifications(collider);
            }
        }
    }
}
