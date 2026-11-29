using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using Evoria.Exploration;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.Trees.Editor
{
    internal static class BirchLibraryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Trees/Betulaceae/Betula/pendula";
        private const string Id = "TREE_BIRCH_HERO_01";
        private const string Model = Root + "/" + Id + ".fbx";
        private const string Modules = Root + "/Birch_BotanicalModules.fbx";
        private const string Prefab = Root + "/" + Id + ".prefab";
        private const string SharedLab = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string BirchLab = "Assets/_Project/Scenes/TreeLaboratoryBirch.unity";
        private const string DefaultVolume = "Assets/HDRPDefaultResources/DefaultSettingsVolumeProfile.asset";
        private const string Station = "Birch Review Station";

        [MenuItem("Evoria/Tree Laboratory/Import Birch")]
        public static void Import()
        {
            foreach (string folder in new[] { "Materials", "Prefabs" })
                Directory.CreateDirectory($"{Root}/{folder}");
            AssetDatabase.Refresh();
            ConfigureImports();
            var diffusion = InstallDiffusionProfile();
            var materials = CreateMaterials(diffusion);
            var preview = EditorSceneManager.NewPreviewScene();
            try
            {
                CreateTreePrefab(preview, materials);
                CreateAccessoryPrefabs(preview, materials);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
            AssetDatabase.SaveAssets();
            Validate();
        }

        [MenuItem("Evoria/Tree Laboratory/Set Up Birch Review Stations")]
        public static void SetUpStations()
        {
            if (!Application.isBatchMode && !EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
                return;
            var prefab = Load<GameObject>(Prefab);
            var setup = EditorSceneManager.GetSceneManagerSetup();
            try
            {
                var existing = EditorSceneManager.OpenScene(SharedLab, OpenSceneMode.Single);
                AddToSharedLab(existing, prefab);
                CreateReviewScene(existing, prefab);
            }
            finally
            {
                if (!Application.isBatchMode)
                    EditorSceneManager.RestoreSceneManagerSetup(setup);
            }
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void ConfigureImports()
        {
            foreach (string path in new[] { Model, Modules })
            {
                var importer = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new FileNotFoundException(path);
                importer.globalScale = 1;
                importer.useFileScale = true;
                importer.bakeAxisConversion = true;
                importer.preserveHierarchy = true;
                importer.importAnimation = false;
                importer.importCameras = false;
                importer.importLights = false;
                importer.importNormals = ModelImporterNormals.Import;
                importer.importTangents = ModelImporterTangents.CalculateMikk;
                importer.meshCompression = ModelImporterMeshCompression.Off;
                importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                importer.SaveAndReimport();
            }

            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                string name = Path.GetFileNameWithoutExtension(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool foliage = name.StartsWith("T_Birch_Leaf_", StringComparison.Ordinal) ||
                               name.StartsWith("T_Birch_Spray_", StringComparison.Ordinal);
                bool cutout = color && foliage && name.StartsWith("T_Birch_Spray_", StringComparison.Ordinal);
                importer.textureType = name.EndsWith("_Normal", StringComparison.Ordinal)
                    ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = color;
                importer.alphaSource = name.EndsWith("_Mask", StringComparison.Ordinal) || cutout
                    ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                importer.alphaIsTransparency = cutout;
                importer.mipmapEnabled = true;
                importer.mipMapsPreserveCoverage = cutout;
                importer.alphaTestReferenceValue = 0.40f;
                importer.wrapMode = foliage ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.anisoLevel = 8;
                importer.filterMode = FilterMode.Trilinear;
                importer.maxTextureSize = 4096;
                importer.npotScale = TextureImporterNPOTScale.None;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                importer.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings InstallDiffusionProfile()
        {
            string path = Root + "/DP_BirchLeaf.asset";
            var settings = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (settings == null)
            {
                settings = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                settings.scatteringDistance = new Color(0.19f, 0.32f, 0.088f);
                settings.transmissionTint = new Color(0.50f, 0.63f, 0.26f);
                AssetDatabase.CreateAsset(settings, path);
            }

            // HDRP resolves the project default in every scene, including a new empty scene.
            var volume = Load<VolumeProfile>(DefaultVolume);
            if (!volume.TryGet(out DiffusionProfileList list))
            {
                list = volume.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, volume);
                EditorUtility.SetDirty(volume);
            }
            var profiles = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (!profiles.Contains(settings))
            {
                list.diffusionProfiles.Override(profiles.Append(settings).ToArray());
                EditorUtility.SetDirty(list);
            }
            return settings;
        }

        private static Texture2D Texture(string set, string channel) =>
            Load<Texture2D>($"{Root}/Textures/T_Birch_{set}_{channel}.png");

        private static Dictionary<string, Material> CreateMaterials(DiffusionProfileSettings diffusion)
        {
            var materials = new Dictionary<string, Material>(StringComparer.Ordinal);
            var shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");

            Material Make(string id, Color color, float smoothness, bool twoSided = false)
            {
                string path = $"{Root}/Materials/M_Birch_{id}.mat";
                var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (mat == null)
                {
                    mat = new Material(shader);
                    AssetDatabase.CreateAsset(mat, path);
                }
                mat.SetColor("_BaseColor", color);
                mat.SetFloat("_Metallic", 0);
                mat.SetFloat("_Smoothness", smoothness);
                mat.SetFloat("_DoubleSidedEnable", twoSided ? 1 : 0);
                mat.SetFloat("_DoubleSidedNormalMode", 1);
                mat.SetFloat("_EnableGeometricSpecularAA", 1);
                mat.enableInstancing = true;
                materials.Add("Birch_" + id, mat);
                return mat;
            }

            foreach (string id in new[] { "Stem", "Bough", "Twig", "Cork", "Leaf", "Spray", "Gold" })
            {
                bool leaf = id is "Leaf" or "Spray" or "Gold";
                var mat = Make(id, Color.white, 0.35f, leaf);
                string maps = id == "Gold" ? "Leaf" : id;
                mat.SetTexture("_BaseColorMap", Texture(maps, id == "Gold" ? "Autumn_BaseColor" : "BaseColor"));
                mat.SetTexture("_NormalMap", Texture(maps, "Normal"));
                mat.SetTexture("_MaskMap", Texture(maps, "Mask"));
                mat.SetFloat("_NormalScale", leaf ? 0.65f : 0.80f);
                mat.SetFloat("_AlphaCutoffEnable", id == "Spray" ? 1 : 0);
                mat.SetFloat("_AlphaCutoff", 0.40f);
                mat.SetFloat("_UseShadowThreshold", 0);
                if (leaf && id != "Gold")
                {
                    mat.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    mat.SetTexture("_ThicknessMap", Texture(maps, "Thickness"));
                    mat.SetVector("_ThicknessRemap", new Vector4(0.095f, 0.48f, 0, 0));
                    HDMaterial.SetDiffusionProfile(mat, diffusion);
                }
            }

            foreach (var (name, color, roughness, twoSided) in new (string, Color, float, bool)[]
            {
                ("Paper", new Color(0.61f, 0.51f, 0.40f), 0.71f, false),
                ("PaperVerso", new Color(0.28f, 0.164f, 0.091f), 0.69f, true),
                ("Moss", new Color(0.080f, 0.119f, 0.028f), 0.83f, true),
                ("MossTip", new Color(0.139f, 0.175f, 0.056f), 0.81f, true),
                ("Lichen", new Color(0.22f, 0.25f, 0.197f), 0.85f, true),
                ("LichenPale", new Color(0.34f, 0.36f, 0.306f), 0.87f, true),
                ("Bud", new Color(0.139f, 0.077f, 0.041f), 0.65f, true),
                ("Male", new Color(0.31f, 0.223f, 0.066f), 0.76f, true),
                ("Female", new Color(0.141f, 0.202f, 0.052f), 0.78f, true),
                ("Fruit", new Color(0.201f, 0.126f, 0.061f), 0.81f, true),
                ("SeedWing", new Color(0.47f, 0.34f, 0.182f), 0.83f, true),
            })
                Make(name, color.gamma, 1 - roughness, twoSided);

            foreach (var material in materials.Values)
            {
                HDMaterial.ValidateMaterial(material);
                EditorUtility.SetDirty(material);
            }
            return materials;
        }

        private static GameObject InstantiateModel(string path, Scene preview, Dictionary<string, Material> materials)
        {
            var native = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(path), preview);
            PrefabUtility.UnpackPrefabInstance(native, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            foreach (var renderer in native.GetComponentsInChildren<Renderer>(true))
            {
                var slots = renderer.sharedMaterials;
                for (int i = 0; i < slots.Length; i++)
                {
                    string name = slots[i] != null ? slots[i].name : "<null>";
                    if (!materials.TryGetValue(name, out var material))
                        throw new InvalidOperationException($"Unknown material {name} on {renderer.name}.");
                    slots[i] = material;
                }
                renderer.sharedMaterials = slots;
            }
            return native;
        }

        private static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).SingleOrDefault(t => t.name == name)
            ?? throw new InvalidOperationException($"Could not find {name} on {root.name}.");

        private static Mesh MeshOf(Renderer renderer) => renderer is SkinnedMeshRenderer skin
            ? skin.sharedMesh : renderer.GetComponent<MeshFilter>().sharedMesh;

        private static void CreateTreePrefab(Scene preview, Dictionary<string, Material> materials)
        {
            var root = new GameObject(Id);
            SceneManager.MoveGameObjectToScene(root, preview);
            var native = InstantiateModel(Model, preview, materials);
            native.name = "Visuals and Anchors";
            native.transform.SetParent(root.transform, false);
            Object.DestroyImmediate(Find(native, "UnitReference_1m").gameObject);
            foreach (LODGroup imported in native.GetComponentsInChildren<LODGroup>(true))
                Object.DestroyImmediate(imported);

            var renderers = native.GetComponentsInChildren<Renderer>(true);
            var levels = new LOD[3];
            float[] thresholds = { 0.62f, 0.265f, 0.035f };
            for (int level = 0; level < levels.Length; level++)
            {
                var members = renderers.Where(r => r.name.EndsWith($"_LOD{level}", StringComparison.Ordinal)).ToArray();
                if (members.Length == 0)
                    throw new InvalidOperationException($"No renderers found for birch LOD{level}.");
                levels[level] = new LOD(thresholds[level], members) { fadeTransitionWidth = 0.15f };
            }

            var fruit = Find(native, "Birch_Season_Fruit").gameObject;
            var flowers = Find(native, "Birch_Season_Spring").gameObject;
            var buds = Find(native, "Birch_Season_Buds").gameObject;
            // Cull the organs independently so the sparse dark shafts cannot outlive the wood LOD.
            var ornaments = root.AddComponent<LODGroup>();
            ornaments.fadeMode = LODFadeMode.CrossFade;
            ornaments.SetLODs(levels);
            ornaments.RecalculateBounds();
            ornaments.size *= 1.065f;

            var seasonRoot = new GameObject("Seasonal organs");
            SceneManager.MoveGameObjectToScene(seasonRoot, preview);
            seasonRoot.transform.SetParent(root.transform, false);
            var seasonLod = seasonRoot.AddComponent<LODGroup>();
            seasonLod.SetLODs(new[] { new LOD(0.26f, new[] { flowers, fruit, buds }.Select(o => o.GetComponent<Renderer>()).ToArray()) });
            // A LODGroup can reference parts elsewhere in the same prefab. They retain their skinned transforms.
            seasonLod.localReferencePoint = ornaments.localReferencePoint;
            seasonLod.size = ornaments.size;

            foreach (var skin in native.GetComponentsInChildren<SkinnedMeshRenderer>(true))
            {
                Bounds bounds = skin.localBounds;
                bounds.Expand(1.05f);
                skin.localBounds = bounds;
                skin.skinnedMotionVectors = true;
            }

            var joints = native.GetComponentsInChildren<Transform>(true)
                .Where(t => t.name == "Wind_Stem" || t.name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ||
                            t.name.StartsWith("Wind_Spray_", StringComparison.Ordinal) || t.name.StartsWith("Wind_Leaf_", StringComparison.Ordinal))
                .OrderBy(Depth).ThenBy(t => t.name, StringComparer.Ordinal)
                .Select((t, index) => new BirchEnvironment.WindJoint
                {
                    axis = t, rest = t.localRotation,
                    phase = Mathf.Repeat(index * 2.399963f, Mathf.PI * 2),
                    tier = t.name == "Wind_Stem" ? 0 : t.name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 1
                        : t.name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 2 : 3,
                }).ToArray();
            if (joints.Length != 52)
                throw new InvalidOperationException($"Expected 52 imported birch wind joints. Found {joints.Length}.");
            var bark = renderers.Where(r => r.name.StartsWith("Birch_FusedWood_", StringComparison.Ordinal) ||
                                           r.name.StartsWith("Birch_Axes_", StringComparison.Ordinal) ||
                                           r.name.StartsWith("Birch_Rameaux_", StringComparison.Ordinal)).ToArray();
            var blades = renderers.Where(r => r.name.StartsWith("Birch_Blade_", StringComparison.Ordinal)).ToArray();
            var sprays = renderers.Where(r => r.name.StartsWith("Birch_Spray_", StringComparison.Ordinal)).ToArray();
            root.AddComponent<BirchEnvironment>().Configure(joints, bark, blades, sprays,
                Texture("Leaf", "Autumn_BaseColor"), Texture("Spray", "Autumn_BaseColor"), flowers, fruit, buds);
            flowers.SetActive(false);
            buds.SetActive(false);
            Find(native, "Anchor_CanopyFork").SetParent(Find(native, "Wind_Bough_NearArc"), true);
            Find(native, "Anchor_Perch").SetParent(Find(native, "Wind_Spray_Glade"), true);
            AddColliders(root, native, preview);
            if (PrefabUtility.SaveAsPrefabAsset(root, Prefab) == null)
                throw new IOException("Could not save birch prefab.");
        }

        private static int Depth(Transform item)
        {
            int result = 0;
            for (var parent = item.parent; parent != null; parent = parent.parent)
                result++;
            return result;
        }

        private static void AddColliders(GameObject root, GameObject native, Scene room)
        {
            var holder = new GameObject("Solid trunk and primary roots");
            SceneManager.MoveGameObjectToScene(holder, room);
            holder.transform.SetParent(root.transform, false);

            void Capsule(string name, Vector3 a, Vector3 b, float radius)
            {
                var node = new GameObject(name);
                SceneManager.MoveGameObjectToScene(node, room);
                node.transform.SetParent(holder.transform, false);
                node.transform.SetPositionAndRotation((a + b) * 0.5f, Quaternion.FromToRotation(Vector3.up, b - a));
                var collision = node.AddComponent<CapsuleCollider>();
                collision.radius = radius;
                collision.height = Vector3.Distance(a, b) + radius * 1.05f;
            }

            float[] stemRadii = { 0.249f, 0.225f, 0.193f };
            for (int i = 0; i < stemRadii.Length; i++)
                Capsule($"Stem_{i}", Find(native, $"Collision_Stem_{i}").position, Find(native, $"Collision_Stem_{i + 1}").position, stemRadii[i]);
            float[] rootRadii = { 0.084f, 0.073f, 0.089f, 0.080f, 0.069f };
            for (int i = 0; i < rootRadii.Length; i++)
                Capsule($"Root_{i}", Find(native, $"Collision_Root_{i}_0").position,
                    Find(native, $"Collision_Root_{i}_1").position, rootRadii[i]);
        }

        private static void CreateAccessoryPrefabs(Scene preview, Dictionary<string, Material> materials)
        {
            var source = InstantiateModel(Modules, preview, materials);
            foreach (string name in new[] { "Birch_AutumnLitter", "Birch_WingedSeed" })
            {
                Transform module = Find(source, name);
                module.SetParent(null, true);
                module.SetPositionAndRotation(Vector3.zero, Quaternion.identity);
                if (PrefabUtility.SaveAsPrefabAsset(module.gameObject, $"{Root}/Prefabs/{name}.prefab") == null)
                    throw new IOException("Could not save " + name);
            }
        }

        private static void AddToSharedLab(Scene scene, GameObject prefab)
        {
            if (scene.GetRootGameObjects().Any(g => g.name == Station))
                return;
            var root = new GameObject(Station);
            SceneManager.MoveGameObjectToScene(root, scene);
            Vector3 place = new(23f, 0, -5.5f);
            var ground = scene.GetRootGameObjects().SelectMany(o => o.GetComponentsInChildren<MeshCollider>())
                .First(c => c.name == "TreeLaboratory_Ground");
            Physics.SyncTransforms();
            if (!ground.Raycast(new Ray(place + Vector3.up * 8, Vector3.down), out RaycastHit hit, 12))
                throw new InvalidOperationException("No ground under the birch review station.");
            root.transform.position = hit.point - Vector3.up * 0.024f;
            var instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
            instance.transform.SetParent(root.transform, false);
            var lighting = scene.GetRootGameObjects().Select(o => o.GetComponent<TreeLaboratoryLighting>()).First(l => l != null);
            instance.GetComponent<BirchEnvironment>().UseLaboratoryLighting(lighting);
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException("Could not place the birch in the existing Tree Laboratory.");
        }

        private static void CreateReviewScene(Scene existing, GameObject prefab)
        {
            var scene = AssetDatabase.LoadAssetAtPath<SceneAsset>(BirchLab) != null
                ? EditorSceneManager.OpenScene(BirchLab, OpenSceneMode.Additive)
                : EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            try
            {
                SceneManager.SetActiveScene(scene);
                if (scene.GetRootGameObjects().Any(g => g.GetComponent<BirchLaboratoryRun>() != null))
                    return;
                var oakLabRoots = existing.GetRootGameObjects();
                var sourceGround = oakLabRoots.SelectMany(g => g.GetComponentsInChildren<MeshCollider>())
                    .Single(c => c.name == "TreeLaboratory_Ground");
                var ground = Object.Instantiate(sourceGround.gameObject);
                ground.name = sourceGround.name;
                ground.transform.SetPositionAndRotation(sourceGround.transform.position, sourceGround.transform.rotation);
                ground.transform.localScale = sourceGround.transform.lossyScale;

                var instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                var axis = Find(instance, "Axis_Front").position.normalized;
                var right = Find(instance, "Axis_Right").position.normalized;
                Vector3 P(float x, float y, float z) => x * right - y * axis + z * Vector3.up;

                var sourceRig = oakLabRoots.Select(g => g.GetComponent<ExplorationCamera>()).Single(c => c != null);
                var rig = Object.Instantiate(sourceRig.gameObject);
                rig.name = "Birch Exploration Rig";
                var eye = P(2.5f, -10.5f, 0.10f);
                rig.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(Vector3.ProjectOnPlane(-eye, Vector3.up)));
                var exploration = rig.GetComponentInChildren<Camera>();
                exploration.transform.localRotation = Quaternion.Euler(-18f, 0, 0);

                var sourceSun = oakLabRoots.Select(g => g.GetComponent<Light>()).First(l => l != null && l.type == LightType.Directional);
                var sun = Object.Instantiate(sourceSun.gameObject).GetComponent<Light>();
                sun.name = "Birch Laboratory Sun";
                RenderSettings.sun = sun;
                var sourceVolume = oakLabRoots.Select(g => g.GetComponent<Volume>()).First(v => v != null && v.isGlobal);
                var volume = Object.Instantiate(sourceVolume.gameObject).GetComponent<Volume>();
                volume.name = "Shared Tree Laboratory Lighting";
                var lighting = new GameObject("Birch Lighting Conditions").AddComponent<TreeLaboratoryLighting>();
                lighting.Configure(sun, volume, Array.Empty<Renderer>(), Mathf.Atan2(axis.x, axis.z) * Mathf.Rad2Deg);
                var env = instance.GetComponent<BirchEnvironment>();
                env.UseLaboratoryLighting(lighting);

                var diagnostic = new GameObject("Birch Reference Camera").AddComponent<Camera>();
                diagnostic.enabled = false;
                diagnostic.nearClipPlane = 0.014f;
                diagnostic.farClipPlane = 415f;
                diagnostic.allowDynamicResolution = false;
                diagnostic.gameObject.AddComponent<HDAdditionalCameraData>().antialiasing =
                    HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
                var run = new GameObject("Birch Diagnostics").AddComponent<BirchLaboratoryRun>();
                run.Configure(diagnostic, rig, lighting, sun, instance, right, axis);
                if (!EditorSceneManager.SaveScene(scene, BirchLab))
                    throw new IOException("Could not save the birch laboratory.");
            }
            finally
            {
                SceneManager.SetActiveScene(existing);
                EditorSceneManager.CloseScene(scene, true);
            }
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Birch")]
        public static void Validate()
        {
            var imported = Load<GameObject>(Model);
            var ruler = Find(imported, "UnitReference_1m").GetComponent<Renderer>().bounds.size;
            if ((ruler - new Vector3(0.248f, 1f, 0.17f)).magnitude > 0.002f)
                throw new InvalidOperationException($"The FBX reference does not match the metre. {ruler:F5}");
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var prefab = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(Prefab), scene);
                var group = prefab.GetComponent<LODGroup>();
                var audit = new StringBuilder("Unity " + Application.unityVersion + " | independent preview scene.");
                audit.AppendLine().AppendLine(FormattableString.Invariant($"Ruler = {ruler:F4} m. Placement = {prefab.transform.position:F4}."));
                if (prefab.GetComponentsInChildren<CapsuleCollider>().Length != 8 ||
                    Find(prefab, "Anchor_Ground").position.sqrMagnitude > 1e-6f || group.lodCount != 3)
                    throw new InvalidOperationException("Invalid tree pivot, collider set or LOD count.");
                Bounds bounds = group.GetLODs()[0].renderers[0].bounds;
                long previous = long.MaxValue;
                foreach (var (lod, index) in group.GetLODs().Select((value, index) => (value, index)))
                {
                    long tris = 0, vertices = 0, maxBuffer = 0;
                    foreach (Renderer renderer in lod.renderers)
                    {
                        if (renderer.sharedMaterials.Any(m => m == null || m.shader.name != "HDRP/Lit"))
                            throw new InvalidOperationException($"Invalid materials on {renderer.name}.");
                        if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length == 0 || skin.bones.Any(b => b == null))
                            throw new InvalidOperationException($"Missing skin weights or bone references on {renderer.name}.");
                        var mesh = MeshOf(renderer);
                        foreach (VertexAttribute expected in new[] { VertexAttribute.Color, VertexAttribute.TexCoord0, VertexAttribute.TexCoord1,
                                     VertexAttribute.Normal, VertexAttribute.Tangent, VertexAttribute.BlendWeight })
                            if (!mesh.HasVertexAttribute(expected))
                                throw new InvalidOperationException($"No {expected} attribute on {mesh.name}.");
                        for (int i = 0; i < mesh.subMeshCount; i++)
                            tris += (long)mesh.GetIndexCount(i) / 3;
                        vertices += mesh.vertexCount;
                        for (int i = 0; i < mesh.vertexBufferCount; i++)
                            maxBuffer = Math.Max(maxBuffer, (long)mesh.GetVertexBufferStride(i) * mesh.vertexCount);
                        if (index == 0)
                            bounds.Encapsulate(renderer.bounds);
                    }
                    if (tris >= previous)
                        throw new InvalidOperationException("Birch LODs must reduce triangle count.");
                    audit.AppendLine(FormattableString.Invariant(
                        $"LOD{index} triangles={tris} vertices={vertices} renderers={lod.renderers.Length} largest_vertex_buffer_bytes={maxBuffer} threshold={lod.screenRelativeTransitionHeight}"));
                    previous = tris;
                }
                if (bounds.max.y is < 19.3f or > 20.8f || bounds.size.x is < 7f or > 11f)
                    throw new InvalidOperationException($"Unexpected crown extent: {bounds}");
                var dependencies = AssetDatabase.GetDependencies(Prefab, true);
                var textures = dependencies.Where(p => p.StartsWith(Root + "/Textures/", StringComparison.Ordinal))
                    .Select(Load<Texture2D>).ToArray();
                long textureBytes = textures.Sum(Profiler.GetRuntimeMemorySizeLong);
                audit.AppendLine(FormattableString.Invariant($"Visual height={bounds.max.y:F3} m; bounds={bounds.size:F3} m; collider_count=8."));
                audit.AppendLine($"Shared textures = {textures.Length}; Unity editor runtime size = {textureBytes} bytes.");
                audit.AppendLine("Skin and bone references, surface and weather UVs, normals, tangents and wind colors present.");
                string output = Argument("-birch-audit");
                if (output != null)
                    File.WriteAllText(output, audit.ToString());
                Debug.Log(audit.ToString());
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        public static void BuildPlayer()
        {
            string output = Argument("-birch-build") ?? throw new ArgumentException("Specify -birch-build <output.exe>.");
            Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(output)));
            bool timing = PlayerSettings.enableFrameTimingStats;
            try
            {
                PlayerSettings.enableFrameTimingStats = true;
                var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { BirchLab }, locationPathName = output,
                    options = BuildOptions.Development, target = BuildTarget.StandaloneWindows64,
                });
                if (report.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException("Birch Player build failed: " + report.summary.result);
                Debug.Log($"Birch Player: {report.summary.totalSize} bytes.");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = timing;
            }
        }

        private static string Argument(string name)
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int position = Array.IndexOf(args, name);
            return position >= 0 && position + 1 < args.Length ? args[position + 1] : null;
        }
    }
}
