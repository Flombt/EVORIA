using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using Evoria.Trees;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using static Evoria.Editor.MangroveLibraryBuilder;
using Object = UnityEngine.Object;

namespace Evoria.Editor
{
    internal static class MangroveLaboratoryBuilder
    {
        private const string ScenePath = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string LabGround = "Assets/_Project/Environment/Trees/Materials/M_Lab_Ground_Ground.mat";
        private const string StationName = "Red Mangrove Channel";
        private const string UpstreamGroundName = "TreeLaboratory_Ground";

        private enum Substrate { Flat, Slope, Mud }

        internal static void Place(GameObject prefab, Placement placement)
        {
            Scene scene = EditorSceneManager.GetSceneByPath(ScenePath);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(ScenePath, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            GameObject[] roots = scene.GetRootGameObjects();
            var laboratory = roots.Single(obj => obj.name == "TreeLaboratory_Set");
            var ground = Find(laboratory, UpstreamGroundName).GetComponent<MeshCollider>();
            var lighting = roots.Select(obj => obj.GetComponent<TreeLaboratoryLighting>()).Single(obj => obj != null);
            var cameras = roots.SelectMany(obj => obj.GetComponentsInChildren<Camera>(true)).ToArray();
            var walking = cameras.Single(camera => camera.CompareTag("MainCamera"));

            GameObject existing = roots.SingleOrDefault(go => go.name == StationName);
            var station = existing == null ? new GameObject(StationName) : existing;
            if (existing == null)
            {
                SceneManager.MoveGameObjectToScene(station, scene);
                Undo.RegisterCreatedObjectUndo(station, "Add red mangrove station");
                var right = (Find(laboratory, "Axis_Right").position - laboratory.transform.position).normalized;
                var front = (Find(laboratory, "Axis_Front").position - laboratory.transform.position).normalized;
                Physics.SyncTransforms();
                var subjects = roots.SelectMany(obj => obj.GetComponentsInChildren<LODGroup>())
                    .Where(group => group.name.StartsWith("TREE_", StringComparison.Ordinal)).ToArray();
                var sites = new[] { new Vector2(-34, -25), new Vector2(-45, 47), new Vector2(49, 43),
                    new Vector2(35, -56), new Vector2(-62, 19), new Vector2(-17, 61) };
                bool placed = false;
                foreach (Vector2 site in sites)
                {
                    Vector3 position = laboratory.transform.position + site.x * right + site.y * front;
                    if (subjects.Any(subject =>
                        Vector3.ProjectOnPlane(subject.transform.position - position, Vector3.up).magnitude < 10f + subject.size * 0.48f))
                        continue;
                    if (!ground.Raycast(new Ray(position + 25f * Vector3.up, Vector3.down), out RaycastHit seat, 55f))
                        continue;
                    station.transform.position = seat.point + 0.32f * Vector3.up;
                    placed = true;
                    break;
                }
                if (!placed)
                    throw new InvalidOperationException("The shared laboratory has no open bank for the mangrove fixture.");
            }
            Undo.RegisterFullObjectHierarchyUndo(station, "Configure red mangrove station");

            GameObject tree = station.transform.Find(TreeId)?.gameObject;
            if (tree == null)
            {
                tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                Undo.RegisterCreatedObjectUndo(tree, "Place red mangrove specimen");
                tree.transform.SetParent(station.transform, false);
            }
            var basis = new Basis(tree);
            var substrate = GetOrCreate(station.transform, "Channel Substrate");
            var filter = GetOrAdd<MeshFilter>(substrate.gameObject);
            var renderer = GetOrAdd<MeshRenderer>(substrate.gameObject);
            var bankCollider = GetOrAdd<MeshCollider>(substrate.gameObject);
            string substrateAsset = LabFolder + "/MangroveMudSurface.asset";
            Mesh bank = MakeGround(basis, Substrate.Mud, 19.0f, 96, skirt: true);
            Mesh stored = AssetDatabase.LoadAssetAtPath<Mesh>(substrateAsset);
            if (stored == null)
            {
                AssetDatabase.CreateAsset(bank, substrateAsset);
                stored = bank;
            }
            else
            {
                EditorUtility.CopySerialized(bank, stored);
                EditorUtility.SetDirty(stored);
                Object.DestroyImmediate(bank);
            }
            filter.sharedMesh = stored;
            bankCollider.sharedMesh = stored;
            renderer.sharedMaterial = Load<Material>(LabGround);

            var existingWater = station.transform.Find("Water Level Preview");
            Transform water;
            if (existingWater != null)
            {
                water = existingWater;
            }
            else
            {
                var plane = GameObject.CreatePrimitive(PrimitiveType.Plane);
                plane.name = "Water Level Preview";
                SceneManager.MoveGameObjectToScene(plane, scene);
                Undo.RegisterCreatedObjectUndo(plane, "Add a still-water level reference");
                water = plane.transform;
                water.SetParent(station.transform, false);
                Undo.DestroyObjectImmediate(plane.GetComponent<Collider>());
            }
            water.localPosition = Vector3.up * placement.tides[0];
            water.localScale = new Vector3(1.67f, 1, 1.67f);
            var waterRenderer = water.GetComponent<MeshRenderer>();
            waterRenderer.sharedMaterial = WaterMaterial();
            waterRenderer.shadowCastingMode = ShadowCastingMode.Off;

            Transform diagnostics = GetOrCreate(station.transform, "Mangrove Diagnostics");
            Transform arrival = GetOrCreate(diagnostics, "Mangrove Arrival");
            SetView(arrival, basis.Point(new Vector3(3.4f, -6.6f, 0.1f)), basis.Point(new Vector3(0, 0, 0.1f)));
            Camera camera = GetOrAdd<Camera>(GetOrCreate(diagnostics, "Mangrove Review Camera").gameObject);
            camera.enabled = false;
            camera.nearClipPlane = 0.006f;
            camera.farClipPlane = 400f;
            camera.allowDynamicResolution = false;
            var hd = GetOrAdd<HDAdditionalCameraData>(camera.gameObject);
            hd.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
            var runner = GetOrAdd<TreeLaboratoryRun>(diagnostics.gameObject);
            var preview = GetOrAdd<MangroveLaboratory>(diagnostics.gameObject);

            var poses = new List<TreeLaboratoryRun.Pose>();
            var states = new List<MangroveLaboratory.PoseState>();
            Vector3 heroEye = new(13.7f, -18.0f, 4.05f);
            Vector3 heroAim = new(-0.12f, 0.12f, 5.81f);
            Vector3 rootEye = new(4.60f, -6.80f, 1.65f);
            Vector3 rootAim = new(-0.09f, 0.03f, 1.64f);
            Vector3 leaf = station.transform.InverseTransformPoint(Find(tree, "Anchor_LeafStudy").position);
            Vector3 fruit = station.transform.InverseTransformPoint(Find(tree, "Anchor_PropaguleStudy").position);
            Add("01-hero", heroEye, heroAim, 64, TreeLabCondition.Daylight);
            Add("02-low-tide", rootEye, rootAim, 68, TreeLabCondition.Daylight);
            Add("03-mid-tide", rootEye, rootAim, 68, TreeLabCondition.Overcast, tide: 1);
            Add("04-high-tide-wet", rootEye, rootAim, 68, TreeLabCondition.WetSurfaces, tide: 2, rain: 0.86f);
            Add("05-canopy-backlight", new Vector3(0.75f, -4.8f, 1.65f), new Vector3(-0.45f, 0.22f, 7.4f), 78, TreeLabCondition.Backlight);
            Add("06-dusk", heroEye, heroAim, 64, TreeLabCondition.Dusk);
            Add("07-night", heroEye, heroAim, 64, TreeLabCondition.Night);
            for (int i = 0; i < 3; i++)
                Add($"{8+i:00}-lod{i}", heroEye, heroAim, 64, TreeLabCondition.Daylight, i);
            Add("11-bark-50cm", new Vector3(0.21f, -0.59f, 2.39f), new Vector3(-0.02f, -0.08f, 2.48f), 58, TreeLabCondition.Overcast);
            AddLocal("12-propagule-50cm", fruit + basis.Point(new Vector3(0.13f, -0.49f, -0.07f)), fruit, 53, TreeLabCondition.Overcast);
            AddLocal("13-leaf-20cm", leaf + basis.Point(new Vector3(0.08f, -0.155f, 0.095f)), leaf, 67, TreeLabCondition.Overcast);
            Add("14-saline-stress", heroEye, heroAim, 64, TreeLabCondition.Daylight, salt: 0.72f, phenology: MangrovePhenology.Vegetative);
            Add("15-wind-weak", new Vector3(-3.6f, -6.0f, 5.8f), new Vector3(-2.3f, -1.5f, 7.25f), 58, TreeLabCondition.Daylight,
                wind: new Vector3(2.8f, 0f, 1.3f));
            Add("16-wind-gust", new Vector3(-3.6f, -6.0f, 5.8f), new Vector3(-2.3f, -1.5f, 7.25f), 58, TreeLabCondition.Daylight,
                wind: new Vector3(15f, 0f, 5.4f));
            Add("17-far-30m", new Vector3(3.3f, -29.6f, 2.4f), heroAim, 53, TreeLabCondition.Dawn);

            Transform field = GetOrCreate(diagnostics, "Mangrove Benchmark");
            SetView(field, basis.Point(new Vector3(0, -19, 4.6f)), basis.Point(new Vector3(0, 10f, 5.65f)));
            var rootCheck = Find(tree, "COL_Root_TideArch_04");
            var trunkSide = GetOrCreate(diagnostics, "Mangrove Stem Ray Direction");
            trunkSide.localPosition = basis.Point(new Vector3(0.05f, -1.0f, 1.65f));
            runner.Configure(camera, walking, lighting, tree, poses.ToArray(), field);
            var comparison = roots.Where(obj => obj != station &&
                (obj.name.StartsWith("TREE_", StringComparison.Ordinal) ||
                 obj.GetComponentsInChildren<LODGroup>().Any(g => g.name.StartsWith("TREE_", StringComparison.Ordinal)))).ToArray();
            runner.ConfigureAdditionalSubject("-evoria-mangrove-lab", comparison, trunkSide, rootCheck, null, null);
            preview.Configure(tree.GetComponent<MangroveEnvironment>(), runner, water, placement.tides, walking.transform.parent,
                arrival, Find(tree, "Wind_Spray_CreekFan"), Find(tree, "Wind_Anchored"),
                Find(tree, "MangroveWood_LOD0").GetComponent<SkinnedMeshRenderer>(), states.ToArray());

            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException("Could not save the red mangrove station in TreeLaboratory.");
            AssetDatabase.SaveAssets();

            void SetView(Transform target, Vector3 eye, Vector3 aim)
            {
                target.position = station.transform.TransformPoint(eye);
                target.rotation = Quaternion.LookRotation(station.transform.TransformPoint(aim) - target.position);
            }

            void Add(string name, Vector3 eye, Vector3 aim, float fov, TreeLabCondition condition, int lod = 0,
                int tide = 0, float rain = 0, float salt = 0, Vector3 wind = default,
                MangrovePhenology phenology = MangrovePhenology.Propagules) =>
                AddLocal(name, basis.Point(eye), basis.Point(aim), fov, condition, lod, tide, rain, salt, wind, phenology);

            void AddLocal(string name, Vector3 eye, Vector3 aim, float fov, TreeLabCondition condition, int lod = 0,
                int tide = 0, float rain = 0, float salt = 0, Vector3 wind = default,
                MangrovePhenology phenology = MangrovePhenology.Propagules)
            {
                Transform target = GetOrCreate(diagnostics, name);
                SetView(target, eye, aim);
                poses.Add(new TreeLaboratoryRun.Pose { transform = target, horizontalFov = fov, condition = condition, forcedLod = lod });
                states.Add(new MangroveLaboratory.PoseState { pose = target, tide = tide, wind = wind, rain = rain, saltStress = salt, phenology = phenology });
            }
        }

        private static Material WaterMaterial()
        {
            Material material = GetLitMaterial(LabFolder + "/M_Mangrove_StillTidePreview.mat");
            material.SetFloat("_SurfaceType", 1f);
            material.SetFloat("_BlendMode", 0f);
            material.SetFloat("_TransparentZWrite", 0f);
            material.SetFloat("_EnableFogOnTransparent", 1f);
            material.SetColor("_BaseColor", new Color(0.13f, 0.19f, 0.16f, 0.31f));
            material.SetFloat("_Smoothness", 0.76f);
            material.SetFloat("_Ior", 1.333f);
            HDMaterial.ValidateMaterial(material);
            EditorUtility.SetDirty(material);
            return material;
        }

        private static float Height(float x, float y, Substrate substrate)
        {
            if (substrate == Substrate.Flat)
                return 0f;
            if (substrate == Substrate.Slope)
                return 0.091f * x - 0.058f * y + 0.055f * Mathf.Sin(1.4f * x - 0.7f * y);
            float channel = -0.26f * Mathf.Exp(-Mathf.Pow((x + 2.35f) / 1.55f, 2) - Mathf.Pow((y + 2.5f) / 2.8f, 2));
            return 0.058f * Mathf.Sin(0.71f * x + 0.43f * y) * Mathf.Cos(0.82f * y) + channel + 0.025f;
        }

        private static Mesh MakeGround(Basis basis, Substrate substrate, float size, int resolution, bool skirt)
        {
            var vertices = new Vector3[resolution * resolution];
            var uv = new Vector2[vertices.Length];
            float half = size * 0.5f;
            for (int row = 0; row < resolution; row++)
            for (int col = 0; col < resolution; col++)
            {
                int i = row * resolution + col;
                float x = size * ((float)col / (resolution - 1) - 0.5f);
                float y = size * ((float)row / (resolution - 1) - 0.5f);
                float height = Height(x, y, substrate);
                if (skirt)
                    height -= 0.53f * Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(half - 1.3f, half, Mathf.Max(Mathf.Abs(x), Mathf.Abs(y))));
                vertices[i] = basis.Point(new Vector3(x, y, height));
                uv[i] = new Vector2(x * 0.48f, y * 0.48f);
            }

            var triangles = new int[(resolution - 1) * (resolution - 1) * 6];
            bool reversed = Vector3.Dot(Vector3.Cross(basis.x, basis.y), Vector3.up) < 0f;
            int at = 0;
            for (int row = 0; row < resolution - 1; row++)
            for (int col = 0; col < resolution - 1; col++)
            {
                int i = row * resolution + col;
                int right = i + 1, upper = i + resolution, diagonal = upper + 1;
                triangles[at++] = i;
                triangles[at++] = reversed ? diagonal : right;
                triangles[at++] = reversed ? right : diagonal;
                triangles[at++] = i;
                triangles[at++] = reversed ? upper : diagonal;
                triangles[at++] = reversed ? diagonal : upper;
            }
            var mesh = new Mesh { name = $"Mangrove {substrate} substrate", vertices = vertices, uv = uv, triangles = triangles };
            mesh.RecalculateNormals();
            mesh.RecalculateTangents();
            return mesh;
        }

