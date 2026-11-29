using System;
using System.Collections.Generic;
using System.Globalization;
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
    internal static class ChestnutLibraryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Trees/Fagaceae/Castanea/sativa";
        private const string Identifier = "TREE_CHESTNUT_HERO_01";
        private const string ModelPath = Root + "/Models/" + Identifier + ".fbx";
        private const string PrefabPath = Root + "/Prefabs/" + Identifier + ".prefab";
        private const string LaboratoryPath = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string StationLabel = "Chestnut Forest Edge";
        private const float Cutoff = 0.38f;
        private static readonly string[] Parts = { "ChestnutCatkin", "ChestnutMixedCatkin", "ChestnutBurrGreen", "ChestnutBurrRipe",
            "ChestnutBurrOpen", "ChestnutNut", "ChestnutLeafLitter" };
        private static readonly float[] Thresholds = { 0.66f, 0.29f, 0.035f };

        [MenuItem("Evoria/Tree Laboratory/Import Sweet Chestnut")]
        public static void Import()
        {
            AssetDatabase.Refresh();
            foreach (string folder in new[] { "Materials", "Prefabs" })
                if (!AssetDatabase.IsValidFolder(Root + "/" + folder))
                    AssetDatabase.CreateFolder(Root, folder);
            ConfigureTextures();
            ConfigureModel(ModelPath, true);
            foreach (string part in Parts)
                ConfigureModel(PartModel(part), false);

            var diffusion = Diffusion();
            var materials = CreateMaterials(diffusion);
            GameObject prefab = CreatePrefab(materials);
            var study = EditorSceneManager.NewPreviewScene();
            try
            {
                foreach (string part in Parts)
                {
                    GameObject copy = InstantiateModel(PartModel(part), study, materials);
                    copy.name = part;
                    SavePrefab(copy, PartPrefab(part));
                }
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(study);
            }
            AssetDatabase.SaveAssets();
            Validate();
            PlaceInLaboratory(prefab);
            AssetDatabase.SaveAssets();
        }

        public static void ImportAndBuildReview()
        {
            Import();
            TreeLaboratoryBuilder.BuildPlayer();
        }

        private static string PartModel(string name) => $"{Root}/Models/Accessories/{name}.fbx";
        private static string PartPrefab(string name) => $"{Root}/Prefabs/{name}.prefab";
        private static Texture2D Map(string stem, string channel) => Load<Texture2D>($"{Root}/Textures/T_Chestnut_{stem}_{channel}.png");
        private static T Load<T>(string path) where T : Object => AssetDatabase.LoadAssetAtPath<T>(path)
            ?? throw new FileNotFoundException("Missing chestnut dependency", path);

        private static void ConfigureModel(string path, bool skinned)
        {
            var model = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new IOException(path);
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
            model.importBlendShapes = false;
            model.importNormals = ModelImporterNormals.Import;
            model.importTangents = ModelImporterTangents.CalculateMikk;
            model.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            model.SaveAndReimport();
        }

        private static void ConfigureTextures()
        {
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var texture = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal) || name.EndsWith("_Autumn", StringComparison.Ordinal);
                bool leaf = name.Contains("_Leaf_", StringComparison.Ordinal);
                bool cutout = color && leaf;
                bool mask = name.EndsWith("_Mask", StringComparison.Ordinal);
                texture.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                texture.sRGBTexture = color;
                texture.alphaSource = cutout || mask ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                texture.alphaIsTransparency = cutout;
                texture.mipmapEnabled = true;
                texture.mipMapsPreserveCoverage = cutout;
                texture.alphaTestReferenceValue = Cutoff;
                texture.wrapMode = leaf ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                texture.filterMode = FilterMode.Trilinear;
                texture.anisoLevel = 8;
                texture.maxTextureSize = 2048;
                texture.textureCompression = TextureImporterCompression.CompressedHQ;
                texture.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings Diffusion()
        {
            const string path = Root + "/DP_ChestnutLeaf.asset";
            var diffusion = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (diffusion == null)
            {
                diffusion = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                diffusion.scatteringDistance = new Color(0.245f, 0.49f, 0.13f);
                diffusion.transmissionTint = new Color(0.36f, 0.56f, 0.18f);
                AssetDatabase.CreateAsset(diffusion, path);
            }
            var defaults = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>()?.volumeProfile
                ?? throw new InvalidOperationException("Missing HDRP default Volume Profile.");
            AddDiffusion(defaults, diffusion);
            return diffusion;
        }

        private static void AddDiffusion(VolumeProfile volume, DiffusionProfileSettings profile)
        {
            if (!volume.TryGet(out DiffusionProfileList list))
            {
                list = volume.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, volume);
                EditorUtility.SetDirty(volume);
            }
            var profiles = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (profiles.Contains(profile))
                return;
            if (profiles.Count(item => item != null) >= 15)
                throw new InvalidOperationException($"HDRP diffusion profiles are full in {volume.name}.");
            list.diffusionProfiles.Override(profiles.Where(item => item != null).Append(profile).ToArray());
            EditorUtility.SetDirty(list);
        }

        private static Dictionary<string, Material> CreateMaterials(DiffusionProfileSettings diffusion)
        {
            var shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
            var result = new Dictionary<string, Material>();

            Material Surface(string label, bool twoSided = false)
            {
                string name = "Chestnut" + label;
                string path = $"{Root}/Materials/M_{name}.mat";
                var surface = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (surface == null)
                {
                    surface = new Material(shader);
                    AssetDatabase.CreateAsset(surface, path);
                }
                surface.SetFloat("_Metallic", 0f);
                surface.SetFloat("_DoubleSidedEnable", twoSided ? 1f : 0f);
                surface.SetFloat("_DoubleSidedNormalMode", 1f);
                surface.SetFloat("_EnableGeometricSpecularAA", 1f);
                surface.doubleSidedGI = twoSided;
                surface.enableInstancing = true;
                result.Add(name, surface);
                return surface;
            }

            foreach (var (label, stem, strength) in new[] { ("Bark", "Bark", 0.94f), ("Twig", "Twig", 0.64f),
                         ("Leaf", "Leaf", 0.74f), ("LeafLitter", "Leaf", 0.71f) })
            {
                bool leaf = stem == "Leaf";
                Material surface = Surface(label, leaf);
                surface.SetColor("_BaseColor", Color.white);
                surface.SetTexture("_BaseColorMap", Map(stem, label == "LeafLitter" ? "Autumn" : "BaseColor"));
                surface.SetTexture("_NormalMap", Map(stem, "Normal"));
                surface.SetTexture("_MaskMap", Map(stem, "Mask"));
                surface.SetFloat("_NormalScale", strength);
                surface.SetFloat("_AlphaCutoffEnable", leaf ? 1f : 0f);
                surface.SetFloat("_AlphaCutoff", Cutoff);
                surface.SetFloat("_UseShadowThreshold", 0f);
                if (label == "Leaf")
                {
                    surface.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    surface.SetTexture("_ThicknessMap", Map("Leaf", "Thickness"));
                    surface.SetVector("_ThicknessRemap", new Vector4(0.09f, 0.71f, 0f, 0f));
                    HDMaterial.SetDiffusionProfile(surface, diffusion);
                }
            }

            foreach (var (name, rgb, roughness) in new (string, Color, float)[]
            {
                ("BurrGreen", new Color(0.169f,0.229f,0.063f), 0.73f), ("BurrOchre", new Color(0.242f,0.159f,0.065f), 0.75f),
                ("BurrSpine", new Color(0.306f,0.293f,0.088f), 0.69f), ("BurrInner", new Color(0.467f,0.360f,0.227f), 0.77f),
                ("NutShell", new Color(0.154f,0.038f,0.013f), 0.33f), ("NutHilum", new Color(0.378f,0.241f,0.140f), 0.76f),
                ("CatkinCream", new Color(0.615f,0.515f,0.236f), 0.76f), ("CatkinTip", new Color(0.736f,0.676f,0.431f), 0.73f),
                ("Stigma", new Color(0.532f,0.424f,0.171f), 0.67f), ("MossShadow", new Color(0.072f,0.112f,0.019f), 0.87f),
                ("MossTip", new Color(0.141f,0.208f,0.038f), 0.83f), ("Lichen", new Color(0.226f,0.268f,0.202f), 0.84f),
            })
            {
                var surface = Surface(name, name.StartsWith("Moss", StringComparison.Ordinal) || name == "Lichen");
                surface.SetColor("_BaseColor", rgb.gamma);
                surface.SetFloat("_Smoothness", 1f - roughness);
            }
            foreach (Material surface in result.Values)
            {
                HDMaterial.ValidateMaterial(surface);
                EditorUtility.SetDirty(surface);
            }
            return result;
        }

        private static GameObject InstantiateModel(string path, Scene scene, Dictionary<string, Material> materials)
        {
            var instance = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(path), scene);
            PrefabUtility.UnpackPrefabInstance(instance, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            foreach (LODGroup lod in instance.GetComponentsInChildren<LODGroup>(true))
                Object.DestroyImmediate(lod);
            foreach (Animator animator in instance.GetComponentsInChildren<Animator>(true))
                Object.DestroyImmediate(animator);
            foreach (Renderer renderer in instance.GetComponentsInChildren<Renderer>(true))
            {
                renderer.sharedMaterials = renderer.sharedMaterials.Select(authored => materials[authored.name]).ToArray();
                if (renderer is SkinnedMeshRenderer skin)
                {
                    skin.quality = SkinQuality.Bone4;
                    var bounds = skin.localBounds;
                    bounds.Expand(1.65f);
                    skin.localBounds = bounds;
                    skin.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    skin.skinnedMotionVectors = true;
                }
            }
            return instance;
        }

        private static Transform Find(GameObject root, string name) => root.GetComponentsInChildren<Transform>(true).Single(node => node.name == name);

        private static Transform Child(Transform parent, string name)
        {
            var child = new GameObject(name).transform;
            SceneManager.MoveGameObjectToScene(child.gameObject, parent.gameObject.scene);
            child.SetParent(parent, false);
            return child;
        }

        private static GameObject SavePrefab(GameObject source, string path) =>
            PrefabUtility.SaveAsPrefabAsset(source, path) ?? throw new IOException("Cannot save " + path);

        private static GameObject CreatePrefab(Dictionary<string, Material> materials)
        {
            Scene preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject(Identifier);
                SceneManager.MoveGameObjectToScene(root, preview);
                GameObject model = InstantiateModel(ModelPath, preview, materials);
                model.name = "Chestnut Geometry and Wind";
                model.transform.SetParent(root.transform, false);
                Object.DestroyImmediate(Find(model, "UnitReference_1m").gameObject);

                foreach (string name in new[] { "COL_Chestnut_Trunk", "COL_Chestnut_Roots" })
                {
                    var node = Find(model, name).gameObject;
                    var filter = node.GetComponent<MeshFilter>();
                    node.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                    Object.DestroyImmediate(node.GetComponent<MeshRenderer>());
                    Object.DestroyImmediate(filter);
                }
                var all = model.GetComponentsInChildren<Renderer>(true);
                SetLods(root.AddComponent<LODGroup>(), Thresholds.Select((height, i) => new LOD(height,
                    all.Where(renderer => renderer.name.EndsWith($"_LOD{i}", StringComparison.Ordinal)).ToArray()) { fadeTransitionWidth = 0.12f }).ToArray());

                var habitats = Child(root.transform, "Optional Microhabitats");
                var colonies = all.Where(renderer => renderer.name is "Chestnut_Bryophytes" or "Chestnut_Lichen").ToArray();
                foreach (Renderer renderer in colonies)
                    renderer.transform.SetParent(habitats, true);
                SetLods(habitats.gameObject.AddComponent<LODGroup>(), new[] { new LOD(0.18f, colonies) { fadeTransitionWidth = 0.13f } });

                var flower = Find(model, "Chestnut_Season_Flowering").gameObject;
                var green = Find(model, "Chestnut_Season_Developing").gameObject;
                var ripe = Find(model, "Chestnut_Season_Ripe").gameObject;
                foreach (GameObject stage in new[] { flower, green, ripe })
                    SetLods(stage.AddComponent<LODGroup>(), new[] { new LOD(0.295f, new[]{ stage.GetComponent<Renderer>() }) });
                flower.SetActive(false);
                ripe.SetActive(false);

                var joints = model.GetComponentsInChildren<Transform>(true).Where(axis => Tier(axis.name) >= 0)
                    .OrderBy(axis => Tier(axis.name)).Select((axis, index) => new ChestnutEnvironment.WindJoint
                    {
                        axis = axis, rest = axis.localRotation, tier = Tier(axis.name), phase = (index * 2.3999632f) % (2 * Mathf.PI)
                    }).ToArray();
                var anchor = Child(root.transform, "Anchor_RootProbe");
                anchor.position = 1.42f * Find(model, "Axis_Front").position - 1.12f * Find(model, "Axis_Right").position;
                root.AddComponent<ChestnutEnvironment>().Configure(joints,
                    all.Where(renderer => renderer.name.StartsWith("Chestnut_Trunk_", StringComparison.Ordinal) ||
                        renderer.name.StartsWith("Chestnut_Branchlets_", StringComparison.Ordinal)).ToArray(),
                    all.Where(IsLeaf).ToArray(), flower, green, ripe, Map("Leaf", "BaseColor"), Map("Leaf", "Autumn"));
                return SavePrefab(root, PrefabPath);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static bool IsLeaf(Renderer renderer) => renderer.name.StartsWith("Chestnut_Leaf_", StringComparison.Ordinal);

        private static int Tier(string name) => name == "Wind_Stem" ? 0
            : name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 1
            : name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 2
            : name.StartsWith("Wind_Leaf_", StringComparison.Ordinal) ? 3 : -1;

        private static void SetLods(LODGroup group, LOD[] levels)
        {
            if (levels.Any(level => level.renderers.Length == 0))
                throw new InvalidOperationException("Missing chestnut LOD renderers in " + group.name);
            group.fadeMode = LODFadeMode.CrossFade;
            group.animateCrossFading = false;
            group.SetLODs(levels);
            group.RecalculateBounds();
        }

        private static void PlaceInLaboratory(GameObject prefab)
        {
            Scene before = SceneManager.GetActiveScene();
            Scene scene = SceneManager.GetSceneByPath(LaboratoryPath);
            bool closeAfter = !scene.isLoaded;
            if (closeAfter)
                scene = EditorSceneManager.OpenScene(LaboratoryPath, OpenSceneMode.Additive);
            if (scene.isDirty)
                throw new InvalidOperationException("Save edited Tree Laboratory content before updating the chestnut station.");
            try
            {
                GameObject[] roots = scene.GetRootGameObjects();
                var otherTrees = roots.SelectMany(owner => owner.GetComponentsInChildren<LODGroup>(true))
                    .Select(group => group.gameObject).Where(tree => tree.name.StartsWith("TREE_", StringComparison.Ordinal)
                        && tree.name != Identifier).Distinct().ToArray();
                var ground = roots.SelectMany(owner => owner.GetComponentsInChildren<MeshCollider>(true)).Single(c => c.name == "TreeLaboratory_Ground");
                var laboratory = roots.SelectMany(owner => owner.GetComponentsInChildren<TreeLaboratoryLighting>()).Single();
                var volume = roots.SelectMany(owner => owner.GetComponentsInChildren<Volume>()).Single(v => v.name == "Laboratory Global Volume");
                AddDiffusion(volume.sharedProfile, Load<DiffusionProfileSettings>(Root + "/DP_ChestnutLeaf.asset"));
                var exploration = roots.SelectMany(owner => owner.GetComponentsInChildren<Camera>()).Single(camera => camera.CompareTag("MainCamera"));

                var station = roots.SingleOrDefault(owner => owner.name == StationLabel);
                GameObject tree;
                if (station == null)
                {
                    Vector3 position = StationPosition(ground, otherTrees);
                    station = new GameObject(StationLabel);
                    SceneManager.MoveGameObjectToScene(station, scene);
                    station.transform.position = position;
                    tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, station.transform);
                }
                else
                {
                    tree = station.transform.Find(Identifier).gameObject;
                    var generatedPoses = station.transform.Find("Chestnut Diagnostics");
                    if (generatedPoses != null)
                        Object.DestroyImmediate(generatedPoses.gameObject);
                }

                var diagnostics = Child(station.transform, "Chestnut Diagnostics");
                var camera = Child(diagnostics, "Chestnut Reference Camera").gameObject.AddComponent<Camera>();
                camera.nearClipPlane = 0.023f;
                camera.farClipPlane = 420f;
                camera.enabled = false;
                camera.allowDynamicResolution = false;
                camera.gameObject.AddComponent<HDAdditionalCameraData>().antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
                Vector3 origin = tree.transform.position;
                Vector3 front = (Find(tree, "Axis_Front").position - origin).normalized;
                Vector3 right = (Find(tree, "Axis_Right").position - origin).normalized;
                Vector3 At(float x, float y, float z) => origin + right * x + front * z + Vector3.up * y;
                var target = At(0f, 11.7f, 0f);
                var hero = At(13f, 8.6f, 42f);

                TreeLaboratoryRun.Pose Pose(string title, Vector3 eye, Vector3 aim, float fov, TreeLabCondition light = TreeLabCondition.Daylight, int lod = -1)
                {
                    Transform point = Child(diagnostics, title);
                    point.SetPositionAndRotation(eye, Quaternion.LookRotation(aim - eye));
                    return new TreeLaboratoryRun.Pose { transform = point, horizontalFov = fov, condition = light, forcedLod = lod };
                }

                var autumn = Pose("06-autumn", hero, target, 54f, TreeLabCondition.Dusk, 0);
                var winter = Pose("07-winter", hero, target, 54f, TreeLabCondition.Overcast, 0);
                var flowering = Pose("12-flowering", At(14f, 10.8f, 3.4f), At(4.8f, 12.5f, 0f), 49f, TreeLabCondition.Overcast, 0);
                var bark = Find(tree, "Anchor_Bark");
                var poses = new[]
                {
                    Pose("01-daylight", hero, target, 54f, lod: 0),
                    Pose("02-collet", At(-3.65f, 1.48f, 4.1f), At(-0.78f, 0.42f, 0.84f), 56f, lod: 0),
                    Pose("03-backlight", At(4f, 1.70f, 7.5f), At(0, 8.8f, -0.32f), 72f, TreeLabCondition.Backlight, 0),
                    Pose("04-wet", At(-3.65f, 1.48f, 4.1f), At(-0.78f, 0.42f, 0.84f), 56f, TreeLabCondition.WetSurfaces, 0),
                    Pose("05-bark-20cm", bark.position + bark.forward * 0.20f, bark.position, 54f, TreeLabCondition.Overcast, 0),
                    autumn, winter,
                    Pose("08-lod0", hero, target, 54f, lod: 0), Pose("09-lod1", hero, target, 54f, lod: 1),
                    Pose("10-lod2", hero, target, 54f, lod: 2), Pose("11-moonlight", hero, target, 54f, TreeLabCondition.Night), flowering,
                    Pose("13-aube-30m", At(11f, 3.4f, 28f), target, 72f, TreeLabCondition.Dawn),
                };
                var field = Pose("Chestnut Benchmark", At(0f, 6.2f, 33f), At(0f, 10.5f, -11f), 76f);
                var entry = Pose("Chestnut Walk In", At(3.1f, 0f, 10.5f), At(0, 0, 0), 76f).transform;
                Physics.SyncTransforms();
                if (ground.Raycast(new Ray(entry.position + Vector3.up * 5f, Vector3.down), out RaycastHit groundHit, 10f))
                    entry.position = groundHit.point + Vector3.up * 0.08f;

                var runner = diagnostics.gameObject.AddComponent<TreeLaboratoryRun>();
                runner.Configure(camera, exploration, laboratory, tree, poses, field.transform);
                runner.ConfigureAdditionalSubject("-evoria-chestnut-lab", otherTrees, Find(tree, "Axis_Front"),
                    Find(tree, "Anchor_RootProbe"), null, null);
                diagnostics.gameObject.AddComponent<ChestnutLabControls>().Configure(laboratory, tree.GetComponent<ChestnutEnvironment>(), runner,
                    flowering.transform, autumn.transform, winter.transform, exploration.GetComponentInParent<CharacterController>(), entry);
                if (!EditorSceneManager.SaveScene(scene))
                    throw new IOException("Could not save chestnut station in " + LaboratoryPath);
            }
            finally
            {
                if (before.IsValid() && before.isLoaded)
                    SceneManager.SetActiveScene(before);
                if (closeAfter)
                    EditorSceneManager.CloseScene(scene, true);
            }
        }

        private static Vector3 StationPosition(MeshCollider ground, GameObject[] otherTrees)
        {
            Physics.SyncTransforms();
            foreach (Vector3 point in new[] { new Vector3(31f, 0f, 28f), new Vector3(-36f, 0f, -20f), new Vector3(10f, 0f, 46f), new Vector3(54f, 0f, 39f) })
                if (otherTrees.All(other => Vector3.Distance(other.transform.position, point) > 20f)
                    && ground.Raycast(new Ray(point + Vector3.up * 12f, Vector3.down), out RaycastHit hit, 24f) && hit.normal.y > 0.96f)
                    return hit.point;
            throw new InvalidOperationException("No free, almost level station for the chestnut in Tree Laboratory.");
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Sweet Chestnut")]
        public static void Validate()
        {
            var prefab = Load<GameObject>(PrefabPath);
            var unit = Find(Load<GameObject>(ModelPath), "UnitReference_1m").GetComponent<MeshRenderer>().bounds.size;
            if ((unit - Vector3.one).sqrMagnitude > 0.000004f || prefab.transform.position.sqrMagnitude > 0.000004f ||
                Find(prefab, "Anchor_Ground").position.sqrMagnitude > 0.000004f)
                throw new InvalidOperationException("Chestnut scale or ground origin mismatch: " + unit);
            LOD[] levels = prefab.GetComponent<LODGroup>().GetLODs();
            if (levels.Length != 3 || prefab.GetComponent<ChestnutEnvironment>() == null || prefab.GetComponentsInChildren<Component>(true).Any(component => component == null))
                throw new InvalidOperationException("Incomplete chestnut prefab.");

            long previous = long.MaxValue;
            for (int index = 0; index < levels.Length; index++)
            {
                long triangles = 0;
                long vertices = 0;
                long biggestBuffer = 0;
                foreach (Renderer renderer in levels[index].renderers)
                {
                    if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length == 0 || skin.rootBone == null)
                        throw new InvalidOperationException("Missing chestnut rig on " + renderer.name);
                    Mesh mesh = skin.sharedMesh;
                    foreach (VertexAttribute channel in new[] { VertexAttribute.TexCoord0, VertexAttribute.TexCoord1, VertexAttribute.Normal,
                                 VertexAttribute.Tangent, VertexAttribute.Color, VertexAttribute.BlendWeight })
                        if (!mesh.HasVertexAttribute(channel))
                            throw new InvalidOperationException($"Missing {channel} on {renderer.name}.");
                    if (renderer.sharedMaterials.Any(material => material == null || material.shader.name != "HDRP/Lit"))
                        throw new InvalidOperationException("HDRP/Lit material mismatch on " + renderer.name);
                    vertices += mesh.vertexCount;
                    for (int i = 0; i < mesh.subMeshCount; i++)
                        triangles += mesh.GetIndexCount(i) / 3;
                    for (int stream = 0; stream < mesh.vertexBufferCount; stream++)
                        biggestBuffer = Math.Max(biggestBuffer, (long)mesh.vertexCount * mesh.GetVertexBufferStride(stream));
                }
                if (triangles >= previous)
                    throw new InvalidOperationException("Chestnut LOD triangle counts must decline.");
                previous = triangles;
                Debug.Log($"Chestnut LOD{index}: {triangles} triangles, {vertices} imported vertices, {levels[index].renderers.Length} renderers, largest vertex buffer {biggestBuffer} bytes.");
            }

            Bounds extent = levels[0].renderers[0].bounds;
            foreach (Renderer renderer in levels[0].renderers)
                extent.Encapsulate(renderer.bounds);
            if (extent.max.y is < 24f or > 28f)
                throw new InvalidOperationException("Chestnut geometry is out of scale: " + extent);
            long bytes = AssetDatabase.GetDependencies(PrefabPath).Where(path => path.StartsWith(Root + "/Textures/", StringComparison.Ordinal))
                .Select(Load<Texture2D>).Sum(UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong);
            foreach (string part in Parts)
                if (Load<GameObject>(PartPrefab(part)).GetComponentInChildren<MeshFilter>()?.sharedMesh == null)
                    throw new InvalidOperationException("Missing independent accessory " + part);
            Debug.Log($"Chestnut Unity/HDRP: 1 m cube, {extent.size.ToString("F3", CultureInfo.InvariantCulture)} m padded bounds, {bytes} bytes of shared prefab textures, {Parts.Length} modular prefabs.");
            VerifyIndependentPlacement(prefab);
        }

        private static void VerifyIndependentPlacement(GameObject prefab)
        {
            Scene test = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            try
            {
                var tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, test);
                tree.transform.SetPositionAndRotation(new Vector3(6f, 0f, -4f), Quaternion.Euler(0f, 37f, 0f));
                var stem = Find(tree, "COL_Chestnut_Trunk").GetComponent<MeshCollider>();
                var roots = Find(tree, "COL_Chestnut_Roots").GetComponent<MeshCollider>();
                Vector3 front = (Find(tree, "Axis_Front").position - tree.transform.position).normalized;
                Vector3 probe = Find(tree, "Anchor_RootProbe").position + Vector3.up * 3f;
                Physics.SyncTransforms();
                if (!stem.Raycast(new Ray(tree.transform.position + front * 4.5f + Vector3.up * 1.65f, -front), out var stemHit, 5f)
                    || !roots.Raycast(new Ray(probe, Vector3.down), out var rootHit, 3.1f))
                    throw new InvalidOperationException("Chestnut collider check failed in a new scene.");
                Debug.Log(FormattableString.Invariant($"Chestnut clean scene: stem at {stemHit.distance:F3} m, root contact Y={rootHit.point.y:F3} m."));
            }
            finally
            {
                EditorSceneManager.CloseScene(test, true);
            }
        }
    }
}
