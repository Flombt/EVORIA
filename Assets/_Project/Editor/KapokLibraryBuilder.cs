using System;
using System.Collections.Generic;
using System.Globalization;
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
    internal static class KapokLibraryBuilder
    {
        private const string Id = "TREE_KAPOK_HERO_01";
        private const string Root = "Assets/_Project/Environment/Trees/Malvaceae/Ceiba/pentandra";
        private const string MainModel = Root + "/" + Id + ".fbx";
        private const string OrganModel = Root + "/" + Id + "_Organs.fbx";
        private const string PrefabPath = Root + "/" + Id + ".prefab";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const float Cutoff = .42f;
        private static readonly float[] LodHeights = { .75f, .285f, .026f };
        private static readonly string[] Organs = { "Flower", "FlowerBud", "GreenCapsule", "DryCapsule", "OpenCapsule", "FallenCapsule" };

        [MenuItem("Evoria/Tree Laboratory/Import Kapok and Place in Laboratory")]
        public static void ImportAndPlace()
        {
            Import();
            PlaceInLaboratory();
        }

        public static void Import()
        {
            ConfigureImports();
            DiffusionProfileSettings diffusion = SetupDiffusion();
            var materials = CreateMaterials(diffusion);
            BuildPrefab(Load<GameObject>(MainModel), materials);
            BuildOrganPrefabs(Load<GameObject>(OrganModel), materials["Kapok_Organ"]);
            AssetDatabase.SaveAssets();
            Validate();
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void EnsureFolder(string directory)
        {
            string path = Root + "/" + directory;
            if (!AssetDatabase.IsValidFolder(path))
                AssetDatabase.CreateFolder(Root, directory);
        }

        private static void ConfigureImports()
        {
            foreach (string path in new[] { MainModel, OrganModel })
            {
                var importer = (ModelImporter)AssetImporter.GetAtPath(path) ?? throw new FileNotFoundException(path);
                importer.globalScale = 1f;
                importer.useFileScale = true;
                importer.bakeAxisConversion = true;
                importer.preserveHierarchy = true;
                importer.importCameras = false;
                importer.importLights = false;
                importer.importAnimation = false;
                importer.animationType = path == MainModel ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
                importer.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
                importer.optimizeGameObjects = false;
                importer.importNormals = ModelImporterNormals.Import;
                importer.importTangents = ModelImporterTangents.CalculateMikk;
                importer.meshCompression = ModelImporterMeshCompression.Off;
                importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                importer.SaveAndReimport();
            }
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var texture = (TextureImporter)AssetImporter.GetAtPath(path);
                bool cards = name == "T_Kapok_LeafCard_BaseColor";
                bool mask = name.EndsWith("_Mask", StringComparison.Ordinal);
                texture.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                texture.sRGBTexture = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                texture.alphaSource = cards || mask ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                texture.alphaIsTransparency = cards;
                texture.mipmapEnabled = true;
                texture.mipMapsPreserveCoverage = cards;
                texture.alphaTestReferenceValue = Cutoff;
                texture.npotScale = TextureImporterNPOTScale.None;
                texture.wrapMode = name.StartsWith("T_Kapok_Bark_", StringComparison.Ordinal)
                    ? TextureWrapMode.Repeat : TextureWrapMode.Clamp;
                texture.filterMode = FilterMode.Trilinear;
                texture.anisoLevel = cards ? 4 : 8;
                texture.maxTextureSize = 2048;
                texture.textureCompression = TextureImporterCompression.CompressedHQ;
                texture.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings SetupDiffusion()
        {
            string path = Root + "/DP_KapokLeaf.asset";
            var diffusion = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (diffusion == null)
            {
                diffusion = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(diffusion, path);
            }
            diffusion.scatteringDistance = new Color(.28f, .47f, .13f);
            diffusion.transmissionTint = new Color(.54f, .72f, .25f);
            EditorUtility.SetDirty(diffusion);

            var settings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            var profile = settings?.volumeProfile ?? throw new InvalidOperationException("HDRP default volume is missing.");
            if (!profile.TryGet(out DiffusionProfileList list))
            {
                list = profile.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, profile);
                EditorUtility.SetDirty(profile);
            }
            var entries = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (!entries.Contains(diffusion))
            {
                if (entries.Count(entry => entry != null) >= 15)
                    throw new InvalidOperationException("HDRP has no free default diffusion profile slot.");
                list.diffusionProfiles.Override(entries.Where(entry => entry != null).Append(diffusion).ToArray());
                EditorUtility.SetDirty(list);
            }
            AssetDatabase.SaveAssets();
            return diffusion;
        }

        private static Dictionary<string, Material> CreateMaterials(DiffusionProfileSettings diffusion)
        {
            EnsureFolder("Materials");
            var materials = new Dictionary<string, Material>();
            Shader lit = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
            foreach (string label in new[] { "Bark", "Leaf", "LeafCard", "Organ", "Habitat" })
            {
                string path = $"{Root}/Materials/M_Kapok_{label}.mat";
                Material material = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (material == null)
                {
                    material = new Material(lit);
                    AssetDatabase.CreateAsset(material, path);
                }
                bool cards = label == "LeafCard";
                bool foliage = cards || label == "Leaf";
                Texture2D Map(string channel) => Load<Texture2D>($"{Root}/Textures/T_Kapok_{label}_{channel}.png");

                material.SetTexture("_BaseColorMap", Map("BaseColor"));
                material.SetTexture("_NormalMap", cards ? null : Map("Normal"));
                material.SetTexture("_MaskMap", cards ? null : Map("Mask"));
                material.SetFloat("_NormalScale", label == "Bark" ? .84f : .72f);
                material.SetFloat("_Metallic", 0f);
                material.SetFloat("_Smoothness", .32f);
                material.SetFloat("_DoubleSidedEnable", label == "Bark" ? 0f : 1f);
                material.SetFloat("_DoubleSidedNormalMode", 1f);
                material.SetFloat("_AlphaCutoffEnable", cards ? 1f : 0f);
                material.SetFloat("_AlphaCutoff", Cutoff);
                material.SetFloat("_UseShadowThreshold", 0f);
                material.SetFloat("_EnableGeometricSpecularAA", 1f);
                if (foliage)
                {
                    material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    material.SetFloat("_Thickness", .25f);
                    material.SetTexture("_ThicknessMap", cards ? null : Map("Thickness"));
                    material.SetVector("_ThicknessRemap", new Vector4(.093f, .70f, 0f, 0f));
                    HDMaterial.SetDiffusionProfile(material, diffusion);
                }
                material.enableInstancing = true;
                HDMaterial.ValidateMaterial(material);
                EditorUtility.SetDirty(material);
                materials.Add("Kapok_" + label, material);
            }
            return materials;
        }

        private static void BuildPrefab(GameObject model, Dictionary<string, Material> materials)
        {
            var preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = NewObject(Id, preview);
                var meshes = (GameObject)PrefabUtility.InstantiatePrefab(model, preview);
                PrefabUtility.UnpackPrefabInstance(meshes, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                meshes.name = "Ceiba Meshes and Wind Rig";
                meshes.transform.SetParent(root.transform, false);
                foreach (var old in meshes.GetComponentsInChildren<LODGroup>(true))
                    Object.DestroyImmediate(old);
                foreach (var animator in meshes.GetComponentsInChildren<Animator>(true))
                    Object.DestroyImmediate(animator);

                Transform scale = Find(meshes, "Kapok_UnitReference_1m");
                Object.DestroyImmediate(scale.gameObject);
                GameObject roots = Find(meshes, "COL_KapokRoots").gameObject;
                var filter = roots.GetComponent<MeshFilter>();
                roots.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                Object.DestroyImmediate(roots.GetComponent<MeshRenderer>());
                Object.DestroyImmediate(filter);
                AddTrunkColliders(root, meshes);

                Renderer[] renderers = meshes.GetComponentsInChildren<Renderer>();
                foreach (Renderer renderer in renderers)
                {
                    renderer.sharedMaterials = renderer.sharedMaterials.Select(source => materials[source.name]).ToArray();
                    renderer.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    if (renderer is SkinnedMeshRenderer skin)
                    {
                        Bounds bounds = skin.localBounds;
                        bounds.Expand(1.26f / Mathf.Max(.001f, Mathf.Abs(skin.transform.lossyScale.x)));
                        skin.localBounds = bounds;
                        skin.skinnedMotionVectors = true;
                        skin.quality = SkinQuality.Bone4;
                    }
                }

                SetLods(root.AddComponent<LODGroup>(), LodHeights.Select((height, i) =>
                    new LOD(height, renderers.Where(r => r.name.StartsWith($"Kapok_LOD{i}_", StringComparison.Ordinal)).ToArray())).ToArray());
                GameObject Season(string label)
                {
                    var group = NewObject("Phenology " + label, preview, root.transform);
                    var members = renderers.Where(r => r.name.StartsWith($"Kapok_Season_{label}_", StringComparison.Ordinal)).ToArray();
                    foreach (var item in members)
                        item.transform.SetParent(group.transform, true);
                    SetLods(group.AddComponent<LODGroup>(), new[] { new LOD(.17f, members) });
                    return group;
                }
                var bloom = Season("Bloom");
                var green = Season("GreenFruit");
                var ripe = Season("RipeFruit");
                var habitats = renderers.Where(r => r.name.StartsWith("Kapok_Habitat_", StringComparison.Ordinal)).ToArray();
                if (habitats.Length > 0)
                {
                    var patches = NewObject("Optional Basal Microhabitats", preview, root.transform);
                    foreach (var renderer in habitats)
                        renderer.transform.SetParent(patches.transform, true);
                    SetLods(patches.AddComponent<LODGroup>(), new[] { new LOD(.20f, habitats) });
                }
                KapokEnvironment.WindJoint[] joints = meshes.GetComponentsInChildren<Transform>(true)
                    .Where(t => Tier(t) >= 0)
                    .Select((joint, i) => new KapokEnvironment.WindJoint
                    {
                        axis = joint, rest = joint.localRotation, tier = Tier(joint), phase = i * 2.3999632f % (2 * Mathf.PI)
                    }).ToArray();
                root.AddComponent<KapokEnvironment>().Configure(joints,
                    renderers.Where(r => r.name.Contains("_FusedWood") || r.name.Contains("_Twig_")).ToArray(),
                    renderers.Where(r => r.name.StartsWith("Kapok_LOD", StringComparison.Ordinal) && r.name.Contains("_Leaf_")).ToArray(),
                    bloom, green, ripe);
                if (PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) == null)
                    throw new IOException(PrefabPath);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static void AddTrunkColliders(GameObject root, GameObject model)
        {
            var group = NewObject("Static Trunk Colliders", root.scene, root.transform);
            Vector3 right = Find(model, "Axis_Right").position.normalized;
            Vector3 front = Find(model, "Axis_Front").position.normalized;
            Vector3 P(float x, float y, float z) => right * x - front * y + Vector3.up * z;
            Vector3[] joints = { P(-.08f, .10f, 4.65f), P(-.18f, .22f, 10.95f),
                P(-.055f, .24f, 17.25f), P(.11f, .33f, 22.45f) };
            float[] radii = { .70f, .61f, .52f };
            for (int i = 0; i < radii.Length; i++)
            {
                var part = NewObject("Trunk Segment " + (i + 1), root.scene, group.transform);
                part.transform.localPosition = (joints[i] + joints[i + 1]) * .5f;
                part.transform.localRotation = Quaternion.FromToRotation(Vector3.up, joints[i + 1] - joints[i]);
                var capsule = part.AddComponent<CapsuleCollider>();
                capsule.radius = radii[i];
                capsule.height = Vector3.Distance(joints[i], joints[i + 1]) + radii[i] * 1.7f;
            }
        }

        private static void BuildOrganPrefabs(GameObject model, Material material)
        {
            EnsureFolder("Accessories");
            var preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var parts = (GameObject)PrefabUtility.InstantiatePrefab(model, preview);
                foreach (string name in Organs)
                {
                    Transform source = Find(parts, "Kapok_Organ_" + name);
                    var root = NewObject("Kapok_" + name, preview);
                    var copy = Object.Instantiate(source.gameObject);
                    SceneManager.MoveGameObjectToScene(copy, preview);
                    copy.name = "Organ";
                    copy.transform.SetPositionAndRotation(source.position, source.rotation);
                    copy.transform.localScale = source.lossyScale;
                    copy.transform.SetParent(root.transform, true);
                    copy.GetComponent<MeshRenderer>().sharedMaterial = material;
                    string path = $"{Root}/Accessories/Kapok_{name}.prefab";
                    if (PrefabUtility.SaveAsPrefabAsset(root, path) == null)
                        throw new IOException(path);
                }
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static void SetLods(LODGroup owner, LOD[] levels)
        {
            for (int i = 0; i < levels.Length; i++)
            {
                if (levels[i].renderers.Length == 0)
                    throw new InvalidOperationException($"Empty LOD {i} on {owner.name}.");
                levels[i].fadeTransitionWidth = .14f;
            }
            owner.fadeMode = LODFadeMode.CrossFade;
            owner.animateCrossFading = false;
            owner.SetLODs(levels);
            owner.RecalculateBounds();
        }

        private static int Tier(Transform joint) => joint.name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 0 :
            joint.name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 1 :
            joint.name.StartsWith("Wind_Leaf_", StringComparison.Ordinal) ? 2 : -1;

        private static GameObject NewObject(string name, Scene scene, Transform parent = null)
        {
            var result = new GameObject(name);
            SceneManager.MoveGameObjectToScene(result, scene);
            if (parent != null)
                result.transform.SetParent(parent, false);
            return result;
        }

        private static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        public static void PlaceInLaboratory()
        {
            var prefab = Load<GameObject>(PrefabPath);
            Scene scene = SceneManager.GetSceneByPath(Laboratory);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(Laboratory, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            GameObject[] roots = scene.GetRootGameObjects();
            GameObject oak = roots.Single(r => r.name == "TREE_OAK_HERO_01");
            var ground = roots.SelectMany(r => r.GetComponentsInChildren<MeshCollider>()).Single(c => c.name == "TreeLaboratory_Ground");
            var lighting = roots.Select(r => r.GetComponent<TreeLaboratoryLighting>()).Single(c => c != null);
            var capture = roots.SelectMany(r => r.GetComponentsInChildren<Camera>()).Single(c => c.name == "Reference Camera");
            var exploration = roots.SelectMany(r => r.GetComponentsInChildren<Camera>()).Single(c => c.CompareTag("MainCamera"));
            GameObject kapok = roots.SingleOrDefault(r => r.name == Id);
            if (kapok == null)
            {
                Vector3 right = (Find(oak, "Axis_Right").position - oak.transform.position).normalized;
                Vector3 front = (Find(oak, "Axis_Front").position - oak.transform.position).normalized;
                Vector3 location = oak.transform.position + right * 61f - front * 19f;
                Physics.SyncTransforms();
                if (!ground.Raycast(new Ray(location + Vector3.up * 25, Vector3.down), out var soil, 55))
                    throw new InvalidOperationException("Kapok comparison plot is outside the laboratory ground.");
                kapok = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                kapok.transform.position = soil.point;
                PrefabUtility.RecordPrefabInstancePropertyModifications(kapok.transform);
                Undo.RegisterCreatedObjectUndo(kapok, "Place Kapok in Tree Laboratory");
            }
            var diagnostic = roots.SingleOrDefault(r => r.name == "Kapok Laboratory Diagnostics");
            if (diagnostic == null)
            {
                diagnostic = NewObject("Kapok Laboratory Diagnostics", scene);
                diagnostic.AddComponent<KapokLaboratoryRun>();
                Undo.RegisterCreatedObjectUndo(diagnostic, "Add Kapok laboratory controls");
            }
            var run = diagnostic.GetComponent<KapokLaboratoryRun>();
            Undo.RecordObject(run, "Configure Kapok laboratory controls");
            run.Configure(kapok, capture, exploration, lighting, ground,
                Load<GameObject>(Root + "/Accessories/Kapok_GreenCapsule.prefab"),
                Load<GameObject>(Root + "/Accessories/Kapok_OpenCapsule.prefab"));
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException(Laboratory);
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Kapok Import")]
        public static void Validate()
        {
            GameObject prefab = Load<GameObject>(PrefabPath);
            Transform modelReference = Find(Load<GameObject>(MainModel), "Kapok_UnitReference_1m");
            Vector3 metre = modelReference.GetComponent<MeshRenderer>().bounds.size;
            if ((metre - new Vector3(.248f, 1f, .17f)).sqrMagnitude > .000009f)
                throw new InvalidOperationException($"Kapok axis or metre mismatch: {metre:F5}");
            var lod = prefab.GetComponent<LODGroup>();
            var levels = lod.GetLODs();
            if (levels.Length != 3 || prefab.GetComponentInChildren<MeshCollider>()?.sharedMesh == null ||
                prefab.GetComponentsInChildren<CapsuleCollider>().Length != 3 || prefab.GetComponent<KapokEnvironment>() == null)
                throw new InvalidOperationException("Incomplete Kapok prefab structure.");
            if (Find(prefab, "Anchor_Ground").position.sqrMagnitude > .000004f)
                throw new InvalidOperationException("Kapok pivot moved from grade.");
            if (prefab.GetComponentsInChildren<Transform>(true).Count(t => Tier(t) >= 0) != 30)
                throw new InvalidOperationException("Incomplete Kapok wind rig.");

            var culture = CultureInfo.InvariantCulture;
            var evidence = new StringBuilder($"editor={Application.unityVersion}\nmetre={metre.ToString("F5", culture)}\n");
            long previous = long.MaxValue;
            var textures = new HashSet<Texture>();
            for (int i = 0; i < levels.Length; i++)
            {
                int vertices = 0;
                long triangles = 0, memory = 0, maxVertexBuffer = 0;
                var bounds = levels[i].renderers[0].bounds;
                var usedMaterials = new HashSet<Material>();
                foreach (var renderer in levels[i].renderers)
                {
                    if (renderer is not SkinnedMeshRenderer skin || skin.sharedMesh == null)
                        throw new InvalidOperationException($"Missing skinned mesh on {renderer.name}");
                    Mesh mesh = skin.sharedMesh;
                    if (mesh.bindposes.Length == 0 || mesh.vertexCount != mesh.uv.Length ||
                        mesh.vertexCount != mesh.tangents.Length || mesh.vertexCount != mesh.normals.Length ||
                        mesh.vertexCount != mesh.colors.Length)
                        throw new InvalidOperationException($"Missing tangent basis, skin or wind channels on {mesh.name}.");
                    if (renderer.name.Contains("_Leaf_") && !mesh.colors.Any(c => c.a > .25f))
                        throw new InvalidOperationException($"No leaf flutter data on {mesh.name}.");
                    foreach (Material material in renderer.sharedMaterials)
                    {
                        if (material == null || material.shader.name != "HDRP/Lit" || material.GetTexture("_BaseColorMap") == null)
                            throw new InvalidOperationException($"Incomplete HDRP material on {renderer.name}.");
                        usedMaterials.Add(material);
                        foreach (string property in material.GetTexturePropertyNames())
                        {
                            Texture texture = material.GetTexture(property);
                            if (texture != null && AssetDatabase.GetAssetPath(texture).StartsWith(Root, StringComparison.Ordinal))
                                textures.Add(texture);
                        }
                    }
                    for (int s = 0; s < mesh.subMeshCount; s++)
                        triangles += mesh.GetIndexCount(s) / 3;
                    int stride = 0;
                    for (int stream = 0; stream < mesh.vertexBufferCount; stream++)
                        stride += mesh.GetVertexBufferStride(stream);
                    maxVertexBuffer = Math.Max(maxVertexBuffer, (long)stride * mesh.vertexCount);
                    vertices += mesh.vertexCount;
                    memory += Profiler.GetRuntimeMemorySizeLong(mesh);
                    bounds.Encapsulate(renderer.bounds);
                }
                if (triangles >= previous || bounds.max.y < 39.5f || bounds.max.y > 43.5f ||
                    bounds.size.x < 21f || bounds.size.x > 32f || bounds.size.z < 19f || bounds.size.z > 32f)
                    throw new InvalidOperationException($"Invalid Kapok LOD {i}: {triangles} triangles, {bounds}.");
                previous = triangles;
                evidence.AppendLine(FormattableString.Invariant(
                    $"LOD{i} triangles={triangles} vertices={vertices} renderers={levels[i].renderers.Length} materials={usedMaterials.Count} runtime_mesh_bytes={memory} max_vertex_buffer_bytes={maxVertexBuffer} bounds={bounds.size.ToString("F3", culture)} top={bounds.max.y:F3}"));
            }
            foreach (string name in Organs)
                Load<GameObject>($"{Root}/Accessories/Kapok_{name}.prefab");
            evidence.AppendLine($"lod_texture_bytes={textures.Sum(texture => Profiler.GetRuntimeMemorySizeLong(texture))}");

            Scene empty = EditorSceneManager.NewPreviewScene();
            try
            {
                var sample = (GameObject)PrefabUtility.InstantiatePrefab(prefab, empty);
                sample.transform.position = new Vector3(4, .25f, -7f);
                sample.transform.rotation = Quaternion.Euler(0, 38f, 0);
                if (Vector3.Distance(Find(sample, "Anchor_Ground").position, sample.transform.position) > .002f)
                    throw new InvalidOperationException("Placed Kapok anchor is offset from the independent prefab.");
                evidence.AppendLine("standalone_preview_scene=pass");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(empty);
            }
            string output = Argument("-kapok-import-audit");
            if (output != null)
                File.WriteAllText(output, evidence.ToString());
            Debug.Log(evidence.ToString());
        }

        public static void BuildReviewPlayer()
        {
            string output = Argument("-kapok-build-path") ?? throw new ArgumentException("Supply -kapok-build-path followed by a Windows .exe path.");
            Directory.CreateDirectory(Path.GetDirectoryName(output));
            var build = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = new[] { Laboratory },
                locationPathName = output,
                target = BuildTarget.StandaloneWindows64,
                options = BuildOptions.Development,
            });
            if (build.summary.result != UnityEditor.Build.Reporting.BuildResult.Succeeded)
                throw new InvalidOperationException($"Kapok review Player build {build.summary.result}.");
        }

        public static void ImportPlaceAndBuild()
        {
            ImportAndPlace();
            BuildReviewPlayer();
        }

        private static string Argument(string key)
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int i = Array.IndexOf(args, key);
            return i >= 0 && i + 1 < args.Length ? args[i + 1] : null;
        }
    }
}