        internal static void CheckStations(GameObject root, Placement data, Basis basis, StringBuilder report)
        {
            var support = Child(root.transform, "Temporary Station");
            var collider = support.gameObject.AddComponent<MeshCollider>();
            foreach (Substrate substrate in Enum.GetValues(typeof(Substrate)))
            {
                Mesh floor = MakeGround(basis, substrate, 8.4f, 57, skirt: false);
                try
                {
                    collider.sharedMesh = floor;
                    Physics.SyncTransforms();
                    float least = float.PositiveInfinity, greatest = 0f;
                    foreach (Contact point in data.contacts)
                    {
                        Vector3 end = root.transform.TransformPoint(basis.Point(point.point));
                        if (!collider.Raycast(new Ray(end + Vector3.up * 5f, Vector3.down), out RaycastHit hit, 7f))
                            throw new InvalidOperationException($"No {substrate} surface at {point.name}.");
                        float coverage = hit.point.y - end.y;
                        if (coverage <= 0.10f || coverage > 1.4f)
                            throw new InvalidOperationException($"{point.name} terminates {coverage:F3} m under {substrate}.");
                        least = Mathf.Min(least, coverage);
                        greatest = Mathf.Max(greatest, coverage);
                    }
                    report.AppendLine(FormattableString.Invariant($"{substrate}: {data.contacts.Length} root foot probes, burial {least:F3}–{greatest:F3} m"));
                }
                finally
                {
                    collider.sharedMesh = null;
                    Object.DestroyImmediate(floor);
                }
            }
            Physics.SyncTransforms();
            var capsules = root.GetComponentsInChildren<CapsuleCollider>();
            var ray = new Ray(root.transform.position + 5f * basis.y + 1.65f * Vector3.up, -basis.y);
            if (!capsules.Any(capsule => capsule.Raycast(ray, out _, 5.3f)))
                throw new InvalidOperationException("No trunk capsule blocks the inspection ray.");
            var physics = root.scene.GetPhysicsScene();
            int clear = 0;
            for (int heading = 0; heading < 24; heading++)
            {
                float angle = heading * Mathf.PI / 12;
                Vector3 direction = basis.x * Mathf.Cos(angle) + basis.y * Mathf.Sin(angle);
                Vector3 entrant = root.transform.position + 4.2f * direction;
                if (!physics.CapsuleCast(entrant + 0.22f * Vector3.up, entrant + 1.48f * Vector3.up,
                    0.20f, -direction, out _, 3.25f, ~0, QueryTriggerInteraction.Ignore))
                    clear++;
            }
            if (clear == 0)
                throw new InvalidOperationException("Every walking route through the arches has collisions.");
            report.AppendLine($"Trunk ray blocked. {clear}/24 radial walks leave clearance for a 0.40 m wide, 1.66 m tall body.");
        }

        private static Transform GetOrCreate(Transform parent, string name)
        {
            Transform transform = parent.Find(name);
            if (transform != null)
                return transform;
            transform = Child(parent, name);
            Undo.RegisterCreatedObjectUndo(transform.gameObject, "Add mangrove station objects");
            return transform;
        }

        private static T GetOrAdd<T>(GameObject owner) where T : Component
        {
            var component = owner.GetComponent<T>();
            return component != null ? component : Undo.AddComponent<T>(owner);
        }
    }
}
