using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;
using Library = Evoria.Trees.Editor.SycamoreLibraryBuilder;

namespace Evoria.Trees.Editor
{
    internal static class SycamoreLaboratoryBuilder
    {
        private const string TempScene = "Assets/_Project/Scenes/SycamorePlayerValidation.unity";
        private const string TempFloor = "Assets/_Project/Scenes/SycamorePlayerFloor.asset";
        private const string Shared = "Assets/_Project/Environment/Trees";

        public static void BuildPlayer()
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int parameter = Array.IndexOf(args, "-sycamore-player-path");
            if (parameter < 0 || parameter + 1 == args.Length)
                throw new ArgumentException("Pass -sycamore-player-path followed by a Windows player path.");
            if (File.Exists(TempScene) || File.Exists(TempFloor))
                throw new IOException("Existing sycamore validation assets must be preserved.");
            string output = Path.GetFullPath(args[parameter + 1]);
            Directory.CreateDirectory(Path.GetDirectoryName(output));
            Scene previous = SceneManager.GetActiveScene();
            Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            SceneManager.SetActiveScene(scene);
            bool timings = PlayerSettings.enableFrameTimingStats;
            try
            {
                Assemble(scene);
                if (!EditorSceneManager.SaveScene(scene, TempScene))
                    throw new IOException(TempScene);
                PlayerSettings.enableFrameTimingStats = true;
                var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { TempScene },
                    locationPathName = output,
                    target = BuildTarget.StandaloneWindows64,
                    options = BuildOptions.Development
                });
                if (report.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException($"Sycamore Player build failed ({report.summary.result}).");
                Debug.Log($"SYCA Player built {report.summary.totalSize} bytes at {output}");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = timings;
                if (previous.IsValid() && previous.isLoaded)
                    SceneManager.SetActiveScene(previous);
                EditorSceneManager.CloseScene(scene, true);
                if (AssetDatabase.LoadAssetAtPath<SceneAsset>(TempScene) != null)
                    AssetDatabase.DeleteAsset(TempScene);
                if (AssetDatabase.LoadAssetAtPath<Mesh>(TempFloor) != null)
                    AssetDatabase.DeleteAsset(TempFloor);
            }
        }

        private static void Assemble(Scene scene)
        {
            var tree = (GameObject)PrefabUtility.InstantiatePrefab(Library.Load<GameObject>(Library.PrefabPath), scene);
            var units = Library.Model("SYCAMORE_UNIT_REFERENCE");
            Vector3 right = Library.Find(units, "Axis_Right").localPosition.normalized;
            Vector3 front = Library.Find(units, "Axis_Front").localPosition.normalized;
            if (Mathf.Abs(Vector3.Dot(right, front)) > 0.01f)
                throw new InvalidOperationException("Sycamore FBX axes must be orthogonal.");
            Vector3 Point(float x, float y, float z) => x * right - y * front + z * Vector3.up;

            var ground = GameObject.CreatePrimitive(PrimitiveType.Plane);
            ground.name = "TreeLaboratory_Ground";
            ground.transform.localScale = new Vector3(45, 1, 45);
            var renderer = ground.GetComponent<MeshRenderer>();
            renderer.sharedMaterial = Library.Load<Material>(Shared + "/Materials/M_Lab_Ground_Ground.mat");
            // Mesh UVs are scaled in metres for the texture on the review floor.
            var floor = Object.Instantiate(ground.GetComponent<MeshFilter>().sharedMesh);
            var uv = floor.vertices.Select(p => new Vector2(p.x, p.z) * (45f / 1.9f)).ToArray();
            floor.uv = uv;
            AssetDatabase.CreateAsset(floor, TempFloor);
            ground.GetComponent<MeshFilter>().sharedMesh = floor;
            ground.GetComponent<MeshCollider>().sharedMesh = floor;

            var volume = new GameObject("Sycamore review volume").AddComponent<Volume>();
            volume.isGlobal = true;
            volume.priority = 20;
            volume.sharedProfile = Library.Load<VolumeProfile>(Shared + "/TreeLaboratoryVolume.asset");
            var sun = new GameObject("Sycamore review sun").AddComponent<Light>();
            sun.type = LightType.Directional;
            sun.lightUnit = LightUnit.Lux;
            sun.shadows = LightShadows.Soft;
            sun.gameObject.AddComponent<HDAdditionalLightData>();
            RenderSettings.sun = sun;
            var lighting = new GameObject("Sycamore lab lighting").AddComponent<TreeLaboratoryLighting>();
            lighting.Configure(sun, volume, Array.Empty<Renderer>(), Mathf.Atan2(front.x, front.z) * Mathf.Rad2Deg);
            tree.GetComponent<SycamoreEnvironment>().ConnectLaboratory(lighting);

            var rig = new GameObject("Standalone inspection rig");
            var exploration = new GameObject("Player camera").AddComponent<Camera>();
            exploration.transform.SetParent(rig.transform, false);
            exploration.transform.position = Point(5.8f, -11, 1.65f);
            exploration.transform.rotation = Quaternion.LookRotation(Point(0, 0, 7) - exploration.transform.position);
            exploration.nearClipPlane = 0.02f;
            exploration.gameObject.AddComponent<HDAdditionalCameraData>();

            var host = new GameObject("Sycamore Player diagnostics");
            var diagnostic = new GameObject("Sycamore reference camera").AddComponent<Camera>();
            diagnostic.transform.SetParent(host.transform, false);
            diagnostic.nearClipPlane = 0.009f;
            diagnostic.farClipPlane = 520;
            diagnostic.enabled = false;
            diagnostic.allowDynamicResolution = false;
            diagnostic.gameObject.AddComponent<HDAdditionalCameraData>().antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
            var poses = new List<TreeLaboratoryRun.Pose>();
            var states = new List<SycamoreLaboratoryProbe.ViewState>();

            Transform View(string name, Vector3 eye, Vector3 look, float fov, TreeLabCondition light, int lod,
                SycamoreSeason season = SycamoreSeason.Summer, Vector3 wind = default, bool record = true)
            {
                var marker = new GameObject(name).transform;
                marker.SetParent(host.transform, false);
                marker.SetPositionAndRotation(eye, Quaternion.LookRotation(look - eye));
                if (record)
                {
                    poses.Add(new TreeLaboratoryRun.Pose { transform = marker, horizontalFov = fov, condition = light, forcedLod = lod });
                    states.Add(new SycamoreLaboratoryProbe.ViewState { pose = marker, season = season, wind = wind });
                }
                return marker;
            }

            Vector3 whole = Point(27, -43, 10), crown = Point(0.25f, 0.45f, 12.8f);
            Vector3 near = Point(-2.17f, -2.65f, 0.96f), foot = Point(-0.55f, -0.31f, 0.27f);
            Vector3 twig = Library.Find(tree, "Anchor_Maple_LeafStudy").position;
            View("01-daylight", whole, crown, 62, TreeLabCondition.Daylight, 0);
            View("02-roots", near, foot, 59, TreeLabCondition.Daylight, 0);
            View("03-overcast", whole, crown, 62, TreeLabCondition.Overcast, 0);
            View("04-under-canopy", Point(2.6f, -7, 1.65f), Point(0.59f, 0.65f, 13.7f), 82, TreeLabCondition.Backlight, 0);
            View("05-dawn", whole, crown, 62, TreeLabCondition.Dawn, 0);
            View("06-dry-bark", Point(0.20f, -0.99f, 1.47f), Point(0.11f, -0.44f, 1.40f), 54, TreeLabCondition.Overcast, 0);
            View("07-wet-bark", Point(0.20f, -0.99f, 1.47f), Point(0.11f, -0.44f, 1.40f), 54, TreeLabCondition.WetSurfaces, 0);
            View("08-night", whole, crown, 62, TreeLabCondition.Night, 0);
            View("09-lod0", whole, crown, 62, TreeLabCondition.Daylight, 0);
            View("10-lod1", whole, crown, 62, TreeLabCondition.Daylight, 1);
            View("11-lod2", whole, crown, 62, TreeLabCondition.Daylight, 2);
            View("12-autumn", whole, crown, 62, TreeLabCondition.Daylight, 0, SycamoreSeason.Autumn);
            View("13-winter", whole, crown, 62, TreeLabCondition.Overcast, 0, SycamoreSeason.Winter);
            View("14-spring", whole, crown, 62, TreeLabCondition.Daylight, 0, SycamoreSeason.Spring);
            View("15-leaf", twig + Point(0.71f, -0.43f, 0.19f), twig, 49, TreeLabCondition.Overcast, 0);
            View("16-wind", whole, crown, 62, TreeLabCondition.Daylight, 0, wind: Point(14, 3, 0));
            var bench = View("Benchmark", Point(0, -29, 6.1f), Point(0, 8, 11), 76, TreeLabCondition.Daylight, -1, record: false);

            var runner = host.AddComponent<TreeLaboratoryRun>();
            runner.Configure(diagnostic, exploration, lighting, tree, poses.ToArray(), bench);
            runner.ConfigureAdditionalSubject("-evoria-sycamore-lab", Array.Empty<GameObject>(),
                Library.Find(tree, "Anchor_Maple_Stem"), Library.Find(tree, "Anchor_Maple_Root"), null, null);
            var probe = host.AddComponent<SycamoreLaboratoryProbe>();
            probe.Configure(tree.GetComponent<SycamoreEnvironment>(), runner, states.ToArray(),
                Library.Load<GameObject>(Library.Root + "/Prefabs/SYCAMORE_SAMARAS_FALL.prefab"));
        }
    }
}
