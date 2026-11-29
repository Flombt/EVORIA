#if UNITY_EDITOR
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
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
    internal static class CorkOakLibraryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Trees/Fagaceae/Quercus/suber";
        private const string Id = "TREE_CORK_OAK_HERO_01";
        private const string TreeModel = Root + "/Models/" + Id + ".fbx";
        private const string PartsModel = Root + "/Models/CorkOak_Botany.fbx";
        private const string PrefabPath = Root + "/Prefabs/" + Id + ".prefab";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string LaboratoryVolume = "Assets/_Project/Environment/Trees/TreeLaboratoryVolume.asset";
        private static readonly float[] Thresholds = { 0.53f, 0.25f, 0.035f };

        [MenuItem("Evoria/Tree Laboratory/Import Cork Oak")]
        public static void Import()
        {
            AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
            ConfigureImports();
            var materials = CreateMaterials(CreateDiffusionProfile());
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                BuildTree(scene, materials);
                BuildParts(scene, materials);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }

            AssetDatabase.SaveAssets();
            Validate();
            PlaceInLaboratory(Load<GameObject>(PrefabPath));
            Debug.Log("Cork oak imported and placed in TreeLaboratory.");
            if (Application.isBatchMode && System.Environment.GetCommandLineArgs().Contains("-cork-oak-build-path"))
                BuildPlayer();
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void ConfigureImports()
        {
            foreach (string path in new[] { TreeModel, PartsModel })
            {
                var model = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new FileNotFoundException(path);
                model.globalScale = 1f;
                model.useFileScale = true;
                model.bakeAxisConversion = true;
                model.preserveHierarchy = true;
                model.importNormals = ModelImporterNormals.Import;
                model.importTangents = ModelImporterTangents.CalculateMikk;
                model.importVertexColors = true;
                model.importCameras = false;
                model.importLights = false;
                model.importAnimation = false;
                model.animationType = path == TreeModel ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
                model.optimizeGameObjects = false;
                model.generateMeshLods = false;
                model.meshCompression = ModelImporterMeshCompression.Off;
                model.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                model.SaveAndReimport();
            }

            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var texture = (TextureImporter)AssetImporter.GetAtPath(path);
                bool cutout = name == "T_CorkOak_Foliage_BaseColor";
                texture.textureType = name.EndsWith("_Normal", StringComparison.Ordinal)
                    ? TextureImporterType.NormalMap : TextureImporterType.Default;
                texture.sRGBTexture = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                texture.alphaSource = cutout || name.EndsWith("_Mask", StringComparison.Ordinal)
                    ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                texture.alphaIsTransparency = cutout;
                texture.mipmapEnabled = true;
                texture.mipMapsPreserveCoverage = cutout;
                texture.alphaTestReferenceValue = 0.42f;
                texture.wrapMode = name.StartsWith("T_CorkOak_Bark", StringComparison.Ordinal)
                    ? TextureWrapMode.Repeat : TextureWrapMode.Clamp;
                texture.anisoLevel = 8;
                texture.filterMode = FilterMode.Trilinear;
                texture.maxTextureSize = 2048;
                texture.textureCompression = TextureImporterCompression.CompressedHQ;
                texture.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings CreateDiffusionProfile()
        {
            string path = Root + "/Materials/DP_CorkOakLeaf.asset";
            var diffusion = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (diffusion == null)
            {
                Directory.CreateDirectory(Path.GetDirectoryName(path));
                AssetDatabase.Refresh();
                diffusion = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                diffusion.scatteringDistance = new Color(0.19f, 0.31f, 0.086f);
                diffusion.transmissionTint = new Color(0.36f, 0.48f, 0.22f);
                AssetDatabase.CreateAsset(diffusion, path);
            }

            var settings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            if (settings?.volumeProfile == null)
                throw new InvalidOperationException("HDRP has no default Volume Profile.");
            RegisterDiffusion(settings.volumeProfile, diffusion);
            RegisterDiffusion(Load<VolumeProfile>(LaboratoryVolume), diffusion);
            return diffusion;
        }

        private static void RegisterDiffusion(VolumeProfile profile, DiffusionProfileSettings diffusion)
        {
            if (!profile.TryGet(out DiffusionProfileList list))
            {
                list = profile.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, profile);
                EditorUtility.SetDirty(profile);
            }

            var entries = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (entries.Contains(diffusion))
                return;
            if (entries.Count(entry => entry != null) >= 15)
                throw new InvalidOperationException("HDRP Diffusion Profile List is full in " + profile.name);
            list.diffusionProfiles.Override(entries.Where(entry => entry != null).Append(diffusion).ToArray());
            EditorUtility.SetDirty(list);
        }

        private static Dictionary<string, Material> CreateMaterials(DiffusionProfileSettings diffusion)
        {
            Shader lit = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
            var result = new Dictionary<string, Material>();
            foreach (var (name, surface, normal, clip, transmit) in new[]
            {
                ("CorkBark", "Bark", 0.86f, false, false),
                ("CorkTwig", "Organs", 0.34f, false, false),
                ("CorkLeaf", "Foliage", 0.55f, false, true),
                ("CorkSpray", "Foliage", 0.52f, true, true),
                ("CorkOrgans", "Organs", 0.66f, false, false),
                ("CorkLitter", "Foliage", 0.48f, false, false),
            })
            {
                string path = $"{Root}/Materials/M_{name}.mat";
                var material = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (material == null)
                {
                    material = new Material(lit);
                    AssetDatabase.CreateAsset(material, path);
                }
                string texture = Root + $"/Textures/T_CorkOak_{surface}";
                material.SetTexture("_BaseColorMap", Load<Texture2D>(texture + "_BaseColor.png"));
                material.SetTexture("_MaskMap", Load<Texture2D>(texture + "_Mask.png"));
                material.SetTexture("_NormalMap", Load<Texture2D>(texture + "_Normal.png"));
                material.SetFloat("_NormalScale", normal);
                material.SetFloat("_Metallic", 0f);
                material.SetFloat("_DoubleSidedEnable", clip || name == "CorkLitter" ? 1f : 0f);
                material.SetFloat("_DoubleSidedNormalMode", 1f);
                material.SetFloat("_AlphaCutoffEnable", clip ? 1f : 0f);
                material.SetFloat("_AlphaCutoff", 0.42f);
                material.SetFloat("_UseShadowThreshold", 0f);
                material.SetFloat("_EnableGeometricSpecularAA", 1f);
                if (transmit)
                {
                    material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    material.SetTexture("_ThicknessMap", Load<Texture2D>(texture + "_Thickness.png"));
                    material.SetVector("_ThicknessRemap", new Vector4(0.18f, 0.70f, 0f, 0f));
                    HDMaterial.SetDiffusionProfile(material, diffusion);
                }
                material.enableInstancing = true;
                HDMaterial.ValidateMaterial(material);
                EditorUtility.SetDirty(material);
                result.Add(name, material);
            }
            return result;
        }

        private static GameObject InstantiateModel(string path, Scene scene, Dictionary<string, Material> materials)
        {
            var instance = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(path), scene);
            PrefabUtility.UnpackPrefabInstance(instance, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            foreach (var group in instance.GetComponentsInChildren<LODGroup>(true))
                Object.DestroyImmediate(group);
            foreach (var renderer in instance.GetComponentsInChildren<Renderer>(true))
                renderer.sharedMaterials = renderer.sharedMaterials.Select(material =>
                    material != null && materials.TryGetValue(material.name, out var target)
                        ? target
                        : throw new InvalidOperationException($"Unknown material {material?.name} on {renderer.name}")).ToArray();
            return instance;
        }

        private static void BuildTree(Scene scene, Dictionary<string, Material> materials)
        {
            var root = new GameObject(Id);
            SceneManager.MoveGameObjectToScene(root, scene);
            var visuals = InstantiateModel(TreeModel, scene, materials);
            visuals.name = "Visuals and Anchors";
            visuals.transform.SetParent(root.transform, false);
            foreach (string name in new[] { "UnitReference_1m", "Axis_Front", "Axis_Right" })
                Object.DestroyImmediate(Find(visuals, name).gameObject);
            foreach (string name in new[] { "COL_CorkOak_Trunk", "COL_CorkOak_Roots" })
            {
                var node = Find(visuals, name).gameObject;
                var filter = node.GetComponent<MeshFilter>();
                node.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                Object.DestroyImmediate(node.GetComponent<MeshRenderer>());
                Object.DestroyImmediate(filter);
            }

            var renderers = visuals.GetComponentsInChildren<Renderer>();
            foreach (var skin in renderers.OfType<SkinnedMeshRenderer>())
            {
                var safetyBounds = skin.sharedMesh.bounds;
                safetyBounds.Expand(1.25f);
                skin.localBounds = safetyBounds;
            }
            var levels = Thresholds.Select((height, index) => new LOD(height, renderers
                .Where(renderer => renderer.name.EndsWith($"_LOD{index}", StringComparison.Ordinal)).ToArray())
                { fadeTransitionWidth = 0.14f }).ToArray();
            var lod = root.AddComponent<LODGroup>();
            lod.fadeMode = LODFadeMode.CrossFade;
            lod.SetLODs(levels);
            lod.RecalculateBounds();
            var joints = visuals.GetComponentsInChildren<Transform>().Where(axis =>
                axis.name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ||
                axis.name.StartsWith("Wind_Shoot_", StringComparison.Ordinal) ||
                axis.name.StartsWith("Wind_Blade_", StringComparison.Ordinal))
                .Select((axis, index) => new CorkOakEnvironment.WindJoint
                {
                    transform = axis,
                    rest = axis.localRotation,
                    tier = axis.name == "Wind_Bough_Trunk" ? 0 : axis.name.StartsWith("Wind_Bough_") ? 1 :
                        axis.name.StartsWith("Wind_Shoot_") ? 2 : 3,
                    phase = index * 0.722f,
                }).ToArray();
            root.AddComponent<CorkOakEnvironment>().Configure(joints,
                renderers.Where(renderer => renderer.name.StartsWith("CorkOak_Bark", StringComparison.Ordinal)).ToArray(),
                renderers.Where(IsFoliage).ToArray());

            Directory.CreateDirectory(Path.GetDirectoryName(PrefabPath));
            AssetDatabase.Refresh();
            if (PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) == null)
                throw new IOException(PrefabPath);
        }

        private static bool IsFoliage(Renderer renderer) =>
            renderer.name.StartsWith("CorkOak_Leaves", StringComparison.Ordinal) ||
            renderer.name.StartsWith("CorkOak_Sprays", StringComparison.Ordinal);

        private static void BuildParts(Scene scene, Dictionary<string, Material> materials)
        {
            var root = InstantiateModel(PartsModel, scene, materials);
            string folder = Root + "/Prefabs/Botany";
            Directory.CreateDirectory(folder);
            AssetDatabase.Refresh();
            foreach (var renderer in root.GetComponentsInChildren<MeshRenderer>())
            {
                renderer.transform.SetParent(null, false);
                string path = folder + "/" + renderer.name + ".prefab";
                if (PrefabUtility.SaveAsPrefabAsset(renderer.gameObject, path) == null)
                    throw new IOException(path);
            }
        }

        private static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private static void PlaceInLaboratory(GameObject prefab)
        {
            Scene scene = EditorSceneManager.GetSceneByPath(Laboratory);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(Laboratory, OpenSceneMode.Additive);
            GameObject[] roots = scene.GetRootGameObjects();
            GameObject set = roots.Single(obj => obj.name == "TreeLaboratory_Set");
            var ground = Find(set, "TreeLaboratory_Ground").GetComponent<MeshCollider>();
            Vector3 front = (Find(set, "Axis_Front").position - set.transform.position).normalized;
            Vector3 right = (Find(set, "Axis_Right").position - set.transform.position).normalized;
            var tree = roots.SingleOrDefault(obj => obj.name == Id);
            Physics.SyncTransforms();
            if (tree == null)
            {
                var occupied = roots.SelectMany(obj => obj.GetComponentsInChildren<LODGroup>(true))
                    .Where(group => group.name.StartsWith("TREE_", StringComparison.Ordinal))
                    .Select(group => group.transform.position).ToArray();
                Vector3 Site(float x, float z) => set.transform.position + right * x + front * z;
                var candidates = new[] { Site(-36f, 33f), Site(-52f, -25f), Site(33f, -61f), Site(-64f, 21f) };
                Vector3? footing = null;
                foreach (Vector3 candidate in candidates)
                {
                    if (occupied.Any(center => Vector3.ProjectOnPlane(center - candidate, Vector3.up).sqrMagnitude < 19f * 19f))
                        continue;
                    if (ground.Raycast(new Ray(candidate + 30f * Vector3.up, Vector3.down), out var groundHit, 60f))
                    {
                        footing = groundHit.point;
                        break;
                    }
                }
                if (!footing.HasValue)
                    throw new InvalidOperationException("No free cork oak footing on the laboratory ground.");
                tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                Undo.RegisterCreatedObjectUndo(tree, "Place cork oak");
                tree.transform.position = footing.Value;
                PrefabUtility.RecordPrefabInstancePropertyModifications(tree.transform);
            }

            var diagnostics = roots.SingleOrDefault(obj => obj.name == "Cork Oak Diagnostics");
            if (diagnostics == null)
            {
                diagnostics = new GameObject("Cork Oak Diagnostics");
                SceneManager.MoveGameObjectToScene(diagnostics, scene);
                Undo.RegisterCreatedObjectUndo(diagnostics, "Configure cork oak station");
                diagnostics.AddComponent<TreeLaboratoryRun>();
            }

            Vector3 Point(Vector3 pose) => tree.transform.position + right * pose.x - front * pose.y + Vector3.up * pose.z;
            Transform Pose(string name, Vector3 eye, Vector3 target)
            {
                Transform result = diagnostics.transform.Find(name);
                if (result == null)
                {
                    result = new GameObject(name).transform;
                    result.SetParent(diagnostics.transform, false);
                }
                result.SetPositionAndRotation(Point(eye), Quaternion.LookRotation(Point(target) - Point(eye)));
                return result;
            }

            TreeLaboratoryRun.Pose View(string name, Vector3 eye, Vector3 detail, float fov, TreeLabCondition condition, int lod = -1, float wetness = 0f) =>
                new() { transform = Pose(name, eye, detail), horizontalFov = fov, condition = condition, forcedLod = lod, corkOakWetness = wetness };
            var conditions = roots.Single(obj => obj.name == "Laboratory Conditions").GetComponent<TreeLaboratoryLighting>();
            var reference = roots.SelectMany(obj => obj.GetComponentsInChildren<Camera>()).Single(camera => camera.name == "Reference Camera");
            var walking = roots.Single(obj => obj.name == "Exploration Rig").GetComponentInChildren<Camera>();
            Vector3 overall = new(14, -26.5f, 6.2f), crown = new(0, 0.2f, 7.1f);
            Vector3 bark = new(0.15f, -0.98f, 1.56f), cork = new(-0.16f, -0.35f, 1.54f);
            var poses = new[]
            {
                View("01-cork-oak", overall, crown, 44, TreeLabCondition.Daylight, 0),
                View("02-collet", new Vector3(-2.8f, -3.2f, 1.2f), new Vector3(-0.45f, -0.85f, 0.35f), 53, TreeLabCondition.Daylight, 0),
                View("03-cork-dry", bark, cork, 41, TreeLabCondition.Overcast, 0),
                View("04-cork-wet", bark, cork, 41, TreeLabCondition.Overcast, 0, 0.84f),
                View("05-leaves", new Vector3(0.90f, -1.34f, 2.70f), new Vector3(0.55f, -0.64f, 2.44f), 35, TreeLabCondition.Overcast, 0),
                View("06-understory", new Vector3(3.4f, -5.2f, 1.70f), new Vector3(-0.58f, 0.5f, 6.0f), 77, TreeLabCondition.Backlight, 0),
                View("07-dawn", overall, crown, 44, TreeLabCondition.Dawn, 0),
                View("08-night", overall, crown, 44, TreeLabCondition.Night, 0),
                View("09-lod0", overall, crown, 44, TreeLabCondition.Daylight, 0),
                View("10-lod1", overall, crown, 44, TreeLabCondition.Daylight, 1),
                View("11-lod2", overall, crown, 44, TreeLabCondition.Daylight, 2),
            };
            var bench = Pose("Cork Oak Field", new Vector3(0, -26, 6.2f), new Vector3(0, 7, 6.8f));
            var walk = Pose("Cork Oak Arrival", new Vector3(3.8f, -12f, 0.32f), new Vector3(0f, 0, 0.32f));
            if (ground.Raycast(new Ray(walk.position + Vector3.up * 10f, Vector3.down), out var arrival, 20f))
                walk.position = arrival.point + Vector3.up * 0.32f;
            var runner = diagnostics.GetComponent<TreeLaboratoryRun>();
            Undo.RecordObject(runner, "Configure cork oak station");
            runner.Configure(reference, walking, conditions, tree, poses, bench);
            var comparisonTrees = roots.SelectMany(obj => obj.GetComponentsInChildren<LODGroup>(true))
                .Select(group => group.gameObject).Where(obj => obj.name.StartsWith("TREE_", StringComparison.Ordinal) && obj != tree)
                .Distinct().ToArray();
            runner.ConfigureAdditionalSubject("-evoria-cork-oak-lab", comparisonTrees,
                Find(tree, "Anchor_Fruit"), Find(tree, "Anchor_RootPocket"), walk, tree.GetComponent<CorkOakEnvironment>());
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException(Laboratory);
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Cork Oak")]
        public static void Validate()
        {
            var prefab = Load<GameObject>(PrefabPath);
            var scale = Find(Load<GameObject>(TreeModel), "UnitReference_1m").GetComponent<MeshRenderer>().bounds.size;
            if ((scale - new Vector3(0.248f, 1f, 0.17f)).magnitude > 0.004f)
                throw new InvalidOperationException($"Cork oak calibration scale: {scale}");
            var levels = prefab.GetComponent<LODGroup>().GetLODs();
            if (levels.Length != Thresholds.Length || prefab.GetComponentsInChildren<MeshCollider>().Length != 2)
                throw new InvalidOperationException("Incomplete cork oak prefab.");

            long previous = long.MaxValue;
            int largestBuffer = 0;
            var treeBounds = new Bounds();
            bool firstBounds = true;
            for (int i = 0; i < levels.Length; i++)
            {
                long triangles = 0, vertices = 0;
                foreach (var renderer in levels[i].renderers)
                {
                    if (renderer.sharedMaterials.Any(mat => mat == null || mat.shader.name != "HDRP/Lit"))
                        throw new InvalidOperationException($"Material import mismatch on {renderer.name}.");
                    var skin = renderer as SkinnedMeshRenderer;
                    var mesh = skin != null ? skin.sharedMesh : renderer.GetComponent<MeshFilter>().sharedMesh;
                    if (renderer.name != "CorkOak_Lichen_LOD0" && (skin == null || skin.bones.Length == 0 ||
                        !mesh.HasVertexAttribute(VertexAttribute.TexCoord1) || !mesh.HasVertexAttribute(VertexAttribute.BlendWeight)))
                        throw new InvalidOperationException($"Skin weights or exposure UVs missing on {renderer.name}.");
                    foreach (VertexAttribute attribute in new[] { VertexAttribute.Normal, VertexAttribute.Tangent,
                        VertexAttribute.Color, VertexAttribute.TexCoord0 })
                        if (!mesh.HasVertexAttribute(attribute))
                            throw new InvalidOperationException($"Missing {attribute} on {mesh.name}.");
                    if (!mesh.colors32.Any(color => color.r > 0 && color.b > 0))
                        throw new InvalidOperationException($"Wind weights missing on {mesh.name}.");
                    for (int s = 0; s < mesh.subMeshCount; s++)
                        triangles += mesh.GetIndexCount(s) / 3;
                    vertices += mesh.vertexCount;
                    largestBuffer = Mathf.Max(largestBuffer, mesh.vertexCount * mesh.GetVertexBufferStride(0));
                    if (i == 0)
                    {
                        Bounds local = mesh.bounds;
                        for (int corner = 0; corner < 8; corner++)
                        {
                            Vector3 signs = new((corner & 1) == 0 ? -1f : 1f,
                                (corner & 2) == 0 ? -1f : 1f, (corner & 4) == 0 ? -1f : 1f);
                            Vector3 world = renderer.transform.TransformPoint(local.center + Vector3.Scale(signs, local.extents));
                            if (firstBounds)
                            {
                                treeBounds = new Bounds(world, Vector3.zero);
                                firstBounds = false;
                            }
                            else
                                treeBounds.Encapsulate(world);
                        }
                    }
                }
                if (triangles == 0 || triangles >= previous)
                    throw new InvalidOperationException($"Incorrect triangle count for LOD{i}.");
                previous = triangles;
                Debug.Log($"Cork Oak LOD{i}: {triangles} triangles, {vertices} vertices, {levels[i].renderers.Length} renderers.");
            }

            if (treeBounds.max.y < 14f || treeBounds.max.y > 16f)
                throw new InvalidOperationException($"Cork oak height outside tolerance: {treeBounds.max.y}.");
            VerifyPlacement(prefab);
            var textures = AssetDatabase.GetDependencies(PrefabPath).Where(path => path.StartsWith(Root + "/Textures/"))
                .Select(Load<Texture2D>).ToArray();
            Debug.Log(FormattableString.Invariant($"Cork oak height={treeBounds.max.y:F3} m, bounds={treeBounds.size.ToString("F3", CultureInfo.InvariantCulture)}, max vertex buffer={largestBuffer} bytes."));
            Debug.Log($"Cork oak textures: {textures.Length}, {textures.Sum(UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong)} bytes Unity runtime estimate.");
        }

        private static void VerifyPlacement(GameObject prefab)
        {
            Scene fresh = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            try
            {
                var sample = (GameObject)PrefabUtility.InstantiatePrefab(prefab, fresh);
                Physics.SyncTransforms();
                var colliders = sample.GetComponentsInChildren<MeshCollider>();
                Vector3 root = Find(sample, "Anchor_RootPocket").position;
                Vector3 front = Vector3.ProjectOnPlane(Find(sample, "Anchor_Fruit").position, Vector3.up).normalized;
                var stemRay = new Ray(front * 4f + 1.65f * Vector3.up, -front);
                var rootRay = new Ray(root + Vector3.up * 2f, Vector3.down);
                if (!colliders.Any(c => c.Raycast(stemRay, out _, 4f)) || !colliders.Any(c => c.Raycast(rootRay, out _, 2.25f)))
                    throw new InvalidOperationException("Trunk or root ray missed the isolated prefab.");
                Debug.Log("Cork oak prefab instantiated in a new empty scene. Both collider rays hit.");
            }
            finally
            {
                EditorSceneManager.CloseScene(fresh, true);
            }
        }

        public static void BuildPlayer()
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int index = Array.IndexOf(args, "-cork-oak-build-path");
            if (index < 0 || index + 1 >= args.Length)
                throw new ArgumentException("Specify -cork-oak-build-path <Player.exe>.");
            string destination = Path.GetFullPath(args[index + 1]);
            Directory.CreateDirectory(Path.GetDirectoryName(destination));

            // Use a serialized copy of the existing lab for repeatable measurements of this subject.
            string snapshot = $"Assets/_Project/Scenes/CorkOakBenchmark_{Guid.NewGuid():N}.unity";
            if (!AssetDatabase.CopyAsset(Laboratory, snapshot))
                throw new IOException("Could not copy TreeLaboratory for the cork oak Player.");
            bool timings = PlayerSettings.enableFrameTimingStats;
            Scene test = default;
            try
            {
                test = EditorSceneManager.OpenScene(snapshot, OpenSceneMode.Additive);
                var keep = new HashSet<string>(StringComparer.Ordinal)
                {
                    Id, "TreeLaboratory_Set", "Exploration Rig", "Laboratory Sun", "Laboratory Global Volume",
                    "Laboratory Conditions", "Laboratory Diagnostics", "Cork Oak Diagnostics",
                };
                foreach (var root in test.GetRootGameObjects())
                    if (!keep.Contains(root.name))
                        Object.DestroyImmediate(root);
                var roots = test.GetRootGameObjects().ToDictionary(root => root.name);
                Object.DestroyImmediate(roots["Laboratory Diagnostics"].GetComponent<TreeLaboratoryRun>());
                var scenario = roots["Laboratory Conditions"].GetComponent<TreeLaboratoryLighting>();
                Vector3 front = Find(roots["TreeLaboratory_Set"], "Axis_Front").localPosition.normalized;
                scenario.Configure(roots["Laboratory Sun"].GetComponent<Light>(),
                    roots["Laboratory Global Volume"].GetComponent<Volume>(), Array.Empty<Renderer>(),
                    Mathf.Atan2(front.x, front.z) * Mathf.Rad2Deg);
                if (!EditorSceneManager.SaveScene(test))
                    throw new IOException(snapshot);
                PlayerSettings.enableFrameTimingStats = true;
                BuildReport report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { snapshot },
                    locationPathName = destination,
                    options = BuildOptions.Development,
                    target = BuildTarget.StandaloneWindows64,
                });
                if (report.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException("Cork oak Player build failed: " + report.summary.result);
                Debug.Log($"Cork oak Windows Player built: {report.summary.totalSize} bytes.");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = timings;
                if (test.IsValid() && test.isLoaded)
                    EditorSceneManager.CloseScene(test, true);
                AssetDatabase.DeleteAsset(snapshot);
            }
        }
    }
}
#endif
