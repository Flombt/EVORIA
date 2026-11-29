using System;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using Evoria.Trees;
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
    internal static class OliveLibraryBuilder
    {
        private const string Library = "Assets/_Project/Environment/Trees";
        private const string Root = Library + "/Oleaceae/Olea/europaea";
        private const string Id = "TREE_OLIVE_HERO_01";
        private const string MainModel = Root + "/" + Id + ".fbx";
        private const string PartsModel = Root + "/Olive_Accessories.fbx";
        private const string Prefab = Root + "/" + Id + ".prefab";
        private const string Lab = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string ReviewScene = "Assets/_Project/Scenes/OliveReviewBuild.unity";
        private static readonly float[] Thresholds = { 0.59f, 0.30f, 0.043f };
        private static readonly string[] Materials =
        {
            "OliveBark", "OliveHeartwood", "OliveLeaf", "OliveLeafDistant", "OliveSpray", "OliveYoungWood",
            "OliveGreenFruit", "OliveVeraison", "OliveRipeFruit", "OlivePetal", "OlivePollen", "OlivePit",
            "OliveLichenGrey", "OliveLichenOchre", "OliveMoss"
        };

        [MenuItem("Evoria/Tree Laboratory/Import Veteran Olive")]
        public static void Import()
        {
            Load<GameObject>(MainModel);
            Load<GameObject>(PartsModel);
            ConfigureTextures();
            if (!AssetDatabase.IsValidFolder(Root + "/Materials"))
                AssetDatabase.CreateFolder(Root, "Materials");
            var diffusion = CreateDiffusionProfile();
            foreach (string name in Materials)
                CreateMaterial(name, diffusion);
            ConfigureModel(MainModel, true);
            ConfigureModel(PartsModel, false);
            var prefab = CreatePrefab();
            CreateAccessoryPrefabs();
            Validate();
            RegisterDiffusionProfile(diffusion);
            if (!System.Environment.GetCommandLineArgs().Contains("-olive-independent-only"))
                PlaceInLaboratory(prefab);
            AssetDatabase.SaveAssets();
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static string MaterialPath(string label) => $"{Root}/Materials/M_{label}.mat";

        private static void ConfigureTextures()
        {
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var texture = (TextureImporter)AssetImporter.GetAtPath(path);
                bool normal = name.EndsWith("_Normal", StringComparison.Ordinal);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool clip = name == "T_Olive_Spray_BaseColor";
                texture.textureType = normal ? TextureImporterType.NormalMap : TextureImporterType.Default;
                texture.sRGBTexture = color;
                texture.alphaSource = clip || name.EndsWith("_Mask", StringComparison.Ordinal) || name.EndsWith("_Detail", StringComparison.Ordinal)
                    ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                texture.alphaIsTransparency = clip;
                texture.mipmapEnabled = true;
                texture.mipMapsPreserveCoverage = clip;
                texture.alphaTestReferenceValue = 0.40f;
                texture.wrapMode = name.StartsWith("T_Olive_Leaf_", StringComparison.Ordinal) || clip
                    ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                texture.anisoLevel = 8;
                texture.filterMode = FilterMode.Trilinear;
                texture.maxTextureSize = 2048;
                texture.textureCompression = TextureImporterCompression.CompressedHQ;
                texture.SaveAndReimport();
            }
        }

        private static void ConfigureModel(string path, bool skinned)
        {
            var model = (ModelImporter)AssetImporter.GetAtPath(path);
            model.globalScale = 1f;
            model.useFileScale = true;
            model.bakeAxisConversion = true;
            model.preserveHierarchy = true;
            model.animationType = skinned ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
            model.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
            model.optimizeGameObjects = false;
            model.importAnimation = false;
            model.importCameras = false;
            model.importLights = false;
            model.importNormals = ModelImporterNormals.Import;
            model.importTangents = ModelImporterTangents.CalculateMikk;
            model.meshCompression = ModelImporterMeshCompression.Off;
            model.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            foreach (string label in Materials)
                model.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), label), Load<Material>(MaterialPath(label)));
            model.SaveAndReimport();
        }

        private static DiffusionProfileSettings CreateDiffusionProfile()
        {
            const string path = Root + "/DP_OliveLeaf.asset";
            var profile = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (profile == null)
            {
                profile = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(profile, path);
            }
            profile.scatteringDistance = new Color(0.25f, 0.44f, 0.16f);
            profile.transmissionTint = new Color(0.58f, 0.70f, 0.36f);
            EditorUtility.SetDirty(profile);
            AssetDatabase.SaveAssets();
            return profile;
        }

        private static void RegisterDiffusionProfile(DiffusionProfileSettings profile)
        {
            var defaultSettings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            VolumeProfile volume = defaultSettings?.volumeProfile;
            if (volume == null)
                throw new InvalidOperationException("The HDRP project has no default Volume Profile.");
            if (!volume.TryGet(out DiffusionProfileList list))
            {
                list = volume.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, volume);
                EditorUtility.SetDirty(volume);
            }
            var current = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (current.Contains(profile))
                return;
            if (current.Count(item => item != null) >= 15)
                throw new InvalidOperationException("HDRP has no free diffusion profile slot.");
            list.diffusionProfiles.Override(current.Where(entry => entry != null).Append(profile).ToArray());
            EditorUtility.SetDirty(list);
        }

        private static void CreateMaterial(string label, DiffusionProfileSettings profile)
        {
            string path = MaterialPath(label);
            var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (mat == null)
            {
                var lit = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
                mat = new Material(lit);
                AssetDatabase.CreateAsset(mat, path);
            }
            bool leaf = label is "OliveLeaf" or "OliveLeafDistant";
            bool clipped = label == "OliveSpray";
            bool twoSided = clipped || label is "OliveLeafDistant" or "OliveMoss" or "OlivePetal";
            string maps = label switch
            {
                "OliveBark" => "Bark", "OliveHeartwood" => "Heartwood",
                "OliveLeaf" or "OliveLeafDistant" => "Leaf", "OliveSpray" => "Spray",
                "OliveGreenFruit" or "OliveVeraison" or "OliveRipeFruit" => "Fruit", _ => null,
            };
            Texture2D Map(string channel) => Load<Texture2D>($"{Root}/Textures/T_Olive_{maps}_{channel}.png");
            if (maps != null)
                mat.SetTexture("_BaseColorMap", Map("BaseColor"));
            if (maps != null && !clipped)
            {
                mat.SetTexture("_NormalMap", Map("Normal"));
                if (maps != "Fruit")
                    mat.SetTexture("_MaskMap", Map("Mask"));
                mat.SetFloat("_NormalScale", label is "OliveBark" or "OliveHeartwood" ? 0.75f : 0.57f);
            }
            if (maps is "Bark" or "Heartwood")
            {
                mat.SetTexture("_DetailMap", Load<Texture2D>($"{Root}/Textures/T_Olive_Bark_Detail.png"));
                mat.SetTextureScale("_DetailMap", new Vector2(4f, 4f));
                mat.SetFloat("_DetailAlbedoScale", 0.24f);
                mat.SetFloat("_DetailNormalScale", 0.59f);
                mat.SetFloat("_DetailSmoothnessScale", 0.13f);
            }
            var surface = label switch
            {
                "OliveYoungWood" => (new Color(0.125f, 0.098f, 0.051f), 0.28f),
                "OliveGreenFruit" => (new Color(0.208f, 0.230f, 0.068f), 0.63f),
                "OliveVeraison" => (new Color(0.091f, 0.038f, 0.052f), 0.60f),
                "OliveRipeFruit" => (new Color(0.034f, 0.021f, 0.033f), 0.60f),
                "OlivePetal" => (new Color(0.80f, 0.777f, 0.622f), 0.32f),
                "OlivePollen" => (new Color(0.531f, 0.327f, 0.082f), 0.27f),
                "OlivePit" => (new Color(0.224f, 0.151f, 0.085f), 0.19f),
                "OliveLichenGrey" => (new Color(0.218f, 0.239f, 0.200f), 0.11f),
                "OliveLichenOchre" => (new Color(0.311f, 0.174f, 0.049f), 0.12f),
                "OliveMoss" => (new Color(0.10f, 0.13f, 0.051f), 0.10f),
                _ => (Color.white, 0.34f)
            };
            mat.SetColor("_BaseColor", surface.Item1);
            mat.SetFloat("_Smoothness", surface.Item2);
            mat.SetFloat("_Metallic", 0f);
            mat.SetFloat("_DoubleSidedEnable", twoSided ? 1f : 0f);
            mat.SetFloat("_DoubleSidedNormalMode", 1f);
            mat.SetFloat("_AlphaCutoffEnable", clipped ? 1f : 0f);
            mat.SetFloat("_AlphaCutoff", 0.40f);
            mat.SetFloat("_EnableGeometricSpecularAA", 1f);
            if (leaf)
            {
                mat.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                mat.SetTexture("_ThicknessMap", Map("Thickness"));
                mat.SetVector("_ThicknessRemap", new Vector4(0.07f, 0.53f, 0f, 0f));
                HDMaterial.SetDiffusionProfile(mat, profile);
            }
            mat.doubleSidedGI = twoSided;
            mat.enableInstancing = true;
            HDMaterial.ValidateMaterial(mat);
            EditorUtility.SetDirty(mat);
        }

        private static GameObject CreatePrefab()
        {
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject(Id);
                SceneManager.MoveGameObjectToScene(root, scene);
                var body = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(MainModel), scene);
                PrefabUtility.UnpackPrefabInstance(body, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                body.name = "Meshes and Wind Hierarchy";
                body.transform.SetParent(root.transform, false);
                foreach (LODGroup group in body.GetComponentsInChildren<LODGroup>(true))
                    Object.DestroyImmediate(group);
                foreach (Animator animator in body.GetComponentsInChildren<Animator>(true))
                    Object.DestroyImmediate(animator);
                var marker = Find(body, "UnitReference_1m");
                if ((marker.GetComponent<Renderer>().bounds.size - Vector3.one).sqrMagnitude > 0.000025f)
                    throw new InvalidOperationException("The model reference cube is not 1 m on all axes.");
                Object.DestroyImmediate(marker.gameObject);

                Transform collision = new GameObject("Trunk and Structural Roots").transform;
                collision.SetParent(body.transform, false);
                foreach (var filter in body.GetComponentsInChildren<MeshFilter>(true))
                {
                    if (!filter.name.StartsWith("COL_Olive_", StringComparison.Ordinal))
                        continue;
                    filter.transform.SetParent(collision, true);
                    filter.gameObject.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                    Object.DestroyImmediate(filter.GetComponent<MeshRenderer>());
                    Object.DestroyImmediate(filter);
                }

                var habitats = new GameObject("Optional Microhabitats");
                habitats.transform.SetParent(root.transform, false);
                var habitatRenderers = body.GetComponentsInChildren<Renderer>(true)
                    .Where(r => r.name is "Olive_Lichen" or "Olive_MoistPocketMoss").ToArray();
                foreach (Renderer habitat in habitatRenderers)
                    habitat.transform.SetParent(habitats.transform, true);
                var habitatLod = habitats.AddComponent<LODGroup>();
                habitatLod.fadeMode = LODFadeMode.CrossFade;
                habitatLod.SetLODs(new[] { new LOD(0.19f, habitatRenderers) { fadeTransitionWidth = 0.18f } });
                habitatLod.RecalculateBounds();

                var renderers = body.GetComponentsInChildren<Renderer>(true);
                foreach (SkinnedMeshRenderer skin in renderers.OfType<SkinnedMeshRenderer>())
                {
                    var bounds = skin.localBounds;
                    bounds.Expand(0.90f);
                    skin.localBounds = bounds;
                    skin.skinnedMotionVectors = true;
                    skin.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    skin.quality = SkinQuality.Bone4;
                }
                var fruit = Find(body, "Olive_Fruiting").gameObject;
                var blooms = Find(body, "Olive_Flowering").gameObject;
                fruit.SetActive(true);
                blooms.SetActive(false);
                var lod = root.AddComponent<LODGroup>();
                lod.fadeMode = LODFadeMode.CrossFade;
                lod.SetLODs(Thresholds.Select((height, index) => new LOD(height, renderers.Where(r =>
                    r.name.EndsWith($"_LOD{index}", StringComparison.Ordinal) ||
                    index == 0 && (r.gameObject == fruit || r.gameObject == blooms)).ToArray())
                    { fadeTransitionWidth = 0.12f }).ToArray());
                lod.RecalculateBounds();

                var joints = body.GetComponentsInChildren<Transform>(true)
                    .Where(t => t.name.StartsWith("Wind_", StringComparison.Ordinal) && t.name != "Wind_Anchored")
                    .Select(Joint).ToArray();
                root.AddComponent<OliveEnvironment>().Configure(joints, renderers.Where(r =>
                    r.name.StartsWith("Olive_FusedWood", StringComparison.Ordinal) ||
                    r.name.StartsWith("Olive_Boughs", StringComparison.Ordinal)).ToArray(),
                    renderers.Where(r => r.name.StartsWith("Olive_Leaves", StringComparison.Ordinal) ||
                    r.name.StartsWith("Olive_Spray", StringComparison.Ordinal)).ToArray(), blooms, fruit);

                return PrefabUtility.SaveAsPrefabAsset(root, Prefab) ?? throw new IOException($"Unable to save {Prefab}.");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static OliveEnvironment.WindJoint Joint(Transform axis)
        {
            string[] parts = axis.name.Split('_');
            int tier = parts[1] switch { "Stem" => 0, "Bough" => 1, "Spray" => 2, "Leaf" => 3, _ => throw new InvalidDataException(axis.name) };
            float phase = parts[^1].Aggregate(0, (hash, character) => (hash * 33 + character) % 997) * 0.0063f;
            return new OliveEnvironment.WindJoint { axis = axis, rest = axis.localRotation, tier = tier, phase = phase };
        }

        private static void CreateAccessoryPrefabs()
        {
            if (!AssetDatabase.IsValidFolder(Root + "/Accessories"))
                AssetDatabase.CreateFolder(Root, "Accessories");
            var model = Load<GameObject>(PartsModel);
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                foreach (MeshFilter filter in model.GetComponentsInChildren<MeshFilter>())
                {
                    var part = new GameObject(filter.name);
                    SceneManager.MoveGameObjectToScene(part, scene);
                    part.AddComponent<MeshFilter>().sharedMesh = filter.sharedMesh;
                    part.AddComponent<MeshRenderer>().sharedMaterials = filter.GetComponent<MeshRenderer>().sharedMaterials;
                    string path = $"{Root}/Accessories/{part.name}.prefab";
                    if (PrefabUtility.SaveAsPrefabAsset(part, path) == null)
                        throw new IOException($"Unable to save {path}.");
                }
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static Transform Find(GameObject root, string name) => root.GetComponentsInChildren<Transform>(true)
            .FirstOrDefault(node => node.name == name) ?? throw new InvalidOperationException($"Missing {name} in {root.name}.");

        private static void PlaceInLaboratory(GameObject prefab)
        {
            Scene previous = SceneManager.GetActiveScene();
            Scene scene = SceneManager.GetSceneByPath(Lab);
            bool alreadyLoaded = scene.IsValid() && scene.isLoaded;
            if (alreadyLoaded && scene.isDirty)
                throw new InvalidOperationException("The open Tree Laboratory contains unsaved edits.");
            if (!alreadyLoaded)
                scene = EditorSceneManager.OpenScene(Lab, OpenSceneMode.Additive);
            try
            {
                if (scene.GetRootGameObjects().Any(root => PrefabUtility.GetCorrespondingObjectFromSource(root) == prefab))
                    return;
                var root = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                var ground = scene.GetRootGameObjects().SelectMany(o => o.GetComponentsInChildren<Collider>(true))
                    .Single(c => c.name == "TreeLaboratory_Ground");
                Physics.SyncTransforms();
                if (!ground.Raycast(new Ray(new Vector3(20, 6, -15), Vector3.down), out RaycastHit hit, 12f))
                    throw new InvalidOperationException("The olive station misses the laboratory ground.");
                root.transform.position = hit.point + Vector3.down * 0.008f;
                var lighting = scene.GetRootGameObjects().SelectMany(o => o.GetComponentsInChildren<TreeLaboratoryLighting>())
                    .Single(light => light.name == "Laboratory Conditions");
                root.AddComponent<OliveLaboratoryRun>().Configure(null, root.GetComponent<OliveEnvironment>(), lighting);
                PrefabUtility.RecordPrefabInstancePropertyModifications(root.transform);
                Undo.RegisterCreatedObjectUndo(root, "Place veteran olive at the tree laboratory");
                if (!EditorSceneManager.SaveScene(scene))
                    throw new IOException("Could not save the laboratory station.");
            }
            finally
            {
                if (!alreadyLoaded)
                    EditorSceneManager.CloseScene(scene, true);
                if (previous.IsValid() && previous.isLoaded)
                    SceneManager.SetActiveScene(previous);
            }
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Veteran Olive")]
        public static void Validate()
        {
            var prefab = Load<GameObject>(Prefab);
            var preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = (GameObject)PrefabUtility.InstantiatePrefab(prefab, preview);
                var levels = root.GetComponent<LODGroup>().GetLODs();
                if (root.transform.position != Vector3.zero || levels.Length != 3)
                    throw new InvalidOperationException("Incorrect prefab pivot or detail levels.");
                var report = new StringBuilder("lod,triangles,vertices,material_slots,mesh_bytes\n");
                Bounds total = default;
                for (int index = 0; index < levels.Length; index++)
                {
                    long triangles = 0, vertices = 0, slots = 0, bytes = 0;
                    foreach (Renderer renderer in levels[index].renderers)
                    {
                        if (renderer is not SkinnedMeshRenderer { sharedMesh: var mesh } skin || skin.bones.Length == 0 ||
                            mesh == null || !mesh.HasVertexAttribute(VertexAttribute.Normal) ||
                            !mesh.HasVertexAttribute(VertexAttribute.Tangent) ||
                            !mesh.HasVertexAttribute(VertexAttribute.Color) ||
                            !mesh.HasVertexAttribute(VertexAttribute.TexCoord1) ||
                            renderer.sharedMaterials.Any(mat => mat == null || mat.shader.name != "HDRP/Lit"))
                            throw new InvalidOperationException($"Missing rig, wind color, UV, basis or HDRP material: {renderer.name}");
                        triangles += Enumerable.Range(0, mesh.subMeshCount).Sum(i => (long)mesh.GetIndexCount(i)) / 3;
                        vertices += mesh.vertexCount;
                        slots += mesh.subMeshCount;
                        bytes += UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(mesh);
                        if (index == 0 && renderer.name.StartsWith("Olive_Leaves", StringComparison.Ordinal))
                            total = renderer.bounds;
                    }
                    report.AppendLine(FormattableString.Invariant($"{index},{triangles},{vertices},{slots},{bytes}"));
                }
                if (total.max.y is < 7.4f or > 9.1f || root.GetComponentsInChildren<MeshCollider>().Length != 8)
                    throw new InvalidOperationException($"Incorrect olive scale or missing root colliders: {total}.");
                Debug.Log(FormattableString.Invariant($"Olive: unity foliage bounds {total.size.ToString("F3", CultureInfo.InvariantCulture)}, upper y {total.max.y:F3} m. Eight colliders. Scale verified from the 1 m FBX cube.\n{report}"));
                string reportDirectory = Argument("-olive-review-output", false);
                if (reportDirectory != null)
                {
                    Directory.CreateDirectory(reportDirectory);
                    File.WriteAllText(Path.Combine(reportDirectory, "ImportAudit.csv"), report.ToString());
                    var textures = AssetDatabase.GetDependencies(Prefab, true)
                        .Where(path => path.StartsWith(Root + "/Textures/", StringComparison.Ordinal)).Select(Load<Texture2D>).ToArray();
                    var lines = textures.Select(tex => $"{tex.name},{tex.width},{tex.height},{tex.format}," +
                        UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(tex).ToString(CultureInfo.InvariantCulture));
                    File.WriteAllLines(Path.Combine(reportDirectory, "Textures.csv"),
                        new[] { "name,width,height,format,editor_runtime_bytes" }.Concat(lines));
                }
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        public static void BuildReview()
        {
            var previous = EditorSceneManager.GetActiveScene();
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            bool timing = PlayerSettings.enableFrameTimingStats;
            try
            {
                SceneManager.SetActiveScene(scene);
                var olive = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(Prefab), scene);
                var ground = GameObject.CreatePrimitive(PrimitiveType.Plane);
                ground.name = "Olive Review Ground";
                ground.transform.localScale = new Vector3(32, 1, 32);
                ground.GetComponent<Renderer>().sharedMaterial = Load<Material>($"{Library}/Materials/M_Lab_Ground_Ground.mat");
                var sun = new GameObject("Laboratory Sun").AddComponent<Light>();
                sun.type = LightType.Directional;
                sun.lightUnit = LightUnit.Lux;
                sun.shadows = LightShadows.Soft;
                sun.gameObject.AddComponent<HDAdditionalLightData>();
                RenderSettings.sun = sun;
                var volume = new GameObject("Laboratory Volume").AddComponent<Volume>();
                volume.isGlobal = true;
                volume.priority = 20;
                volume.sharedProfile = Load<VolumeProfile>($"{Library}/TreeLaboratoryVolume.asset");
                var lighting = new GameObject("Laboratory Conditions").AddComponent<TreeLaboratoryLighting>();
                Vector3 front = Find(olive, "Axis_Front").position.normalized;
                lighting.Configure(sun, volume, Array.Empty<Renderer>(), Mathf.Atan2(front.x, front.z) * Mathf.Rad2Deg);
                lighting.SetCondition(TreeLabCondition.Daylight);

                var camera = new GameObject("Olive Review Camera").AddComponent<Camera>();
                camera.nearClipPlane = 0.025f;
                camera.farClipPlane = 160f;
                camera.allowDynamicResolution = false;
                camera.gameObject.AddComponent<HDAdditionalCameraData>().antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
                camera.enabled = false;
                camera.gameObject.AddComponent<OliveLaboratoryRun>().Configure(camera, olive.GetComponent<OliveEnvironment>(), lighting);
                if (AssetDatabase.LoadAssetAtPath<SceneAsset>(ReviewScene) != null ||
                    !EditorSceneManager.SaveScene(scene, ReviewScene))
                    throw new IOException("Unable to create a new standalone diagnostic scene.");

                string output = Path.GetFullPath(Argument("-olive-build-path", true));
                Directory.CreateDirectory(Path.GetDirectoryName(output));
                PlayerSettings.enableFrameTimingStats = true;
                var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { ReviewScene }, locationPathName = output,
                    options = BuildOptions.Development, target = BuildTarget.StandaloneWindows64
                });
                if (report.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException($"Olive diagnostics build failed: {report.summary.result}.");
                Debug.Log($"Independent Olive Review Player built: {output}");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = timing;
                bool ownsTemporaryScene = scene.path == ReviewScene;
                if (previous.IsValid() && previous.isLoaded)
                    SceneManager.SetActiveScene(previous);
                EditorSceneManager.CloseScene(scene, true);
                if (ownsTemporaryScene)
                    AssetDatabase.DeleteAsset(ReviewScene);
            }
        }

        public static void ImportAndBuild()
        {
            Import();
            BuildReview();
        }

        private static string Argument(string name, bool required)
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int index = Array.IndexOf(args, name);
            if (index >= 0 && index < args.Length - 1)
                return args[index + 1];
            if (required)
                throw new ArgumentException($"Provide {name} followed by the output path.");
            return null;
        }
    }
}
