using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using Evoria.Exploration;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.Trees.Editor
{
    internal static class TreeLaboratoryBuilder
    {
        private const string AssetRoot = "Assets/_Project/Environment/Trees";
        private const string TreeId = "TREE_OAK_HERO_01";
        private const string TreeModel = AssetRoot + "/" + TreeId + ".fbx";
        private const string LabModel = AssetRoot + "/TreeLaboratory_Set.fbx";
        private const string PrefabPath = AssetRoot + "/" + TreeId + ".prefab";
        private const string ProfilePath = AssetRoot + "/TreeLaboratoryVolume.asset";
        private const string ScenePath = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string FoundationScene = "Assets/_Project/Scenes/L_PrototypeValley.unity";
        private const string FoundationVolume = "Assets/_Project/Settings/PrototypeValleyVolume.asset";

        [MenuItem("Evoria/Tree Laboratory/Import Oak and Create Laboratory")]
        public static void Create()
        {
            if (!File.Exists(TreeModel) || !File.Exists(LabModel))
                throw new FileNotFoundException("Stage the Blender FBX files under " + AssetRoot);

            ConfigureImports();
            var profile = DiffusionProfile();
            var materials = Materials(profile);
            var prefab = CreatePrefab(Load<GameObject>(TreeModel), materials);
            if (AssetDatabase.LoadAssetAtPath<SceneAsset>(ScenePath) == null || Environment.GetCommandLineArgs().Contains("-tree-lab-refresh-scene"))
                CreateScene(prefab, Load<GameObject>(LabModel), materials, profile);
            AssetDatabase.SaveAssets();
            Validate();
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void ConfigureImports()
        {
            foreach (string path in new[] { TreeModel, LabModel })
            {
                var importer = (ModelImporter)AssetImporter.GetAtPath(path);
                importer.globalScale = 1f;
                importer.useFileScale = true;
                importer.bakeAxisConversion = true;
                importer.preserveHierarchy = true;
                importer.importNormals = ModelImporterNormals.Import;
                importer.importTangents = ModelImporterTangents.CalculateMikk;
                importer.importAnimation = false;
                importer.importCameras = false;
                importer.importLights = false;
                importer.meshCompression = ModelImporterMeshCompression.Off;
                importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                importer.SaveAndReimport();
            }

            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { AssetRoot + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                bool isColor = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool clip = name == "T_Oak_Leaf_BaseColor";
                importer.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = isColor;
                importer.alphaSource = isColor && !clip ? TextureImporterAlphaSource.None : TextureImporterAlphaSource.FromInput;
                importer.alphaIsTransparency = clip;
                importer.mipmapEnabled = true;
                importer.mipMapsPreserveCoverage = clip;
                importer.alphaTestReferenceValue = 0.42f;
                importer.wrapMode = name.StartsWith("T_Oak_Leaf_", StringComparison.Ordinal) ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.anisoLevel = 8;
                importer.filterMode = FilterMode.Trilinear;
                importer.maxTextureSize = name == "T_Oak_Bark_BaseColor" ? 4096 : 2048;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                importer.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings DiffusionProfile()
        {
            const string path = AssetRoot + "/DP_OakLeaf.asset";
            var settings = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (settings != null)
                return settings;

            settings = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
            settings.scatteringDistance = new Color(0.24f, 0.56f, 0.12f);
            settings.transmissionTint = new Color(0.34f, 0.63f, 0.14f);
            AssetDatabase.CreateAsset(settings, path);
            AssetDatabase.SaveAssets();
            return settings;
        }

        private static Dictionary<string, Material> Materials(DiffusionProfileSettings diffusion)
        {
            var result = new Dictionary<string, Material>();
            var shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit shader is unavailable.");
            foreach (var config in new (string name, string textures, bool twoSided, bool clip, bool transmission, float normal)[]
            {
                ("Bark", "Oak_Bark", false, false, false, 0.92f),
                ("Heartwood", "Oak_Heartwood", false, false, false, 0.78f),
                ("LeafBlade", "Oak_Leaf", true, true, true, 0.68f),
                ("LeafSpray", "Oak_Leaf", true, true, true, 0.66f),
                ("Moss", "Oak_Habitat", true, false, false, 0.63f),
                ("Lichen", "Oak_Habitat", true, false, false, 0.58f),
                ("Bracket", "Oak_Habitat", true, false, false, 0.68f),
                ("Litter", "Oak_Leaf", true, true, false, 0.59f),
                ("Ground", "Lab_Ground", false, false, false, 0.72f),
            })
            {
                string path = $"{AssetRoot}/Materials/M_{config.textures}_{config.name}.mat";
                var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (mat == null)
                {
                    Directory.CreateDirectory(Path.GetDirectoryName(path));
                    AssetDatabase.Refresh();
                    mat = new Material(shader);
                    AssetDatabase.CreateAsset(mat, path);
                }

                string color = $"{AssetRoot}/Textures/T_{config.textures}_BaseColor";
                mat.SetTexture("_BaseColorMap", Load<Texture2D>(color + (File.Exists(color + ".jpg") ? ".jpg" : ".png")));
                mat.SetTexture("_NormalMap", Load<Texture2D>($"{AssetRoot}/Textures/T_{config.textures}_Normal.png"));
                mat.SetTexture("_MaskMap", Load<Texture2D>($"{AssetRoot}/Textures/T_{config.textures}_Mask.png"));
                mat.SetFloat("_NormalScale", config.normal);
                mat.SetFloat("_Metallic", 0f);
                mat.SetFloat("_DoubleSidedEnable", config.twoSided ? 1f : 0f);
                mat.SetFloat("_DoubleSidedNormalMode", 1f);
                mat.SetFloat("_AlphaCutoffEnable", config.clip ? 1f : 0f);
                mat.SetFloat("_AlphaCutoff", 0.42f);
                mat.SetFloat("_UseShadowThreshold", 0f);
                mat.SetFloat("_EnableGeometricSpecularAA", 1f);
                if (config.transmission)
                {
                    mat.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    mat.SetTexture("_ThicknessMap", Load<Texture2D>($"{AssetRoot}/Textures/T_Oak_Leaf_Thickness.png"));
                    mat.SetVector("_ThicknessRemap", new Vector4(0.08f, 0.55f, 0f, 0f));
                    HDMaterial.SetDiffusionProfile(mat, diffusion);
                }
                mat.enableInstancing = true;
                HDMaterial.ValidateMaterial(mat);
                EditorUtility.SetDirty(mat);
                result.Add(config.name, mat);
            }
            return result;
        }

        private static GameObject CreatePrefab(GameObject model, Dictionary<string, Material> materials)
        {
            var preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject(TreeId);
                SceneManager.MoveGameObjectToScene(root, preview);
                var native = InstantiateModel(model, preview, materials);
                native.name = "Visuals and Anchors";
                native.transform.SetParent(root.transform, false);
                var colliderNode = Find(native, "COL_Oak_Wood").gameObject;
                AttachCollider(colliderNode, colliderOnly: true);
                var renderers = native.GetComponentsInChildren<Renderer>();
                var lods = new LOD[4];
                float[] thresholds = { 0.72f, 0.34f, 0.143f, 0.019f };
                for (int index = 0; index < lods.Length; index++)
                {
                    string suffix = $"_LOD{index}";
                    var group = renderers.Where(r => r.name.EndsWith(suffix, StringComparison.Ordinal)).ToArray();
                    if (group.Length < 3)
                        throw new InvalidOperationException($"Missing renderers for LOD {index}.");
                    lods[index] = new LOD(thresholds[index], group) { fadeTransitionWidth = 0.12f };
                }
                var groupLod = root.AddComponent<LODGroup>();
                groupLod.fadeMode = LODFadeMode.CrossFade;
                groupLod.animateCrossFading = false;
                groupLod.SetLODs(lods);
                groupLod.RecalculateBounds();

                var habitatRoot = new GameObject("Optional Microhabitats");
                SceneManager.MoveGameObjectToScene(habitatRoot, preview);
                habitatRoot.transform.SetParent(root.transform, false);
                var optional = new[] { "Oak_Bryophytes", "Oak_LichenThalli", "Oak_BracketFungi" }
                    .Select(name => Find(native, name).GetComponent<Renderer>()).ToArray();
                foreach (var renderer in optional)
                    renderer.transform.SetParent(habitatRoot.transform, true);
                var habitatLod = habitatRoot.AddComponent<LODGroup>();
                habitatLod.fadeMode = LODFadeMode.CrossFade;
                habitatLod.SetLODs(new[] { new LOD(0.19f, optional) { fadeTransitionWidth = 0.17f } });
                habitatLod.RecalculateBounds();

                return PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) ?? throw new IOException("Could not save oak prefab.");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static GameObject InstantiateModel(GameObject model, Scene target, Dictionary<string, Material> materials)
        {
            var instance = (GameObject)PrefabUtility.InstantiatePrefab(model, target);
            PrefabUtility.UnpackPrefabInstance(instance, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            foreach (var group in instance.GetComponentsInChildren<LODGroup>())
                Object.DestroyImmediate(group);
            foreach (var renderer in instance.GetComponentsInChildren<Renderer>())
            {
                var authored = renderer.sharedMaterials;
                for (int i = 0; i < authored.Length; i++)
                {
                    string id = authored[i] != null ? authored[i].name : "<null>";
                    if (!materials.TryGetValue(id, out var material))
                        throw new InvalidOperationException($"Unknown FBX material '{id}' on {renderer.name}.");
                    authored[i] = material;
                }
                renderer.sharedMaterials = authored;
            }
            return instance;
        }

        private static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).FirstOrDefault(t => t.name == name)
            ?? throw new InvalidOperationException($"Missing '{name}' in '{root.name}'.");

        private static void AttachCollider(GameObject gameObject, bool colliderOnly)
        {
            var filter = gameObject.GetComponent<MeshFilter>();
            var collider = gameObject.AddComponent<MeshCollider>();
            collider.sharedMesh = filter.sharedMesh;
            if (!colliderOnly)
                return;
            Object.DestroyImmediate(gameObject.GetComponent<MeshRenderer>());
            Object.DestroyImmediate(filter);
        }

        private static VolumeProfile CreateVolume(DiffusionProfileSettings diffusion)
        {
            var profile = AssetDatabase.LoadAssetAtPath<VolumeProfile>(ProfilePath);
            if (profile == null)
            {
                profile = ScriptableObject.CreateInstance<VolumeProfile>();
                AssetDatabase.CreateAsset(profile, ProfilePath);
                foreach (var original in Load<VolumeProfile>(FoundationVolume).components)
                {
                    var component = Object.Instantiate(original);
                    component.name = original.name;
                    profile.components.Add(component);
                    AssetDatabase.AddObjectToAsset(component, profile);
                }
                var profiles = profile.Add<DiffusionProfileList>(true);
                profiles.diffusionProfiles.Override(new[] { diffusion });
                AssetDatabase.AddObjectToAsset(profiles, profile);
            }
            if (profile.TryGet(out PhysicallyBasedSky sky))
            {
                sky.skyIntensityMode.Override(SkyIntensityMode.Exposure);
                EditorUtility.SetDirty(sky);
            }
            if (profile.TryGet(out MotionBlur motionBlur))
            {
                motionBlur.active = true;
                motionBlur.intensity.Override(0f);
                EditorUtility.SetDirty(motionBlur);
            }
            EditorUtility.SetDirty(profile);
            return profile;
        }

        private static void CreateScene(GameObject prefab, GameObject setModel, Dictionary<string, Material> materials, DiffusionProfileSettings diffusion)
        {
            Scene previous = SceneManager.GetActiveScene();
            if (Application.isBatchMode && string.IsNullOrEmpty(previous.path))
                previous = EditorSceneManager.OpenScene(FoundationScene, OpenSceneMode.Single);
            Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            SceneManager.SetActiveScene(scene);
            try
            {
                var oak = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                var set = InstantiateModel(setModel, scene, materials);
                AttachCollider(Find(set, "TreeLaboratory_Ground").gameObject, colliderOnly: false);
                var marker = Find(set, "UnitReference_1m");
                marker.position -= Find(set, "Axis_Right").position * 3f;
                marker.gameObject.SetActive(false);
                Vector3 front = Find(set, "Axis_Front").position.normalized;
                Vector3 right = Find(set, "Axis_Right").position.normalized;
                Vector3 Point(float x, float y, float z) => right * x - front * y + Vector3.up * z;

                var rig = CopyRig(scene);
                var exploration = rig.GetComponentInChildren<Camera>();
                rig.transform.SetPositionAndRotation(Point(5.6f, -10f, 0.3f), Quaternion.LookRotation(Vector3.ProjectOnPlane(-Point(5.6f, -10f, 0f), Vector3.up)));
                exploration.transform.localRotation = Quaternion.Euler(-13f, 0, 0);

                var sun = new GameObject("Laboratory Sun").AddComponent<Light>();
                sun.type = LightType.Directional;
                sun.lightUnit = LightUnit.Lux;
                sun.shadows = LightShadows.Soft;
                sun.gameObject.AddComponent<HDAdditionalLightData>();
                RenderSettings.sun = sun;
                var volume = new GameObject("Laboratory Global Volume").AddComponent<Volume>();
                volume.isGlobal = true;
                volume.priority = 20f;
                volume.sharedProfile = CreateVolume(diffusion);
                var scenario = new GameObject("Laboratory Conditions").AddComponent<TreeLaboratoryLighting>();
                scenario.Configure(sun, volume, oak.GetComponentsInChildren<Renderer>().Where(r => r.name.Contains("FusedWood")).ToArray(),
                    Mathf.Atan2(front.x, front.z) * Mathf.Rad2Deg);
                scenario.SetCondition(TreeLabCondition.Daylight);

                var diagnostics = new GameObject("Laboratory Diagnostics");
                var captureCamera = new GameObject("Reference Camera").AddComponent<Camera>();
                captureCamera.transform.SetParent(diagnostics.transform);
                captureCamera.nearClipPlane = 0.035f;
                captureCamera.farClipPlane = 420f;
                captureCamera.allowDynamicResolution = false;
                captureCamera.gameObject.AddComponent<HDAdditionalCameraData>().antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
                captureCamera.enabled = false;

                TreeLaboratoryRun.Pose View(string name, Vector3 eye, Vector3 target, float fov, TreeLabCondition condition, int lod = -1)
                {
                    var pose = new GameObject(name).transform;
                    pose.SetParent(diagnostics.transform);
                    eye = Point(eye.x, eye.y, eye.z);
                    target = Point(target.x, target.y, target.z);
                    pose.SetPositionAndRotation(eye, Quaternion.LookRotation(target - eye));
                    return new TreeLaboratoryRun.Pose { transform = pose, horizontalFov = fov, condition = condition, forcedLod = lod };
                }

                var daylight = View("01-daylight", new Vector3(30, -34, 8.7f), new Vector3(0, 0, 10.5f), 55, TreeLabCondition.Daylight, 0);
                var poses = new[]
                {
                    daylight,
                    View("02-roots", new Vector3(-4.55f, -4.2f, 1.65f), new Vector3(-1.08f, -1, 0.42f), 49, TreeLabCondition.Daylight),
                    View("03-hollow", new Vector3(0.90f, -3.18f, 1.58f), new Vector3(-0.08f, -0.90f, 1.25f), 48, TreeLabCondition.Overcast),
                    View("04-backlight", new Vector3(2.7f, -7.1f, 1.65f), new Vector3(-2.3f, -2.2f, 8.3f), 75, TreeLabCondition.Backlight),
                    View("05-dawn", new Vector3(30, -34, 8.7f), new Vector3(0, 0, 10.5f), 55, TreeLabCondition.Dawn, 1),
                    View("06-wet", new Vector3(-4.55f, -4.2f, 1.65f), new Vector3(-1.08f, -1, 0.42f), 49, TreeLabCondition.WetSurfaces),
                    View("07-night", new Vector3(21, -31, 6.5f), new Vector3(0, 0, 10.5f), 65, TreeLabCondition.Night),
                    View("08-lod0", new Vector3(11, -43, 9), new Vector3(0, 0, 11), 54, TreeLabCondition.Daylight, 0),
                    View("09-lod1", new Vector3(11, -43, 9), new Vector3(0, 0, 11), 54, TreeLabCondition.Daylight, 1),
                    View("10-lod2", new Vector3(11, -43, 9), new Vector3(0, 0, 11), 54, TreeLabCondition.Daylight, 2),
                    View("11-lod3", new Vector3(11, -43, 9), new Vector3(0, 0, 11), 54, TreeLabCondition.Daylight, 3),
                };
                var field = View("Benchmark", new Vector3(0, -28, 6.2f), new Vector3(0, 6, 10.5f), 76, TreeLabCondition.Daylight);
                diagnostics.AddComponent<TreeLaboratoryRun>().Configure(captureCamera, exploration, scenario, oak, poses, field.transform);

                EditorUtility.SetDirty(volume.sharedProfile);
                if (!EditorSceneManager.SaveScene(scene, ScenePath))
                    throw new IOException("Could not save TreeLaboratory.");
            }
            finally
            {
                if (previous.IsValid() && previous.isLoaded)
                    SceneManager.SetActiveScene(previous);
                EditorSceneManager.CloseScene(scene, true);
            }
        }

        private static GameObject CopyRig(Scene target)
        {
            Scene foundation = SceneManager.GetSceneByPath(FoundationScene);
            bool alreadyOpen = foundation.IsValid() && foundation.isLoaded;
            if (!alreadyOpen)
                foundation = EditorSceneManager.OpenScene(FoundationScene, OpenSceneMode.Additive);
            try
            {
                var source = foundation.GetRootGameObjects().Single(root => root.GetComponent<ExplorationCamera>() != null);
                var rig = Object.Instantiate(source);
                rig.name = "Exploration Rig";
                SceneManager.MoveGameObjectToScene(rig, target);
                return rig;
            }
            finally
            {
                if (!alreadyOpen)
                    EditorSceneManager.CloseScene(foundation, true);
                SceneManager.SetActiveScene(target);
            }
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Oak Import")]
        public static void Validate()
        {
            var prefab = Load<GameObject>(PrefabPath);
            var unit = Find(Load<GameObject>(LabModel), "UnitReference_1m");
            var reference = unit.GetComponent<MeshRenderer>().bounds.size;
            if (Mathf.Abs(reference.y - 1f) > 0.002f || Mathf.Abs(reference.x - 0.248f) > 0.002f || Mathf.Abs(reference.z - 0.17f) > 0.002f)
                throw new InvalidOperationException($"FBX scale or axis mismatch: {reference.ToString("F4", CultureInfo.InvariantCulture)}");

            var lods = prefab.GetComponent<LODGroup>().GetLODs();
            if (lods.Length != 4 || prefab.GetComponentInChildren<MeshCollider>()?.sharedMesh == null)
                throw new InvalidOperationException("Incomplete oak prefab.");

            Bounds bounds = lods[0].renderers[0].bounds;
            foreach (var renderer in lods[0].renderers)
                bounds.Encapsulate(renderer.bounds);
            if (bounds.max.y < 20f || bounds.max.y > 25f || Find(prefab, "Anchor_Ground").position.magnitude > 0.002f)
                throw new InvalidOperationException($"Incorrect oak height or anchor: {bounds}");

            long previousCount = long.MaxValue;
            long largestVertexBuffer = 0;
            string largestMesh = "";
            for (int index = 0; index < lods.Length; index++)
            {
                long triangles = 0;
                foreach (var renderer in lods[index].renderers)
                {
                    if (renderer.sharedMaterials.Any(mat => mat == null || mat.shader.name != "HDRP/Lit"))
                        throw new InvalidOperationException("Expected a HDRP/Lit material on " + renderer.name);
                    Mesh mesh = renderer.GetComponent<MeshFilter>().sharedMesh;
                    if (!mesh.HasVertexAttribute(VertexAttribute.Color) || !mesh.HasVertexAttribute(VertexAttribute.TexCoord0)
                        || !mesh.HasVertexAttribute(VertexAttribute.Normal) || !mesh.HasVertexAttribute(VertexAttribute.Tangent))
                        throw new InvalidOperationException("Missing vertex channel on " + renderer.name);
                    Color32[] colors = mesh.colors32;
                    if (colors.Length != mesh.vertexCount || !colors.Any(color => color.r > 0 && color.b > 0))
                        throw new InvalidOperationException("Incorrect wind weight or phase on " + renderer.name);
                    for (int stream = 0; stream < mesh.vertexBufferCount; stream++)
                    {
                        long size = (long)mesh.vertexCount * mesh.GetVertexBufferStride(stream);
                        if (size > largestVertexBuffer)
                        {
                            largestVertexBuffer = size;
                            largestMesh = mesh.name;
                        }
                    }
                    for (int i = 0; i < mesh.subMeshCount; i++)
                        triangles += mesh.GetIndexCount(i) / 3;
                }
                if (triangles >= previousCount)
                    throw new InvalidOperationException("LOD triangle counts must decline.");
                previousCount = triangles;
                Debug.Log($"TreeLab LOD{index}: {triangles} triangles, {lods[index].renderers.Length} renderers.");
            }
            Debug.Log($"TreeLab import: 1 m scale passed, {bounds.max.y:F3} m tall, bounds {bounds.size.ToString("F3")}. Pivot, UVs, tangents and wind colors present.");
            Debug.Log($"TreeLab largest vertex buffer: {largestMesh}, {largestVertexBuffer} bytes.");
            var dependencies = AssetDatabase.GetDependencies(PrefabPath, true);
            var importedTextures = dependencies.Where(path => path.StartsWith(AssetRoot + "/Textures/T_Oak_", StringComparison.Ordinal))
                .Select(Load<Texture2D>).ToArray();
            long residentBytes = importedTextures.Sum(UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong);
            Debug.Log($"TreeLab oak textures: {importedTextures.Length} shared textures, {residentBytes} bytes Unity editor runtime size.");
        }

        public static void BuildPlayer()
        {
            if (AssetDatabase.LoadAssetAtPath<SceneAsset>(ScenePath) == null)
                throw new InvalidOperationException("Create TreeLaboratory before building the diagnostic Player.");
            string[] args = Environment.GetCommandLineArgs();
            int where = Array.IndexOf(args, "-tree-lab-build-path");
            if (where < 0 || where + 1 >= args.Length)
                throw new ArgumentException("Specify -tree-lab-build-path <path/to/TreeLaboratory.exe>.");
            string output = Path.GetFullPath(args[where + 1]);
            Directory.CreateDirectory(Path.GetDirectoryName(output));
            bool previous = PlayerSettings.enableFrameTimingStats;
            try
            {
                PlayerSettings.enableFrameTimingStats = true;
                var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { ScenePath },
                    locationPathName = output,
                    options = BuildOptions.Development,
                    target = BuildTarget.StandaloneWindows64,
                });
                if (report.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException("Windows laboratory build failed: " + report.summary.result);
                Debug.Log($"TreeLab Windows Player built: {report.summary.totalSize} bytes, {output}");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = previous;
            }
        }
    }
}
