using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.Trees.Editor
{
    internal static class BanyanLibraryBuilder
    {
        internal const string Id = "TREE_BANYAN_HERO_01";
        internal const string Root = "Assets/_Project/Environment/Trees/Moraceae/Ficus/benghalensis";
        internal const string PrefabPath = Root + "/Prefabs/" + Id + ".prefab";
        private const string ModelPath = Root + "/Models/" + Id + ".fbx";
        private const string AccessoriesPath = Root + "/Models/Banyan_Accessories.fbx";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const float AlphaCutoff = .42f;

        [MenuItem("Evoria/Tree Laboratory/Import Indian Banyan")]
        public static void Import()
        {
            ImportPrefab();
            Integrate();
        }

        public static void ImportPrefab()
        {
            Directory.CreateDirectory(Root + "/Materials");
            Directory.CreateDirectory(Root + "/Prefabs");
            AssetDatabase.Refresh();
            ConfigureTextures();
            DiffusionProfileSettings diffusion = EnsureDiffusion();
            Dictionary<string, Material> materials = CreateMaterials(diffusion);
            ConfigureModel(ModelPath, true, materials);
            ConfigureModel(AccessoriesPath, false, materials);
            CreatePrefabs();
            AssetDatabase.SaveAssets();
            Validate();
        }

        internal static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        internal static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private static void ConfigureTextures()
        {
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool mask = name.EndsWith("_Mask", StringComparison.Ordinal);
                bool atlas = name.StartsWith("T_Banyan_Leaf_", StringComparison.Ordinal)
                    || name.StartsWith("T_Banyan_Sprig_", StringComparison.Ordinal);
                bool coverage = name == "T_Banyan_Sprig_BaseColor";
                bool normal = name.EndsWith("_Normal", StringComparison.Ordinal);
                importer.textureType = normal ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = color;
                importer.alphaSource = coverage || mask ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                importer.alphaIsTransparency = coverage;
                importer.mipmapEnabled = true;
                importer.mipMapsPreserveCoverage = coverage;
                importer.alphaTestReferenceValue = AlphaCutoff;
                importer.wrapMode = atlas ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.filterMode = FilterMode.Trilinear;
                importer.anisoLevel = atlas ? 4 : 8;
                importer.maxTextureSize = 2048;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                var windows = importer.GetPlatformTextureSettings("Standalone");
                windows.overridden = true;
                windows.format = normal ? TextureImporterFormat.BC5 : TextureImporterFormat.BC7;
                windows.maxTextureSize = 2048;
                importer.SetPlatformTextureSettings(windows);
                importer.SaveAndReimport();
            }
        }

        private static void ConfigureModel(string path, bool skin, Dictionary<string, Material> materials)
        {
            var importer = (ModelImporter)AssetImporter.GetAtPath(path) ?? throw new FileNotFoundException(path);
            importer.globalScale = 1f;
            importer.useFileScale = true;
            importer.bakeAxisConversion = true;
            importer.preserveHierarchy = true;
            importer.isReadable = false;
            importer.optimizeGameObjects = false;
            importer.animationType = skin ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
            importer.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
            importer.skinWeights = ModelImporterSkinWeights.Custom;
            importer.maxBonesPerVertex = 2;
            importer.importAnimation = false;
            importer.importNormals = ModelImporterNormals.Import;
            importer.importTangents = ModelImporterTangents.CalculateMikk;
            importer.importCameras = false;
            importer.importLights = false;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            importer.meshCompression = ModelImporterMeshCompression.Off;
            foreach (var (name, mat) in materials)
                importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), name), mat);
            importer.SaveAndReimport();
        }

        private static DiffusionProfileSettings EnsureDiffusion()
        {
            string path = Root + "/Materials/DP_BanyanLeaf.asset";
            var diffusion = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (diffusion == null)
            {
                diffusion = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                diffusion.scatteringDistance = new Color(.31f, .61f, .185f);
                diffusion.transmissionTint = new Color(.46f, .68f, .20f);
                AssetDatabase.CreateAsset(diffusion, path);
            }

            var volume = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>()?.volumeProfile
                ?? throw new InvalidOperationException("Missing HDRP default Volume Profile.");
            if (!volume.TryGet(out DiffusionProfileList list))
            {
                list = volume.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, volume);
                EditorUtility.SetDirty(volume);
            }
            var current = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (!current.Contains(diffusion))
            {
                if (current.Count(profile => profile != null) >= 15)
                    throw new InvalidOperationException("The HDRP default diffusion profile list is full.");
                list.diffusionProfiles.Override(current.Where(profile => profile != null).Append(diffusion).ToArray());
                EditorUtility.SetDirty(list);
            }
            return diffusion;
        }

        private static Dictionary<string, Material> CreateMaterials(DiffusionProfileSettings diffusion)
        {
            var shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit unavailable.");
            var result = new Dictionary<string, Material>();
            foreach (var (suffix, maps, tint, twoSided, transmit, clip, bump) in new[]
            {
                ("Bark", "Bark", Color.white, false, false, false, .73f),
                ("Aerial", "Bark", new Color(.88f, .50f, .29f), false, false, false, .57f),
                ("Twig", "Bark", new Color(.75f, .77f, .40f), true, false, false, .45f),
                ("Leaf", "Leaf", Color.white, true, true, false, .70f),
                ("LeafDetail", "Leaf", Color.white, true, true, false, .78f),
                ("Sprig", "Sprig", Color.white, true, true, true, .48f),
                ("Fig", "Fig", Color.white, false, false, false, .66f),
                ("FigGreen", "Fig", new Color(.25f, 2.64f, .50f), false, false, false, .66f),
                ("Moss", "Leaf", new Color(.50f, .52f, .24f), true, false, false, .51f),
                ("Fern", "Leaf", new Color(.71f, 1.02f, .55f), true, true, false, .58f),
                ("Litter", "Leaf", Color.white, true, false, false, .65f),
            })
            {
                string name = "M_Banyan_" + suffix;
                string path = $"{Root}/Materials/{name}.mat";
                var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (mat == null)
                {
                    mat = new Material(shader) { name = name };
                    AssetDatabase.CreateAsset(mat, path);
                }
                string texture = $"{Root}/Textures/T_Banyan_{maps}_";
                mat.SetColor("_BaseColor", tint);
                mat.SetTexture("_BaseColorMap", Load<Texture2D>(texture + "BaseColor.png"));
                mat.SetTexture("_NormalMap", Load<Texture2D>(texture + "Normal.png"));
                mat.SetTexture("_MaskMap", Load<Texture2D>(texture + "Mask.png"));
                mat.SetFloat("_Metallic", 0f);
                mat.SetFloat("_NormalScale", bump);
                mat.SetFloat("_DoubleSidedEnable", twoSided ? 1f : 0f);
                mat.SetFloat("_DoubleSidedNormalMode", 1f);
                mat.SetFloat("_AlphaCutoffEnable", clip ? 1f : 0f);
                mat.SetFloat("_AlphaCutoff", AlphaCutoff);
                mat.SetFloat("_UseShadowThreshold", 0f);
                mat.SetFloat("_EnableGeometricSpecularAA", 1f);
                if (transmit)
                {
                    mat.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    mat.SetTexture("_ThicknessMap", Load<Texture2D>(texture + "Thickness.png"));
                    mat.SetVector("_ThicknessRemap", new Vector4(.12f, .52f, 0f, 0f));
                    HDMaterial.SetDiffusionProfile(mat, diffusion);
                }
                mat.enableInstancing = true;
                HDMaterial.ValidateMaterial(mat);
                EditorUtility.SetDirty(mat);
                result.Add(name, mat);
            }
            return result;
        }

        private static void CreatePrefabs()
        {
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                GameObject root = InScene(Id, scene);
                var model = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(ModelPath), scene);
                model.name = "Geometry, Wind and Attachments";
                model.transform.SetParent(root.transform, false);

                foreach (var filter in model.GetComponentsInChildren<MeshFilter>())
                {
                    if (!filter.name.StartsWith("COL_", StringComparison.Ordinal))
                        continue;
                    filter.GetComponent<MeshRenderer>().enabled = false;
                    filter.gameObject.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                }
                Find(model, "UnitReference_1m").gameObject.SetActive(false);
                var renderers = model.GetComponentsInChildren<Renderer>();
                foreach (var renderer in renderers.OfType<SkinnedMeshRenderer>())
                {
                    renderer.quality = SkinQuality.Bone2;
                    renderer.skinnedMotionVectors = true;
                    renderer.updateWhenOffscreen = false;
                    Bounds bounds = renderer.localBounds;
                    bounds.Expand(1f);
                    renderer.localBounds = bounds;
                }

                var group = root.AddComponent<LODGroup>();
                group.fadeMode = LODFadeMode.CrossFade;
                group.animateCrossFading = false;
                var cutoffs = new[] { .56f, .24f, .045f };
                var lods = cutoffs.Select((height, i) => new LOD(height,
                    renderers.Where(r => r.name.EndsWith($"_LOD{i}", StringComparison.Ordinal)).ToArray()) { fadeTransitionWidth = .14f }).ToArray();
                group.SetLODs(lods);
                group.RecalculateBounds();

                var skeleton = model.GetComponentsInChildren<Transform>().Where(t => t.name.StartsWith("Wind_", StringComparison.Ordinal))
                    .Select((joint, i) =>
                    {
                        var (degrees, rate) = joint.name.Split('_')[1] switch
                        {
                            "Limb" => (.39f, .77f),
                            "Branch" => (1.22f, 1.57f),
                            "Twig" => (3.1f, 4.1f),
                            "Root" => (2.85f, 1.17f),
                            _ => throw new InvalidOperationException($"Unknown wind tier {joint.name}."),
                        };
                        return new BanyanEnvironment.WindJoint { axis = joint, rest = joint.localRotation,
                            phase = i * 2.3999632f % (2f * Mathf.PI), degrees = degrees, rate = rate };
                    }).ToArray();
                BanyanEnvironment environment = root.AddComponent<BanyanEnvironment>();
                environment.Configure(skeleton, renderers.Where(r => r.name.StartsWith("Banyan_FusedWood", StringComparison.Ordinal)
                        || r.name.StartsWith("Banyan_Branch", StringComparison.Ordinal) || r.name.StartsWith("Banyan_Aerial", StringComparison.Ordinal)
                        || r.name.StartsWith("Banyan_Petiole", StringComparison.Ordinal) || r.name.StartsWith("Banyan_Shoot", StringComparison.Ordinal)).ToArray(),
                    renderers.Where(BanyanLaboratoryRun.IsCanopy).ToArray());
                SavePrefab(root, PrefabPath);

                foreach (var filter in Load<GameObject>(AccessoriesPath).GetComponentsInChildren<MeshFilter>())
                {
                    var accessory = InScene(filter.name, scene);
                    accessory.AddComponent<MeshFilter>().sharedMesh = filter.sharedMesh;
                    accessory.AddComponent<MeshRenderer>().sharedMaterials = filter.GetComponent<MeshRenderer>().sharedMaterials;
                    SavePrefab(accessory, $"{Root}/Prefabs/{filter.name}.prefab");
                }
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static void SavePrefab(GameObject root, string path)
        {
            if (PrefabUtility.SaveAsPrefabAsset(root, path) == null)
                throw new IOException("Unable to save " + path);
        }

        internal static GameObject InScene(string name, Scene scene)
        {
            var obj = new GameObject(name);
            SceneManager.MoveGameObjectToScene(obj, scene);
            return obj;
        }

        public static void Integrate()
        {
            Scene scene = SceneManager.GetSceneByPath(Laboratory);
            bool alreadyOpen = scene.isLoaded;
            if (!alreadyOpen)
                scene = EditorSceneManager.OpenScene(Laboratory, OpenSceneMode.Additive);
            if (scene.isDirty)
                throw new InvalidOperationException("Save the existing changes to TreeLaboratory before adding a tree.");
            try
            {
                var roots = scene.GetRootGameObjects();
                var existing = roots.SingleOrDefault(o => o.name == Id);
                if (existing != null)
                {
                    Debug.Log($"Indian banyan already placed at {existing.transform.position}.");
                    return;
                }
                var surface = roots.SelectMany(o => o.GetComponentsInChildren<MeshCollider>())
                    .Single(c => c.name == "TreeLaboratory_Ground");
                var otherTrees = roots.Where(o => o.GetComponent<LODGroup>() != null).Select(o => o.transform.position).ToArray();
                Physics.SyncTransforms();
                Vector3 spot = new[] { new Vector2(-32, 3), new Vector2(-33, 37), new Vector2(0, 36), new Vector2(36, 36),
                        new Vector2(-32, -36), new Vector2(35, -32), new Vector2(4, -75), new Vector2(-46, 51) }
                    .Select(p => new Vector3(p.x, 20f, p.y))
                    .Where(p => otherTrees.All(tree => (new Vector2(tree.x, tree.z) - new Vector2(p.x, p.z)).magnitude >= 30.8f))
                    .Select(p => surface.Raycast(new Ray(p, Vector3.down), out RaycastHit hit, 45f) ? hit.point : new Vector3(0, float.NaN, 0))
                    .First(p => float.IsFinite(p.y));
                var placed = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(PrefabPath), scene);
                placed.transform.position = spot;
                PrefabUtility.RecordPrefabInstancePropertyModifications(placed.transform);
                var lighting = roots.Select(o => o.GetComponent<TreeLaboratoryLighting>()).First(s => s != null);
                placed.AddComponent<BanyanLabSurface>().Configure(lighting, placed.GetComponent<BanyanEnvironment>());
                EditorSceneManager.MarkSceneDirty(scene);
                if (!EditorSceneManager.SaveScene(scene))
                    throw new IOException(Laboratory);
                Debug.Log($"Indian banyan installed in TreeLaboratory at {spot}.");
            }
            finally
            {
                if (!alreadyOpen)
                    EditorSceneManager.CloseScene(scene, true);
            }
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Indian Banyan")]
        public static void Validate()
        {
            var prefab = Load<GameObject>(PrefabPath);
            var reference = Find(Load<GameObject>(ModelPath), "UnitReference_1m").GetComponent<MeshRenderer>().bounds.size;
            if ((reference - Vector3.one).sqrMagnitude > .00001f)
                throw new InvalidOperationException($"FBX scale failed: expected 1 m, measured {reference}.");
            var physics = prefab.GetComponentsInChildren<MeshCollider>();
            if (physics.Length < 12 || physics.Length > 24 || physics.Any(c => c.sharedMesh == null))
                throw new InvalidOperationException("The stem, prop roots and surface roots need collision meshes.");
            var levels = prefab.GetComponent<LODGroup>().GetLODs();
            if (levels.Length != 3 || Find(prefab, "Anchor_Prop_08_Upper") == null)
                throw new InvalidOperationException("The prefab needs three LODs and all nine grounded pillars.");
            var textureSet = new HashSet<Texture>();
            var summary = new StringBuilder("Unity ").AppendLine(Application.unityVersion);
            summary.AppendLine($"Unit control {reference} m. Compound collider meshes {physics.Length}.");
            for (int i = 0; i < levels.Length; i++)
            {
                long triangles = 0, vertices = 0, bytes = 0, foliage = 0;
                int skins = 0;
                Bounds world = levels[i].renderers[0].bounds;
                foreach (var renderer in levels[i].renderers)
                {
                    world.Encapsulate(renderer.bounds);
                    var skin = renderer as SkinnedMeshRenderer;
                    Mesh mesh = skin ? skin.sharedMesh : renderer.GetComponent<MeshFilter>().sharedMesh;
                    if (skin)
                    {
                        skins++;
                        if (skin.bones.Length == 0 || skin.bones.Any(bone => bone == null)
                            || !mesh.HasVertexAttribute(VertexAttribute.Color))
                            throw new InvalidOperationException($"Lost wind data on {renderer.name}.");
                    }
                    if (!mesh.HasVertexAttribute(VertexAttribute.Normal) || !mesh.HasVertexAttribute(VertexAttribute.Tangent)
                        || !mesh.HasVertexAttribute(VertexAttribute.TexCoord0))
                        throw new InvalidOperationException($"Missing surface basis on {renderer.name}.");
                    vertices += mesh.vertexCount;
                    bytes += Profiler.GetRuntimeMemorySizeLong(mesh);
                    for (int s = 0; s < mesh.subMeshCount; s++)
                    {
                        long count = mesh.GetIndexCount(s) / 3;
                        triangles += count;
                        if (BanyanLaboratoryRun.IsCanopy(renderer))
                            foliage += count;
                    }
                    foreach (var mat in renderer.sharedMaterials)
                    {
                        if (!mat || !mat.name.StartsWith("M_Banyan_", StringComparison.Ordinal) || mat.shader.name != "HDRP/Lit")
                            throw new InvalidOperationException($"Unmapped HDRP material on {renderer.name}.");
                        foreach (string property in new[] { "_BaseColorMap", "_MaskMap", "_NormalMap", "_ThicknessMap" })
                            if (mat.GetTexture(property) is Texture t)
                                textureSet.Add(t);
                    }
                }
                if (skins < 4 || world.size.y < 18f || world.size.y > 24f || world.size.x < 28f || world.size.x > 36f)
                    throw new InvalidOperationException($"LOD{i} bounds or skin incomplete: {world.size} / {skins}");
                summary.AppendLine(FormattableString.Invariant($"LOD{i},{levels[i].screenRelativeTransitionHeight:F3},{levels[i].renderers.Length},{vertices},{triangles},{foliage},{bytes},{world.size.x:F3},{world.size.y:F3},{world.size.z:F3}"));
            }
            summary.AppendLine($"Textures: {textureSet.Count}. Runtime bytes reported by Unity: {textureSet.Sum(Profiler.GetRuntimeMemorySizeLong)}.");
            Debug.Log(summary.ToString());
            const string output = "-evoria-banyan-audit";
            string[] arguments = System.Environment.GetCommandLineArgs();
            int where = Array.IndexOf(arguments, output);
            if (where >= 0 && where + 1 < arguments.Length)
                File.WriteAllText(arguments[where + 1], summary.ToString());
        }
    }
}
