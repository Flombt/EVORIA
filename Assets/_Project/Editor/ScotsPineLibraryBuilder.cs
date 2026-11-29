using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.Trees.Editor
{
    internal static class ScotsPineLibraryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Trees/Pinaceae/Pinus/sylvestris";
        private const string Id = "TREE_SCOTS_PINE_HERO_01";
        private const string ModelPath = Root + "/Models/" + Id + ".fbx";
        private const string PrefabPath = Root + "/Prefabs/" + Id + ".prefab";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const float Cutoff = 0.34f;
        private static readonly string[] Parts = { "Pine_Cone_Open", "Pine_Cone_Open_B", "Pine_Cone_Green",
            "Pine_Terminal_Bud", "Pine_Pollen_Cluster", "Pine_Needle_Litter", "Pine_Bark_Chips" };
        private static readonly (string name, float normal)[] Surfaces = {
            ("PineTrunk", 0.84f), ("PineBasalBark", 0.95f), ("PineUpperBark", 0.69f),
            ("PineNeedles", 0.31f), ("PineSpray", 0.33f), ("PineCone", 0.46f), ("PineFreshCone", 0.37f),
            ("PineBud", 0.31f), ("PineHeartwood", 0.60f), ("PineLichen", 0.42f),
            ("PineMoss", 0.32f), ("PineLitter", 0.48f), ("PinePollen", 0.31f),
        };

        [MenuItem("Evoria/Tree Laboratory/Import Scots Pine")]
        public static void Import()
        {
            Load<GameObject>(ModelPath);
            foreach (string name in Parts)
                Load<GameObject>(PartPath(name));
            EnsureFolder("Materials");
            EnsureFolder("Prefabs");
            ConfigureTextures();
            ConfigureModel(ModelPath, true);
            var diffusion = DiffusionProfile();
            var materials = Surfaces.ToDictionary(entry => entry.name, entry => Material(entry.name, entry.normal, diffusion));
            foreach (string name in Parts)
            {
                var model = ConfigureModel(PartPath(name), false);
                foreach (var renderer in Load<GameObject>(model.assetPath).GetComponentsInChildren<Renderer>(true))
                    foreach (var authored in renderer.sharedMaterials.Distinct())
                    {
                        string label = authored.name.StartsWith("M_", StringComparison.Ordinal) ? authored.name[2..] : authored.name;
                        model.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), label), materials[label]);
                    }
                model.SaveAndReimport();
            }
            var prefab = BuildPrefab(Load<GameObject>(ModelPath), materials);
            AssetDatabase.SaveAssets();
            Validate();
            PlaceInLaboratory(prefab);
        }

        private static string PartPath(string name) => Root + "/Models/Accessories/" + name + ".fbx";

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void EnsureFolder(string leaf)
        {
            if (!AssetDatabase.IsValidFolder(Root + "/" + leaf))
                AssetDatabase.CreateFolder(Root, leaf);
        }

        private static ModelImporter ConfigureModel(string path, bool skinned)
        {
            var importer = (ModelImporter)AssetImporter.GetAtPath(path);
            importer.globalScale = 1;
            importer.useFileScale = true;
            importer.bakeAxisConversion = true;
            importer.preserveHierarchy = true;
            importer.animationType = skinned ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
            importer.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
            importer.optimizeGameObjects = false;
            importer.importAnimation = false;
            importer.importCameras = false;
            importer.importLights = false;
            importer.importNormals = ModelImporterNormals.Import;
            importer.importTangents = ModelImporterTangents.CalculateMikk;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            importer.SaveAndReimport();
            return importer;
        }

        private static void ConfigureTextures()
        {
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                var tex = (TextureImporter)AssetImporter.GetAtPath(path);
                string name = Path.GetFileNameWithoutExtension(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool cutout = name == "T_PineSpray_BaseColor";
                bool mask = name.EndsWith("_Mask", StringComparison.Ordinal) || name.EndsWith("_Detail", StringComparison.Ordinal);
                tex.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                tex.sRGBTexture = color;
                tex.alphaSource = mask || cutout ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                tex.alphaIsTransparency = cutout;
                tex.mipmapEnabled = true;
                tex.mipMapsPreserveCoverage = cutout;
                tex.alphaTestReferenceValue = Cutoff;
                tex.wrapMode = name.StartsWith("T_PineSpray_", StringComparison.Ordinal) ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                tex.filterMode = FilterMode.Trilinear;
                tex.anisoLevel = 8;
                tex.npotScale = TextureImporterNPOTScale.None;
                tex.maxTextureSize = name.StartsWith("T_PineTrunk_", StringComparison.Ordinal) ? 4096 : 2048;
                tex.textureCompression = TextureImporterCompression.CompressedHQ;
                tex.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings DiffusionProfile()
        {
            const string path = Root + "/DP_ScotsPineNeedles.asset";
            var profile = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (profile == null)
            {
                profile = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                profile.scatteringDistance = new Color(0.165f, 0.31f, 0.20f);
                profile.transmissionTint = new Color(0.46f, 0.63f, 0.29f);
                AssetDatabase.CreateAsset(profile, path);
            }
            var settings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            VolumeProfile defaults = settings?.volumeProfile ?? throw new InvalidOperationException("Missing HDRP default Volume Profile.");
            if (!defaults.TryGet(out DiffusionProfileList list))
            {
                list = defaults.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, defaults);
                EditorUtility.SetDirty(defaults);
            }
            var existing = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (!existing.Contains(profile))
            {
                if (existing.Count(item => item != null) >= 15)
                    throw new InvalidOperationException("The HDRP Diffusion Profile List is full.");
                list.diffusionProfiles.Override(existing.Where(item => item != null).Append(profile).ToArray());
                EditorUtility.SetDirty(list);
            }
            return profile;
        }

        private static Material Material(string name, float normal, DiffusionProfileSettings diffusion)
        {
            string path = $"{Root}/Materials/M_{name}.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material == null)
            {
                var shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
                material = new Material(shader);
                AssetDatabase.CreateAsset(material, path);
            }
            bool needle = name is "PineNeedles" or "PineSpray";
            bool clip = name == "PineSpray";
            bool twoSided = needle || name is "PineMoss" or "PineLichen";
            Texture2D Map(string channel) => Load<Texture2D>($"{Root}/Textures/T_{name}_{channel}.png");
            material.SetTexture("_BaseColorMap", Map("BaseColor"));
            material.SetTexture("_NormalMap", Map("Normal"));
            material.SetTexture("_MaskMap", Map("Mask"));
            material.SetFloat("_NormalScale", normal);
            material.SetFloat("_Metallic", 0);
            material.SetFloat("_DoubleSidedEnable", twoSided ? 1 : 0);
            material.SetFloat("_DoubleSidedNormalMode", 1);
            material.SetFloat("_AlphaCutoffEnable", clip ? 1 : 0);
            material.SetFloat("_AlphaCutoff", Cutoff);
            material.SetFloat("_UseShadowThreshold", 0);
            material.SetFloat("_EnableGeometricSpecularAA", 1);
            if (needle)
            {
                material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                material.SetTexture("_ThicknessMap", Map("Thickness"));
                material.SetVector("_ThicknessRemap", new Vector4(0.18f, 0.51f, 0, 0));
                HDMaterial.SetDiffusionProfile(material, diffusion);
            }
            if (name is "PineTrunk" or "PineBasalBark" or "PineUpperBark")
            {
                material.SetTexture("_DetailMap", Load<Texture2D>(Root + "/Textures/T_PineBark_Detail.png"));
                material.SetTextureScale("_DetailMap", name == "PineTrunk" ? new Vector2(7.4f, 49f) : new Vector2(7.4f, 6.5f));
                material.SetFloat("_DetailAlbedoScale", 0.44f);
                material.SetFloat("_DetailNormalScale", 0.55f);
                material.SetFloat("_DetailSmoothnessScale", 0.24f);
            }
            material.doubleSidedGI = twoSided;
            material.enableInstancing = true;
            HDMaterial.ValidateMaterial(material);
            EditorUtility.SetDirty(material);
            return material;
        }

        private static GameObject BuildPrefab(GameObject source, Dictionary<string, Material> materials)
        {
            Scene preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject(Id);
                SceneManager.MoveGameObjectToScene(root, preview);
                var model = (GameObject)PrefabUtility.InstantiatePrefab(source, preview);
                PrefabUtility.UnpackPrefabInstance(model, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                model.name = "Pine Geometry and Wind";
                model.transform.SetParent(root.transform, false);
                foreach (var old in model.GetComponentsInChildren<LODGroup>(true))
                    Object.DestroyImmediate(old);
                foreach (var animator in model.GetComponentsInChildren<Animator>(true))
                    Object.DestroyImmediate(animator);
                Object.DestroyImmediate(Find(model, "Pine_UnitReference_1m").gameObject);
                foreach (Renderer renderer in model.GetComponentsInChildren<Renderer>(true))
                {
                    renderer.sharedMaterials = renderer.sharedMaterials.Select(authored => materials[authored.name]).ToArray();
                    renderer.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    if (renderer is SkinnedMeshRenderer skin)
                    {
                        var bounds = skin.localBounds;
                        bounds.Expand(1.8f);
                        skin.localBounds = bounds;
                        skin.quality = SkinQuality.Bone4;
                        skin.skinnedMotionVectors = true;
                    }
                }

                Renderer[] tree = model.GetComponentsInChildren<Renderer>(true);
                float[] thresholds = { 0.66f, 0.28f, 0.018f };
                var levels = thresholds.Select((height, i) => new LOD(height, tree.Where(r =>
                    r.name.EndsWith($"_LOD{i}", StringComparison.Ordinal)).ToArray()) { fadeTransitionWidth = 0.14f }).ToArray();
                SetLods(root.AddComponent<LODGroup>(), levels);
                var detailRoot = Group(root.transform, "Optional Microhabitats");
                Renderer[] habitat = tree.Where(r => r.name is "Pine_Moss" or "Pine_Lichen").ToArray();
                foreach (Renderer renderer in habitat)
                    renderer.transform.SetParent(detailRoot, true);
                SetLods(detailRoot.gameObject.AddComponent<LODGroup>(), new[] { new LOD(0.105f, habitat) { fadeTransitionWidth = 0.16f } });
                var cones = Find(model, "Pine_SeedCones");
                SetLods(cones.gameObject.AddComponent<LODGroup>(), new[] { new LOD(0.48f, new[] { cones.GetComponent<Renderer>() }) { fadeTransitionWidth = 0.13f } });
                AddColliders(root, model);

                var axes = model.GetComponentsInChildren<Transform>(true).Where(axis => Tier(axis.name) >= 0);
                var joints = axes.Select((axis, index) => new ScotsPineEnvironment.WindJoint
                {
                    axis = axis, rest = axis.localRotation, tier = Tier(axis.name), phase = (index * 2.3999632f) % (2 * Mathf.PI),
                }).ToArray();
                var pollen = Seasonal(model, preview, "Pine_Pollen_Cluster", "Anchor_SpringPollen", "Wind_Spray_LowerSouth");
                var bud = Seasonal(model, preview, "Pine_Terminal_Bud", "Anchor_WinterBud", "Wind_Spray_LowerNorthEast");
                root.AddComponent<ScotsPineEnvironment>().Configure(joints, tree.Where(r => r.name.StartsWith("Pine_Stem_", StringComparison.Ordinal)
                    || r.name.StartsWith("Pine_Branches_", StringComparison.Ordinal) || r.name.StartsWith("Pine_Twigs_", StringComparison.Ordinal)).ToArray(),
                    tree.Where(r => r.name.StartsWith("Pine_Foliage_", StringComparison.Ordinal)).ToArray(), pollen, bud);
                return PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) ?? throw new IOException(PrefabPath);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static void SetLods(LODGroup group, LOD[] levels)
        {
            if (levels.Any(lod => lod.renderers.Length == 0))
                throw new InvalidOperationException("Missing renderers on " + group.name);
            group.fadeMode = LODFadeMode.CrossFade;
            group.animateCrossFading = false;
            group.SetLODs(levels);
            group.RecalculateBounds();
        }

        private static int Tier(string name) => name == "Wind_Stem" ? 0
            : name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 1
            : name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 2
            : name.StartsWith("Wind_Leaf_", StringComparison.Ordinal) ? 3 : -1;

        private static Transform Find(GameObject parent, string name) =>
            parent.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private static Transform Group(Transform parent, string name)
        {
            var child = new GameObject(name);
            SceneManager.MoveGameObjectToScene(child, parent.gameObject.scene);
            child.transform.SetParent(parent, false);
            return child.transform;
        }

        private static GameObject Seasonal(GameObject model, Scene scene, string name, string marker, string bone)
        {
            var anchor = Find(model, marker);
            var prop = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(PartPath(name)), scene);
            prop.transform.SetParent(Find(model, bone), true);
            prop.transform.SetPositionAndRotation(anchor.position, anchor.rotation);
            prop.SetActive(false);
            return prop;
        }

        private static void AddColliders(GameObject tree, GameObject model)
        {
            Transform group = Group(tree.transform, "Wood Collisions");
            foreach (var (name, radius) in new[] { ("TrunkBase", 0.335f), ("TrunkMid", 0.256f), ("TrunkUpper", 0.169f),
                         ("Root_SouthWest", 0.116f), ("Root_East", 0.102f), ("Root_Back", 0.081f) })
            {
                Vector3 a = Find(model, $"COL_{name}_A").position;
                Vector3 b = Find(model, $"COL_{name}_B").position;
                Transform holder = Group(group, name);
                holder.SetPositionAndRotation((a + b) * 0.5f, Quaternion.FromToRotation(Vector3.up, b - a));
                var collider = holder.gameObject.AddComponent<CapsuleCollider>();
                collider.radius = radius;
                collider.height = Vector3.Distance(a, b) + radius * 2;
            }
        }

        private static void PlaceInLaboratory(GameObject prefab)
        {
            Scene scene = EditorSceneManager.GetSceneByPath(Laboratory);
            bool opened = !scene.isLoaded;
            if (opened)
                scene = EditorSceneManager.OpenScene(Laboratory, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            try
            {
                var all = scene.GetRootGameObjects();
                var others = all.Where(go => go.name.StartsWith("TREE_", StringComparison.Ordinal) && go.name != Id).ToArray();
                var ground = all.SelectMany(go => go.GetComponentsInChildren<MeshCollider>(true)).Single(c => c.name == "TreeLaboratory_Ground");
                var pine = all.SingleOrDefault(go => go.name == Id);
                if (pine == null)
                {
                    var position = new[] { new Vector3(-26, 0, 8), new Vector3(23, 0, 23), new Vector3(-31, 0, -23) }
                        .First(site => others.All(other => Vector3.ProjectOnPlane(other.transform.position - site, Vector3.up).sqrMagnitude > 17 * 17));
                    Physics.SyncTransforms();
                    if (!ground.Raycast(new Ray(position + Vector3.up * 30, Vector3.down), out var placement, 60))
                        throw new InvalidOperationException("The Scots pine station must sit on the laboratory ground.");
                    pine = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                    pine.transform.position = placement.point;
                    PrefabUtility.RecordPrefabInstancePropertyModifications(pine.transform);
                }
                PlaceFloorParts(pine, ground, scene);
                var diagnostics = all.SingleOrDefault(go => go.name == "Scots Pine Laboratory Diagnostics");
                if (diagnostics == null)
                {
                    diagnostics = new GameObject("Scots Pine Laboratory Diagnostics");
                    SceneManager.MoveGameObjectToScene(diagnostics, scene);
                    diagnostics.AddComponent<TreeLaboratoryRun>();
                }
                var runner = diagnostics.GetComponent<TreeLaboratoryRun>();
                var camera = all.SelectMany(go => go.GetComponentsInChildren<Camera>(true)).Single(c => c.name == "Reference Camera");
                var exploration = all.SelectMany(go => go.GetComponentsInChildren<Camera>(true)).Single(c => c.CompareTag("MainCamera"));
                var lighting = all.Select(go => go.GetComponent<TreeLaboratoryLighting>()).Single(c => c != null);
                var poses = CapturePoses(diagnostics.transform, pine);
                Transform benchmark = PoseTransform(diagnostics.transform, "Pine Benchmark", pine.transform.position + new Vector3(-3, 5.8f, -30), pine.transform.position + Vector3.up * 11.4f);
                runner.Configure(camera, exploration, lighting, pine, poses, benchmark);
                runner.ConfigureAdditionalSubject("-evoria-scots-pine-lab", others, Find(pine, "Anchor_BarkGraze"), Find(pine, "Anchor_Root_SouthWest"), null, null);
                runner.ConfigurePine(pine.GetComponent<ScotsPineEnvironment>());
                EditorSceneManager.MarkSceneDirty(scene);
                if (!EditorSceneManager.SaveScene(scene))
                    throw new IOException(Laboratory);
            }
            finally
            {
                if (opened && !Application.isBatchMode)
                    EditorSceneManager.CloseScene(scene, true);
            }
        }

        private static void PlaceFloorParts(GameObject pine, Collider ground, Scene scene)
        {
            Transform floor = pine.transform.Find("Scots Pine Substrate Details");
            if (floor != null)
                return;
            floor = Group(pine.transform, "Scots Pine Substrate Details");
            foreach (var (name, x, z, yaw) in new[] { ("Pine_Needle_Litter", -0.86f, -0.68f, 28f), ("Pine_Needle_Litter", 0.68f, -1.01f, 84f),
                         ("Pine_Bark_Chips", -0.43f, -1.03f, 162f), ("Pine_Cone_Open", -0.87f, -0.45f, 124f) })
            {
                Vector3 point = pine.transform.TransformPoint(new Vector3(x, 3, z));
                if (!ground.Raycast(new Ray(point, Vector3.down), out var hit, 6))
                    continue;
                var part = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(PartPath(name)), scene);
                part.transform.SetParent(floor, false);
                part.transform.SetPositionAndRotation(hit.point, Quaternion.AngleAxis(yaw, hit.normal) * Quaternion.FromToRotation(Vector3.up, hit.normal));
            }
        }

        private static TreeLaboratoryRun.Pose[] CapturePoses(Transform holder, GameObject pine)
        {
            Vector3 origin = pine.transform.position;
            Vector3 stem = Find(pine, "Anchor_BarkGraze").position;
            Vector3 root = Find(pine, "Anchor_Root_SouthWest").position;
            Vector3 shoot = Find(pine, "Anchor_SpringPollen").position;
            var output = new List<TreeLaboratoryRun.Pose>();
            void Add(string name, Vector3 eye, Vector3 aim, float fov, TreeLabCondition light, int lod = 0, Vector3 wind = default)
            {
                output.Add(new TreeLaboratoryRun.Pose { transform = PoseTransform(holder, name, eye, aim), horizontalFov = fov,
                    condition = light, forcedLod = lod, wind = wind });
            }
            var eye = origin + new Vector3(-12, 6.7f, -35);
            var aim = origin + Vector3.up * 11.4f;
            Add("01-pine-daylight", eye, aim, 67, TreeLabCondition.Daylight);
            Add("02-pine-roots", origin + new Vector3(-2.6f, 1.35f, -2.8f), root + Vector3.up * 0.12f, 51, TreeLabCondition.Daylight);
            Add("03-pine-bark", stem + (stem - origin).WithY(0).normalized * 0.5f, stem, 61, TreeLabCondition.Overcast);
            Add("04-pine-backlight", origin + new Vector3(1.4f, 1.7f, -5.3f), origin + Vector3.up * 13, 77, TreeLabCondition.Backlight);
            Add("05-pine-dawn", eye, aim, 67, TreeLabCondition.Dawn);
            Add("06-pine-wet-bark", stem + (stem - origin).WithY(0).normalized * 0.5f, stem, 61, TreeLabCondition.WetSurfaces);
            Add("07-pine-night", eye, aim, 67, TreeLabCondition.Night);
            Add("08-pine-lod0", eye, aim, 67, TreeLabCondition.Daylight);
            Add("09-pine-lod1", eye, aim, 67, TreeLabCondition.Daylight, 1);
            Add("10-pine-lod2", eye, aim, 67, TreeLabCondition.Daylight, 2);
            Add("11-pine-shoot", shoot + new Vector3(-0.41f, -0.15f, -0.26f), shoot + Vector3.up * 0.08f, 57, TreeLabCondition.Daylight);
            Add("12-pine-dusk", eye, aim, 67, TreeLabCondition.Dusk);
            Add("13-pine-wind-weak", eye, aim, 67, TreeLabCondition.Daylight, 0, Vector3.right * 2.4f);
            return output.ToArray();
        }

        private static Vector3 WithY(this Vector3 v, float y) => new(v.x, y, v.z);

        private static Transform PoseTransform(Transform holder, string name, Vector3 eye, Vector3 aim)
        {
            Transform pose = holder.Find(name) ?? Group(holder, name);
            pose.SetPositionAndRotation(eye, Quaternion.LookRotation(aim - eye));
            return pose;
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Scots Pine")]
        public static void Validate()
        {
            GameObject prefab = Load<GameObject>(PrefabPath);
            var unit = Find(Load<GameObject>(ModelPath), "Pine_UnitReference_1m").GetComponent<Renderer>().bounds.size;
            if (Vector3.Distance(unit, new Vector3(0.21f, 1, 0.36f)) > 0.005f)
                throw new InvalidOperationException($"Scots pine metre/axis reference differs: {unit.ToString("F4")}.");
            LOD[] lods = prefab.GetComponent<LODGroup>().GetLODs();
            var colliders = prefab.GetComponentsInChildren<CapsuleCollider>();
            if (colliders.Length != 6 || lods.Length != 3 || Find(prefab, "Anchor_Ground").position.magnitude > 0.002f)
                throw new InvalidOperationException("Incomplete prefab, collider set or ground pivot.");
            var bounds = new Bounds(Vector3.zero, Vector3.zero);
            long previous = long.MaxValue;
            long largest = 0;
            var results = new List<string>();
            for (int i = 0; i < lods.Length; i++)
            {
                long triangles = 0;
                long vertices = 0;
                long bytes = 0;
                foreach (Renderer renderer in lods[i].renderers)
                {
                    if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length == 0 || renderer.sharedMaterials.Any(mat => mat == null || mat.shader.name != "HDRP/Lit"))
                        throw new InvalidOperationException("Expected native skin and HDRP/Lit on " + renderer.name);
                    Mesh mesh = skin.sharedMesh;
                    foreach (var attribute in new[] { VertexAttribute.Color, VertexAttribute.TexCoord0, VertexAttribute.TexCoord1,
                                 VertexAttribute.Normal, VertexAttribute.Tangent, VertexAttribute.BlendWeight })
                        if (!mesh.HasVertexAttribute(attribute))
                            throw new InvalidOperationException($"{renderer.name} is missing {attribute}.");
                    vertices += mesh.vertexCount;
                    for (int s = 0; s < mesh.subMeshCount; s++)
                    {
                        triangles += mesh.GetIndexCount(s) / 3;
                        bytes += (long)mesh.GetIndexCount(s) * (mesh.indexFormat == IndexFormat.UInt16 ? 2 : 4);
                    }
                    for (int stream = 0; stream < mesh.vertexBufferCount; stream++)
                    {
                        long size = (long)mesh.vertexCount * mesh.GetVertexBufferStride(stream);
                        largest = Math.Max(largest, size);
                        bytes += size;
                    }
                    if (i == 0)
                    {
                        Bounds local = mesh.bounds;
                        for (int corner = 0; corner < 8; corner++)
                            bounds.Encapsulate(renderer.transform.TransformPoint(new Vector3((corner & 1) == 0 ? local.min.x : local.max.x,
                                (corner & 2) == 0 ? local.min.y : local.max.y, (corner & 4) == 0 ? local.min.z : local.max.z)));
                    }
                }
                if (triangles >= previous || triangles <= 0)
                    throw new InvalidOperationException("LOD geometry must decrease strictly.");
                previous = triangles;
                results.Add(FormattableString.Invariant($"LOD{i} screen {lods[i].screenRelativeTransitionHeight:F3} | {triangles} triangles | {vertices} vertices | {lods[i].renderers.Length} renderers | {bytes} bytes in streams and indices"));
            }
            if (bounds.max.y < 23.5f || bounds.max.y > 24.55f)
                throw new InvalidOperationException($"Scots pine height differs from the profile: {bounds}.");
            var textures = AssetDatabase.GetDependencies(PrefabPath).Where(path => path.StartsWith(Root + "/Textures/", StringComparison.Ordinal)).ToArray();
            long textureBytes = textures.Sum(path => UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(Load<Texture2D>(path)));
            int windJoints = prefab.GetComponentsInChildren<Transform>(true).Count(t => Tier(t.name) >= 0);
            Scene clean = EditorSceneManager.NewPreviewScene();
            try
            {
                var instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab, clean);
                Physics.SyncTransforms();
                bool stem = instance.GetComponentsInChildren<CapsuleCollider>().Any(c => c.Raycast(new Ray(new Vector3(4, 1.65f, 0), Vector3.left), out _, 5));
                if (!stem || instance.GetComponent<ScotsPineEnvironment>() == null)
                    throw new InvalidOperationException("Standalone Scots pine placement check failed.");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(clean);
            }
            results.Add(FormattableString.Invariant($"Height {bounds.max.y:F3} m | crown x/z {bounds.size.x:F3}/{bounds.size.z:F3} m | pivot depth {-bounds.min.y:F3} m"));
            results.Add($"Wind joints {windJoints} | capsules {colliders.Length} | largest vertex stream {largest} bytes");
            results.Add($"Textures {textures.Length} | {textureBytes} bytes editor runtime | independent FBX accessories {Parts.Length}");
            results.Add("Metre reference and prefab placement in an empty Unity preview scene passed.");
            string summary = string.Join("\n", results);
            Debug.Log(summary);
            string[] args = System.Environment.GetCommandLineArgs();
            int flag = Array.IndexOf(args, "-scots-pine-audit");
            if (flag >= 0 && flag + 1 < args.Length)
                File.WriteAllText(args[flag + 1], summary + "\n");
        }
    }
}
