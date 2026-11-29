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
    internal static class BaobabLibraryBuilder
    {
        private const string Id = "TREE_BAOBAB_HERO_01";
        private const string Root = "Assets/_Project/Environment/Trees/Malvaceae/Adansonia/digitata";
        private const string ModelPath = Root + "/Models/" + Id + ".fbx";
        private const string PrefabPath = Root + "/Prefabs/" + Id + ".prefab";
        private const string LabPath = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string StationName = "African Baobab Station";
        private static readonly Vector3 StationPosition = new(254f, 0f, -137f);

        private static readonly string[] Modules =
        {
            "Flower_Open", "Flower_Bud", "Capsule_Immature", "Capsule_Mature",
            "Capsule_Section", "Fallen_Mature", "Fallen_Section",
        };

        [MenuItem("Evoria/Tree Laboratory/Import African Baobab")]
        public static void Import()
        {
            ImportPrefab();
            Integrate();
        }

        public static void ImportPrefab()
        {
            ConfigureImports();
            DiffusionProfileSettings profile = DiffusionProfile();
            var materials = Materials(profile);
            var model = Load<GameObject>(ModelPath);
            var preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var tree = new GameObject(Id);
                SceneManager.MoveGameObjectToScene(tree, preview);
                var visuals = (GameObject)PrefabUtility.InstantiatePrefab(model, preview);
                PrefabUtility.UnpackPrefabInstance(visuals, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                visuals.name = "Model and wind skeleton";
                visuals.transform.SetParent(tree.transform, false);
                foreach (var renderer in visuals.GetComponentsInChildren<Renderer>(true))
                    renderer.sharedMaterials = renderer.sharedMaterials.Select(m => materials[m.name]).ToArray();
                foreach (string key in Modules)
                {
                    var source = Find(visuals, "Module_" + key);
                    SaveModule(key, source, preview);
                    Object.DestroyImmediate(source.gameObject);
                }
                foreach (string tag in new[] { "UnitReference_1m", "COL_Baobab_Stem", "COL_Baobab_Roots" })
                {
                    Transform item = Find(visuals, tag);
                    if (tag == "UnitReference_1m")
                    {
                        Object.DestroyImmediate(item.gameObject);
                        continue;
                    }
                    var filter = item.GetComponent<MeshFilter>();
                    item.gameObject.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                    Object.DestroyImmediate(item.GetComponent<MeshRenderer>());
                    Object.DestroyImmediate(filter);
                }

                Renderer[] renderers = visuals.GetComponentsInChildren<Renderer>(true);
                Renderer[] blades = renderers.Where(r => r.name.StartsWith("Baobab_Foliage_", StringComparison.Ordinal)).ToArray();
                Renderer[] petioles = renderers.Where(r => r.name.StartsWith("Baobab_Petioles_", StringComparison.Ordinal)).ToArray();
                Renderer[] wood = renderers.Where(r => r.name.StartsWith("Baobab_Wood_", StringComparison.Ordinal)
                                                       || r.name.StartsWith("Baobab_Branches_", StringComparison.Ordinal)).ToArray();
                foreach (var skin in renderers.OfType<SkinnedMeshRenderer>())
                {
                    var bounds = skin.localBounds;
                    bounds.Expand(0.95f);
                    skin.localBounds = bounds;
                    skin.quality = SkinQuality.Bone2;
                    skin.updateWhenOffscreen = false;
                    skin.skinnedMotionVectors = true;
                }
                var anchors = Find(visuals, "Wind_Anchored");
                var joints = anchors.GetComponentsInChildren<Transform>(true)
                    .Where(t => t != anchors && t.name.StartsWith("Wind_", StringComparison.Ordinal))
                    .Select(t => new BaobabEnvironment.WindJoint
                    {
                        axis = t, rest = t.localRotation, tier = Tier(t, anchors), phase = Phase(t.name),
                    }).ToArray();
                var flowers = Find(visuals, "Baobab_Flowering").gameObject;
                var immature = Find(visuals, "Baobab_ImmatureFruit").gameObject;
                var mature = Find(visuals, "Baobab_MatureFruit").gameObject;
                var environment = tree.AddComponent<BaobabEnvironment>();
                environment.Configure(joints, wood, blades.Concat(petioles).ToArray(), blades, flowers, immature, mature);
                environment.SetSeason(BaobabSeason.LeafOn);
                ConfigureLods(tree, renderers, flowers, immature, mature);
                SavePrefab(tree, PrefabPath);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
            RegisterDiffusion(GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>().volumeProfile, profile);
            AssetDatabase.SaveAssets();
            ValidatePrefab();
        }

        private static void ConfigureImports()
        {
            if (AssetImporter.GetAtPath(ModelPath) is not ModelImporter importer)
                throw new FileNotFoundException(ModelPath);
            importer.globalScale = 1;
            importer.useFileScale = true;
            importer.bakeAxisConversion = true;
            importer.preserveHierarchy = true;
            importer.optimizeGameObjects = false;
            importer.importAnimation = false;
            importer.animationType = ModelImporterAnimationType.Generic;
            importer.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
            importer.importNormals = ModelImporterNormals.Import;
            importer.importTangents = ModelImporterTangents.CalculateMikk;
            importer.importCameras = importer.importLights = false;
            importer.importVisibility = false;
            importer.meshCompression = ModelImporterMeshCompression.Off;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            importer.SaveAndReimport();
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                var texture = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = path.EndsWith("_BaseColor.png", StringComparison.Ordinal);
                bool normal = path.EndsWith("_Normal.png", StringComparison.Ordinal);
                texture.textureType = normal ? TextureImporterType.NormalMap : TextureImporterType.Default;
                texture.sRGBTexture = color;
                texture.alphaSource = path.EndsWith("_Mask.png", StringComparison.Ordinal)
                    ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                texture.alphaIsTransparency = false;
                texture.mipmapEnabled = true;
                texture.wrapMode = path.Contains("_Bark_") ? TextureWrapMode.Repeat : TextureWrapMode.Clamp;
                texture.anisoLevel = 8;
                texture.filterMode = FilterMode.Trilinear;
                texture.maxTextureSize = 2048;
                texture.npotScale = TextureImporterNPOTScale.None;
                texture.textureCompression = TextureImporterCompression.CompressedHQ;
                texture.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings DiffusionProfile()
        {
            string path = Root + "/Materials/DP_BaobabLeaf.asset";
            var profile = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (profile != null)
                return profile;
            profile = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
            profile.scatteringDistance = new Color(0.31f, 0.55f, 0.17f);
            profile.transmissionTint = new Color(0.38f, 0.64f, 0.19f);
            EnsureFolder(path);
            AssetDatabase.CreateAsset(profile, path);
            AssetDatabase.SaveAssets();
            return profile;
        }

        private static void RegisterDiffusion(VolumeProfile volume, DiffusionProfileSettings profile)
        {
            if (!volume.TryGet(out DiffusionProfileList list))
            {
                list = volume.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, volume);
            }
            var current = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (current.Contains(profile))
                return;
            var profiles = current.Where(p => p != null).Append(profile).ToArray();
            if (profiles.Length > 15)
                throw new InvalidOperationException("HDRP diffusion list has no room for the baobab leaf profile.");
            list.diffusionProfiles.Override(profiles);
            EditorUtility.SetDirty(list);
            EditorUtility.SetDirty(volume);
        }

        private static Dictionary<string, Material> Materials(DiffusionProfileSettings profile)
        {
            Shader shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is not available.");
            var result = new Dictionary<string, Material>(StringComparer.Ordinal);
            foreach (var config in new (string Name, string Texture, bool TwoSided, float Normal, bool Transmission)[]
            {
                ("Baobab_Bark", "Bark", false, 0.91f, false),
                ("Baobab_Leaf", "Leaf", true, 0.67f, true),
                ("Baobab_Organs", "Organ", false, 0.71f, false),
                ("Baobab_Petals", "Organ", true, 0.53f, false),
            })
            {
                string path = $"{Root}/Materials/M_{config.Name}.mat";
                var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (mat == null)
                {
                    EnsureFolder(path);
                    mat = new Material(shader);
                    AssetDatabase.CreateAsset(mat, path);
                }
                var texture = $"{Root}/Textures/T_Baobab_{config.Texture}_";
                mat.SetTexture("_BaseColorMap", Load<Texture2D>(texture + "BaseColor.png"));
                mat.SetTexture("_NormalMap", Load<Texture2D>(texture + "Normal.png"));
                mat.SetTexture("_MaskMap", Load<Texture2D>(texture + "Mask.png"));
                mat.SetColor("_BaseColor", Color.white);
                mat.SetFloat("_Metallic", 0);
                mat.SetFloat("_DoubleSidedEnable", config.TwoSided ? 1 : 0);
                mat.SetFloat("_DoubleSidedNormalMode", 1);
                mat.SetFloat("_AlphaCutoffEnable", 0);
                mat.SetFloat("_NormalScale", config.Normal);
                mat.SetFloat("_EnableGeometricSpecularAA", 1);
                if (config.Transmission)
                {
                    mat.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    mat.SetTexture("_ThicknessMap", Load<Texture2D>(texture + "Thickness.png"));
                    mat.SetVector("_ThicknessRemap", new Vector4(0.075f, 0.47f, 0f, 0f));
                    HDMaterial.SetDiffusionProfile(mat, profile);
                }
                mat.enableInstancing = true;
                HDMaterial.ValidateMaterial(mat);
                EditorUtility.SetDirty(mat);
                result.Add(config.Name, mat);
            }
            return result;
        }

        private static void ConfigureLods(GameObject tree, Renderer[] renderers, params GameObject[] organs)
        {
            var lod = tree.AddComponent<LODGroup>();
            lod.fadeMode = LODFadeMode.CrossFade;
            lod.animateCrossFading = false;
            float[] thresholds = { 0.56f, 0.22f, 0.025f };
            Renderer[] closeOrgans = organs.Select(obj => obj.GetComponent<Renderer>()).ToArray();
            lod.SetLODs(thresholds.Select((threshold, index) =>
            {
                var group = renderers.Where(r => r.name.EndsWith($"_LOD{index}", StringComparison.Ordinal));
                if (index == 0)
                    group = group.Concat(closeOrgans);
                return new LOD(threshold, group.ToArray()) { fadeTransitionWidth = 0.12f };
            }).ToArray());
            lod.RecalculateBounds();
        }

        private static int Tier(Transform node, Transform anchor)
        {
            int tier = 0;
            for (Transform parent = node.parent; parent != anchor; parent = parent.parent)
                tier++;
            return Mathf.Min(3, tier);
        }

        private static float Phase(string name)
        {
            uint hash = 2166136261;
            foreach (char c in name)
                hash = unchecked((hash ^ c) * 16777619);
            return (hash % 4093) * (2 * Mathf.PI / 4093f);
        }

        private static void SaveModule(string key, Transform source, Scene scene)
        {
            var root = new GameObject("BAOBAB_" + key);
            SceneManager.MoveGameObjectToScene(root, scene);
            source.SetParent(root.transform, true);
            SavePrefab(root, Root + "/Prefabs/BAOBAB_" + key + ".prefab");
            source.SetParent(null, true);
            Object.DestroyImmediate(root);
        }

        private static void SavePrefab(GameObject obj, string path)
        {
            EnsureFolder(path);
            if (PrefabUtility.SaveAsPrefabAsset(obj, path) == null)
                throw new IOException("Failed to save " + path);
        }

        private static void EnsureFolder(string path)
        {
            string folder = Path.GetDirectoryName(path).Replace('\\', '/');
            if (!Directory.Exists(folder))
            {
                Directory.CreateDirectory(folder);
                AssetDatabase.Refresh();
            }
        }

        [MenuItem("Evoria/Tree Laboratory/Place African Baobab Station")]
        public static void Integrate()
        {
            if (!Application.isBatchMode && !EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
                return;
            Scene lab = SceneManager.GetSceneByPath(LabPath);
            if (!lab.isLoaded)
                lab = EditorSceneManager.OpenScene(LabPath, OpenSceneMode.Additive);
            var roots = lab.GetRootGameObjects();
            var lighting = roots.Select(r => r.GetComponent<TreeLaboratoryLighting>()).FirstOrDefault(l => l != null)
                ?? throw new InvalidOperationException("The laboratory lighting component is missing.");
            var rig = roots.Select(r => r.GetComponent<ExplorationCamera>()).FirstOrDefault(r => r != null)
                ?? throw new InvalidOperationException("The laboratory exploration rig is missing.");
            var labVolume = roots.Select(r => r.GetComponent<Volume>()).FirstOrDefault(v => v != null && v.isGlobal)
                ?? throw new InvalidOperationException("The laboratory Volume is missing.");
            RegisterDiffusion(labVolume.sharedProfile, DiffusionProfile());
            if (roots.Any(r => r.name == StationName))
            {
                AssetDatabase.SaveAssets();
                return;
            }
            var station = new GameObject(StationName);
            SceneManager.MoveGameObjectToScene(station, lab);
            station.transform.position = StationPosition;
            var tree = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(PrefabPath), lab);
            tree.transform.SetParent(station.transform, false);
            var mapping = Frame(tree);
            var ground = CreateGround(lab, station.transform, mapping.Right, mapping.Front);
            Undo.RegisterCreatedObjectUndo(station, "Place African Baobab Station");
            var focus = new GameObject("Baobab Exploration Entry").transform;
            focus.SetParent(station.transform, false);
            focus.position = World(tree, 12f, -20f, 0.10f);
            focus.rotation = Quaternion.LookRotation(Vector3.ProjectOnPlane(tree.transform.position - focus.position, Vector3.up));
            station.AddComponent<BaobabLabControls>().Configure(tree.GetComponent<BaobabEnvironment>(), lighting, rig.transform, focus);
            EditorSceneManager.MarkSceneDirty(lab);
            if (!EditorSceneManager.SaveScene(lab))
                throw new IOException("Failed to save the baobab station in the Tree Laboratory.");
            AssetDatabase.SaveAssets();
            Debug.Log($"Placed {Id} in {LabPath} at {tree.transform.position}. Ground mesh: {ground.name}");
        }

        private static (Vector3 Right, Vector3 Front) Frame(GameObject tree)
        {
            Vector3 origin = tree.transform.position;
            Vector3 right = (Find(tree, "Axis_Right").position - origin).normalized;
            Vector3 front = (Find(tree, "Axis_Front").position - origin).normalized;
            return (right, front);
        }

        private static Vector3 World(GameObject tree, float x, float y, float height)
        {
            var frame = Frame(tree);
            return tree.transform.position + frame.Right * x - frame.Front * y + Vector3.up * height;
        }

        private static float FloorHeight(float x, float y) =>
            0.059f * Mathf.Sin(x * 1.47f) * Mathf.Cos(y * 0.81f) + 0.067f * Mathf.Sin(0.63f * x + 0.74f * y)
            - 0.16f * Mathf.Exp(-Mathf.Pow((x + 3.16f) / 1.2f, 2) - Mathf.Pow((y + 1.09f) / 0.85f, 2));

        private static GameObject CreateGround(Scene scene, Transform parent, Vector3 right, Vector3 front)
        {
            const string meshPath = Root + "/Models/Baobab_Laterite.asset";
            var mesh = AssetDatabase.LoadAssetAtPath<Mesh>(meshPath);
            if (mesh == null)
            {
                const int n = 109;
                var coords = Enumerable.Range(0, n).Select(i =>
                {
                    float a = i - (n - 1) / 2f;
                    return Mathf.Abs(a) <= 40 ? a * 0.26f : Mathf.Sign(a) * (10.4f + Mathf.Pow((Mathf.Abs(a) - 40) / 14f, 2f) * 45f);
                }).ToArray();
                var vertices = new Vector3[n * n];
                var uv = new Vector2[vertices.Length];
                var indices = new List<int>((n - 1) * (n - 1) * 6);
                bool reverse = Vector3.Cross(right, -front).y < 0;
                for (int y = 0; y < n; y++)
                for (int x = 0; x < n; x++)
                {
                    float px = coords[x], py = coords[y];
                    int i = y * n + x;
                    vertices[i] = right * px - front * py + Vector3.up * FloorHeight(px, py);
                    uv[i] = new Vector2(px, py) * 0.35f;
                    if (x + 1 == n || y + 1 == n)
                        continue;
                    indices.AddRange(reverse ? new[] { i, i + n, i + 1, i + 1, i + n, i + n + 1 }
                                             : new[] { i, i + 1, i + n, i + 1, i + n + 1, i + n });
                }
                mesh = new Mesh { name = "Baobab Laterite", vertices = vertices, uv = uv };
                mesh.SetTriangles(indices, 0);
                mesh.RecalculateNormals();
                mesh.RecalculateTangents();
                AssetDatabase.CreateAsset(mesh, meshPath);
            }
            const string materialPath = Root + "/Materials/M_Baobab_Laterite.mat";
            var ground = AssetDatabase.LoadAssetAtPath<Material>(materialPath);
            if (ground == null)
            {
                ground = new Material(Shader.Find("HDRP/Lit"));
                ground.SetColor("_BaseColor", new Color(0.33f, 0.206f, 0.117f));
                ground.SetFloat("_Smoothness", 0.14f);
                HDMaterial.ValidateMaterial(ground);
                AssetDatabase.CreateAsset(ground, materialPath);
            }
            var floor = new GameObject("TreeLaboratory_Ground");
            SceneManager.MoveGameObjectToScene(floor, scene);
            floor.transform.SetParent(parent, false);
            floor.AddComponent<MeshFilter>().sharedMesh = mesh;
            floor.AddComponent<MeshRenderer>().sharedMaterial = ground;
            floor.AddComponent<MeshCollider>().sharedMesh = mesh;
            return floor;
        }

        [MenuItem("Evoria/Tree Laboratory/Validate African Baobab Prefab")]
        public static void ValidatePrefab()
        {
            var nativeModel = Load<GameObject>(ModelPath);
            var dimensions = Find(nativeModel, "UnitReference_1m").GetComponent<Renderer>().bounds.size;
            if (Vector3.Distance(dimensions, new Vector3(0.248f, 1f, 0.17f)) > 0.003f)
                throw new InvalidOperationException($"Baobab FBX metre and axes test failed: {dimensions}.");
            var prefab = Load<GameObject>(PrefabPath);
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                var lods = tree.GetComponent<LODGroup>().GetLODs();
                if (lods.Length != 3 || Find(tree, "Anchor_Ground").position.sqrMagnitude > 0.000004f)
                    throw new InvalidOperationException("The baobab prefab lacks valid LODs or a ground anchor.");
                var bounds = lods[0].renderers.Where(r => r.gameObject.activeSelf)
                    .Select(r => r.bounds).Aggregate((a, b) => { a.Encapsulate(b); return a; });
                if (bounds.max.y < 16.5f || bounds.max.y > 19.5f)
                    throw new InvalidOperationException($"Baobab import bounds are implausible: {bounds}.");
                long previous = long.MaxValue;
                for (int i = 0; i < lods.Length; i++)
                {
                    long triangles = 0, vertices = 0;
                    foreach (var renderer in lods[i].renderers)
                    {
                        if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length < 1 ||
                            renderer.sharedMaterials.Any(m => m == null || m.shader.name != "HDRP/Lit"))
                            throw new InvalidOperationException("Invalid skinned HDRP renderer: " + renderer.name);
                        var mesh = skin.sharedMesh;
                        if (new[] { VertexAttribute.Color, VertexAttribute.TexCoord0, VertexAttribute.Normal,
                                    VertexAttribute.Tangent, VertexAttribute.BlendWeight }.Any(a => !mesh.HasVertexAttribute(a)))
                            throw new InvalidOperationException("Missing mesh channels on " + renderer.name);
                        if (!renderer.gameObject.activeSelf)
                            continue;
                        vertices += mesh.vertexCount;
                        for (int s = 0; s < mesh.subMeshCount; s++)
                            triangles += mesh.GetIndexCount(s) / 3;
                    }
                    if (triangles >= previous || triangles <= 0)
                        throw new InvalidOperationException("Baobab LOD triangle counts must decline.");
                    previous = triangles;
                    Debug.Log($"Baobab LOD{i}: {triangles} triangles, {vertices} imported vertices.");
                }
                Physics.SyncTransforms();
                var trunk = Find(tree, "COL_Baobab_Stem").GetComponent<MeshCollider>();
                var root = Find(tree, "COL_Baobab_Roots").GetComponent<MeshCollider>();
                Vector3 head = Find(tree, "Anchor_Root_Front").position;
                var forward = Frame(tree).Front;
                var trunkRay = new Ray(tree.transform.position + forward * 6f + Vector3.up * 1.65f, -forward);
                var rootRay = new Ray(head + Vector3.up * 2f, Vector3.down);
                if (!trunk.Raycast(trunkRay, out var stemHit, 6f) || !root.Raycast(rootRay, out var rootHit, 2.4f))
                    throw new InvalidOperationException("Baobab contact probes did not hit trunk and root in a new scene.");
                var env = tree.GetComponent<BaobabEnvironment>();
                env.SetSeason(BaobabSeason.Flowering);
                if (!Find(tree, "Baobab_Flowering").gameObject.activeSelf || Find(tree, "Baobab_ImmatureFruit").gameObject.activeSelf)
                    throw new InvalidOperationException("Incorrect flowering state.");
                env.SetSeason(BaobabSeason.DrySeason);
                if (!Find(tree, "Baobab_MatureFruit").gameObject.activeSelf || Find(tree, "Baobab_Flowering").gameObject.activeSelf ||
                    tree.GetComponentsInChildren<Renderer>().Any(r => r.name.StartsWith("Baobab_Foliage_") && r.enabled))
                    throw new InvalidOperationException("Incorrect dry season state.");
                foreach (string key in Modules)
                    _ = Load<GameObject>(Root + "/Prefabs/BAOBAB_" + key + ".prefab");
                long textureBytes = AssetDatabase.GetDependencies(PrefabPath)
                    .Where(p => p.StartsWith(Root + "/Textures/", StringComparison.Ordinal))
                    .Select(p => UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(Load<Texture2D>(p))).Sum();
                Debug.Log(FormattableString.Invariant(
                    $"Baobab clean-scene validation: 1 m, height {bounds.max.y:F3} m, stem hit {stemHit.distance:F3} m, root hit {rootHit.distance:F3} m, textures {textureBytes} bytes."));
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        public static void BuildProbe()
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int index = Array.IndexOf(args, "-baobab-build-path");
            if (index < 0 || index + 1 == args.Length)
                throw new ArgumentException("Specify -baobab-build-path <output.exe>.");
            string output = Path.GetFullPath(args[index + 1]);
            Directory.CreateDirectory(Path.GetDirectoryName(output));
            const string temporary = "Assets/_Project/Scenes/BaobabProbe_Temporary.unity";
            if (File.Exists(temporary) || AssetDatabase.LoadAssetAtPath<SceneAsset>(temporary) != null)
                throw new IOException("A file already occupies the temporary baobab probe path.");
            Scene previous = SceneManager.GetActiveScene();
            Scene probe = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            SceneManager.SetActiveScene(probe);
            bool timing = PlayerSettings.enableFrameTimingStats;
            try
            {
                PrepareProbe(probe);
                if (!EditorSceneManager.SaveScene(probe, temporary))
                    throw new IOException("Unable to save the temporary baobab probe.");
                PlayerSettings.enableFrameTimingStats = true;
                BuildReport report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { temporary },
                    locationPathName = output,
                    options = BuildOptions.Development,
                    target = BuildTarget.StandaloneWindows64,
                });
                if (report.summary.result != BuildResult.Succeeded)
                    throw new IOException("Baobab Windows probe build failed: " + report.summary.result);
                Debug.Log($"Baobab Windows x64 probe built: {report.summary.totalSize} bytes.");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = timing;
                if (previous.IsValid() && previous.isLoaded)
                    SceneManager.SetActiveScene(previous);
                EditorSceneManager.CloseScene(probe, true);
                if (AssetDatabase.LoadAssetAtPath<SceneAsset>(temporary) != null)
                    AssetDatabase.DeleteAsset(temporary);
                AssetDatabase.SaveAssets();
            }
        }

        public static void ImportAndBuildProbe()
        {
            Import();
            BuildProbe();
        }

        public static void BuildIsolatedProbe()
        {
            ImportPrefab();
            BuildProbe();
        }

        private static void PrepareProbe(Scene scene)
        {
            var prefab = Load<GameObject>(PrefabPath);
            var tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
            var frame = Frame(tree);
            Vector3 Point(float x, float y, float z) => frame.Right * x - frame.Front * y + Vector3.up * z;
            var floor = new GameObject("Baobab Test Floor");
            CreateGround(scene, floor.transform, frame.Right, frame.Front);
            var apron = GameObject.CreatePrimitive(PrimitiveType.Plane);
            apron.name = "Distant Laterite";
            apron.transform.position = new Vector3(0, -0.23f, 0);
            apron.transform.localScale = new Vector3(60, 1, 60);
            apron.GetComponent<Renderer>().sharedMaterial = Load<Material>(Root + "/Materials/M_Baobab_Laterite.mat");
            Object.DestroyImmediate(apron.GetComponent<Collider>());

            var light = new GameObject("Baobab Probe Sun").AddComponent<Light>();
            light.type = LightType.Directional;
            light.lightUnit = LightUnit.Lux;
            light.shadows = LightShadows.Soft;
            light.gameObject.AddComponent<HDAdditionalLightData>();
            RenderSettings.sun = light;
            var volume = new GameObject("Baobab Probe Volume").AddComponent<Volume>();
            volume.isGlobal = true;
            volume.priority = 20;
            volume.sharedProfile = Load<VolumeProfile>("Assets/_Project/Environment/Trees/TreeLaboratoryVolume.asset");
            RegisterDiffusion(volume.sharedProfile, DiffusionProfile());
            var sky = new GameObject("Baobab Probe Conditions").AddComponent<TreeLaboratoryLighting>();
            sky.Configure(light, volume, Array.Empty<Renderer>(), Mathf.Atan2(frame.Front.x, frame.Front.z) * Mathf.Rad2Deg);
            sky.SetCondition(TreeLabCondition.Daylight);

            var parent = new GameObject("Baobab Probe");
            var rig = new GameObject("Ground Probe View");
            rig.transform.SetPositionAndRotation(Point(8, -14, 0.1f), Quaternion.LookRotation(-Point(8, -14, 0)));
            var exploration = new GameObject("Eye Level Ground Check").AddComponent<Camera>();
            exploration.transform.SetParent(rig.transform, false);
            exploration.transform.localPosition = Vector3.up * 1.65f;
            exploration.enabled = false;
            var camera = new GameObject("Baobab Capture Camera").AddComponent<Camera>();
            camera.transform.SetParent(parent.transform, false);
            camera.nearClipPlane = 0.02f;
            camera.farClipPlane = 420;
            camera.allowDynamicResolution = false;
            camera.gameObject.AddComponent<HDAdditionalCameraData>().antialiasing =
                HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
            camera.enabled = false;

            TreeLaboratoryRun.Pose Capture(string name, Vector3 eye, Vector3 aim, float fov, TreeLabCondition condition, int lod = 0)
            {
                var pose = new GameObject(name).transform;
                pose.SetParent(parent.transform, false);
                pose.SetPositionAndRotation(eye, Quaternion.LookRotation(aim - eye));
                return new TreeLaboratoryRun.Pose { transform = pose, condition = condition, horizontalFov = fov, forcedLod = lod };
            }

            Vector3 review = Point(23f, -31f, 5.5f);
            Vector3 center = Point(0, 0, 9);
            Vector3 rootEye = Point(-3.6f, -4.15f, 1.22f), rootAim = Point(-1.65f, -1.1f, 0.52f);
            Transform scar = Find(tree, "Anchor_WeatheredScar");
            Vector3 scarEye = scar.position + frame.Front * 0.49f + Vector3.up * 0.021f;
            var poses = new[]
            {
                Capture("01-daylight", review, center, 55f, TreeLabCondition.Daylight),
                Capture("02-collar", rootEye, rootAim, 48f, TreeLabCondition.Daylight),
                Capture("03-bark50cm", scarEye, scar.position, 61f, TreeLabCondition.Overcast),
                Capture("04-backlight", Point(7.2f, -11f, 1.65f), Point(0, 0, 8.6f), 75f, TreeLabCondition.Backlight),
                Capture("05-dawn", review, center, 55f, TreeLabCondition.Dawn),
                Capture("06-wet", rootEye, rootAim, 48f, TreeLabCondition.WetSurfaces),
                Capture("07-night", review, center, 55f, TreeLabCondition.Night),
                Capture("08-lod0", review, center, 55f, TreeLabCondition.Daylight),
                Capture("09-lod1", review, center, 55f, TreeLabCondition.Daylight, 1),
                Capture("10-lod2", review, center, 55f, TreeLabCondition.Daylight, 2),
            };
            var benchmark = Capture("Benchmark", Point(0, -34, 6), Point(0, 7, 8.4f), 76,
                                    TreeLabCondition.Daylight, -1);
            var run = parent.AddComponent<TreeLaboratoryRun>();
            run.Configure(camera, exploration, sky, tree, poses, benchmark.transform);
            run.ConfigureAdditionalSubject("-evoria-baobab-lab", Array.Empty<GameObject>(), scar,
                Find(tree, "Anchor_Root_Front"), null, null);
            run.ConfigureBenchmarkLayout(24f, "Baobab_Foliage_", "Baobab_Petioles_");
            parent.AddComponent<BaobabLabControls>().Configure(tree.GetComponent<BaobabEnvironment>(), sky, rig.transform, null);
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).FirstOrDefault(t => t.name == name)
            ?? throw new InvalidOperationException($"Missing '{name}' on '{root.name}'.");
    }
}
