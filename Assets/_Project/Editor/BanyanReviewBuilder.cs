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

namespace Evoria.Trees.Editor
{
    internal static class BanyanReviewBuilder
    {
        private const string TreeAssets = "Assets/_Project/Environment/Trees";

        public static void BuildPlayer()
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int pathIndex = Array.IndexOf(args, "-evoria-banyan-build");
            if (pathIndex < 0 || pathIndex + 1 == args.Length)
                throw new ArgumentException("Specify -evoria-banyan-build followed by the Windows Player path.");
            string output = Path.GetFullPath(args[pathIndex + 1]);
            Directory.CreateDirectory(Path.GetDirectoryName(output));
            Scene previous = SceneManager.GetActiveScene();
            Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            string scenePath = AssetDatabase.GenerateUniqueAssetPath(BanyanLibraryBuilder.Root + "/BanyanReviewBuild.unity");
            string soilPath = AssetDatabase.GenerateUniqueAssetPath(Path.ChangeExtension(scenePath, ".asset"));
            bool timing = PlayerSettings.enableFrameTimingStats;
            try
            {
                SceneManager.SetActiveScene(scene);
                Prepare(scene, soilPath);
                if (!EditorSceneManager.SaveScene(scene, scenePath))
                    throw new IOException("Unable to save the temporary independent test scene.");
                PlayerSettings.enableFrameTimingStats = true;
                BuildReport report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { scenePath },
                    locationPathName = output,
                    options = BuildOptions.Development,
                    target = BuildTarget.StandaloneWindows64,
                });
                if (report.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException($"Banyan player build result: {report.summary.result}");
                Debug.Log($"Banyan Player built: {report.summary.totalSize} bytes, {output}.");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = timing;
                if (previous.IsValid() && previous.isLoaded)
                    SceneManager.SetActiveScene(previous);
                EditorSceneManager.CloseScene(scene, true);
                AssetDatabase.DeleteAsset(scenePath);
                AssetDatabase.DeleteAsset(soilPath);
            }
        }

        private static void Prepare(Scene scene, string soilPath)
        {
            var prefab = BanyanLibraryBuilder.Load<GameObject>(BanyanLibraryBuilder.PrefabPath);
            var subject = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
            var banyan = subject.GetComponent<BanyanEnvironment>();
            if (subject.transform.localPosition != Vector3.zero || subject.transform.localScale != Vector3.one)
                throw new InvalidOperationException("The independent prefab must land on the world origin at scale 1.");
            Vector3 right = BanyanLibraryBuilder.Find(subject, "Axis_Right").position.normalized;
            Vector3 front = BanyanLibraryBuilder.Find(subject, "Axis_Front").position.normalized;
            if (Mathf.Abs(Vector3.Dot(right, front)) > .001f)
                throw new InvalidOperationException("Invalid FBX placement axes.");
            Vector3 Point(float x, float y, float z) => right * x - front * y + Vector3.up * z;

            var ground = CreateGround(soilPath);
            var sun = BanyanLibraryBuilder.InScene("Laboratory Sun", scene).AddComponent<Light>();
            sun.type = LightType.Directional;
            sun.lightUnit = LightUnit.Lux;
            sun.shadows = LightShadows.Soft;
            sun.gameObject.AddComponent<HDAdditionalLightData>();
            RenderSettings.sun = sun;
            var volume = BanyanLibraryBuilder.InScene("Laboratory Global Volume", scene).AddComponent<Volume>();
            volume.isGlobal = true;
            volume.priority = 20;
            volume.sharedProfile = BanyanLibraryBuilder.Load<VolumeProfile>(TreeAssets + "/TreeLaboratoryVolume.asset");
            var conditions = BanyanLibraryBuilder.InScene("Laboratory Conditions", scene).AddComponent<TreeLaboratoryLighting>();
            conditions.Configure(sun, volume, Array.Empty<Renderer>(), Mathf.Atan2(front.x, front.z) * Mathf.Rad2Deg);

            var diagnostics = BanyanLibraryBuilder.InScene("Banyan Laboratory Diagnostics", scene);
            var camera = BanyanLibraryBuilder.InScene("Banyan HDRP Camera", scene).AddComponent<Camera>();
            camera.transform.SetParent(diagnostics.transform);
            camera.nearClipPlane = .022f;
            camera.farClipPlane = 750;
            camera.allowDynamicResolution = false;
            camera.enabled = false;
            camera.gameObject.AddComponent<HDAdditionalCameraData>().antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
            Camera display = BanyanLibraryBuilder.InScene("Review Window", scene).AddComponent<Camera>();
            display.cullingMask = 0;
            display.clearFlags = CameraClearFlags.SolidColor;
            display.backgroundColor = Color.black;
            display.gameObject.AddComponent<HDAdditionalCameraData>().volumeLayerMask = 0;

            var poses = new List<TreeLaboratoryRun.Pose>();
            TreeLaboratoryRun.Pose Add(string name, Vector3 eye, Vector3 look, float horizontalFov, TreeLabCondition lighting, int lod = 0)
            {
                Transform marker = BanyanLibraryBuilder.InScene(name, scene).transform;
                marker.SetParent(diagnostics.transform);
                marker.SetPositionAndRotation(eye, Quaternion.LookRotation(look - eye));
                var pose = new TreeLaboratoryRun.Pose { transform = marker, horizontalFov = horizontalFov, condition = lighting, forcedLod = lod };
                poses.Add(pose);
                return pose;
            }

            void Macro(string name, string key, float fov, TreeLabCondition light) =>
                Add(name, BanyanLibraryBuilder.Find(subject, $"Review_{key}_Eye").position,
                    BanyanLibraryBuilder.Find(subject, $"Review_{key}_Look").position, fov, light);

            Vector3 whole = Point(26.9f, -37, 12.6f);
            Vector3 look = Point(.2f, -.6f, 9.12f);
            Vector3 gallery = Point(10.3f, -9.1f, 1.70f);
            Vector3 galleryLook = Point(-1.4f, 1.9f, 5.8f);
            Add("01-hero", whole, look, 57f, TreeLabCondition.Daylight);
            Add("02-gallery", gallery, galleryLook, 76f, TreeLabCondition.Daylight);
            Add("03-roots", Point(1.40f, -2.97f, 1.02f), Point(.77f, -.95f, .46f), 71f, TreeLabCondition.Overcast);
            Macro("04-bark-20cm", "Bark", 40, TreeLabCondition.Daylight);
            Macro("05-figs-50cm", "Figs", 39, TreeLabCondition.Overcast);
            Macro("06-leaf-reverse", "Reverse", 39, TreeLabCondition.Backlight);
            Macro("07-veins-20cm", "Veins", 33, TreeLabCondition.Overcast);
            Add("08-monsoon", gallery, galleryLook, 76f, TreeLabCondition.WetSurfaces);
            Add("09-dry-stress", whole, look, 57f, TreeLabCondition.Daylight);
            Add("10-dusk", whole, look, 57f, TreeLabCondition.Dusk);
            Add("11-night", gallery, galleryLook, 76f, TreeLabCondition.Night);
            for (int i = 0; i < 3; i++)
                Add($"12-lod{i}", whole, look, 57f, TreeLabCondition.Daylight, i);
            var field = Add("Benchmark", new Vector3(-7, 11, -51), new Vector3(0, 9, 18), 72, TreeLabCondition.Daylight, -1);
            poses.Remove(field);
            diagnostics.AddComponent<BanyanLaboratoryRun>().Configure(camera, banyan, ground, conditions, field.transform, poses.ToArray());
        }

        private static Collider CreateGround(string meshPath)
        {
            const float width = 880;
            var ground = GameObject.CreatePrimitive(PrimitiveType.Quad);
            ground.name = "Independent level soil";
            ground.transform.rotation = Quaternion.Euler(90f, 0f, 0f);
            ground.transform.localScale = new Vector3(width, width, 1);
            var source = BanyanLibraryBuilder.Load<Material>(TreeAssets + "/Materials/M_Lab_Ground_Ground.mat");
            ground.GetComponent<MeshRenderer>().sharedMaterial = source;
            var mesh = new Mesh { name = "Soil reference plane at 1 texel-scale tile per metre" };
            mesh.vertices = new[] { new Vector3(-.5f, -.5f, 0), new Vector3(.5f, -.5f, 0), new Vector3(-.5f, .5f, 0), new Vector3(.5f, .5f, 0) };
            mesh.uv = new[] { Vector2.zero, new Vector2(width, 0), new Vector2(0, width), Vector2.one * width };
            mesh.triangles = new[] { 0, 2, 1, 1, 2, 3 };
            mesh.RecalculateNormals();
            mesh.RecalculateTangents();
            AssetDatabase.CreateAsset(mesh, meshPath);
            ground.GetComponent<MeshFilter>().sharedMesh = mesh;
            var collider = ground.GetComponent<MeshCollider>();
            collider.sharedMesh = mesh;
            return collider;
        }
    }
}
