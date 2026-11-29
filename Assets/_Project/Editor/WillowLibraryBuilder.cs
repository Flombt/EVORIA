using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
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
    internal static class WillowLibraryBuilder
    {
        private const string Id = "TREE_WHITE_WILLOW_HERO_01";
        private const string Root = "Assets/_Project/Environment/Trees/Salicaceae/Salix/alba";
        private const string ModelPath = Root + "/Models/" + Id + ".fbx";
        private const string AccessoriesPath = Root + "/Models/WillowAccessorySet.fbx";
        private const string SectionsPath = Root + "/Models/WillowLaboratorySections.fbx";
        private const string PrefabPath = Root + "/Prefabs/" + Id + ".prefab";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string StationName = "White Willow Station";
        private const float Cutoff = 0.42f;

        [MenuItem("Evoria/Tree Laboratory/Import White Willow")]
        public static void Import()
        {
            ConfigureImports();
            var diffusion = ConfigureDiffusion();
            var materials = ConfigureMaterials(diffusion);
            ValidateScale(Load<GameObject>(ModelPath));
            var prefab = CreatePrefab(Load<GameObject>(ModelPath), materials);
            CreateAccessories(Load<GameObject>(AccessoriesPath), materials);
            InstallStation(prefab, materials);
            AssetDatabase.SaveAssets();
            Validate();
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void Folder(string name)
        {
            if (!AssetDatabase.IsValidFolder($"{Root}/{name}"))
                AssetDatabase.CreateFolder(Root, name);
        }

        private static void ConfigureImports()
        {
            foreach (string path in new[] { ModelPath, AccessoriesPath, SectionsPath })
            {
                var importer = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new FileNotFoundException(path);
                bool rigged = path == ModelPath;
                importer.globalScale = 1f;
                importer.useFileScale = true;
                importer.bakeAxisConversion = true;
                importer.preserveHierarchy = true;
                importer.animationType = rigged ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
                importer.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
                importer.optimizeGameObjects = false;
                importer.importAnimation = false;
                importer.importCameras = false;
                importer.importLights = false;
                importer.importNormals = ModelImporterNormals.Import;
                importer.importTangents = ModelImporterTangents.CalculateMikk;
                importer.meshCompression = ModelImporterMeshCompression.Off;
                importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                importer.SaveAndReimport();
            }
            foreach (var guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool foliage = name.StartsWith("T_Willow_Leaf_", StringComparison.Ordinal);
                bool cutout = foliage && color;
                bool mask = name.EndsWith("_Mask", StringComparison.Ordinal);
                importer.textureType = name.EndsWith("_Normal", StringComparison.Ordinal)
                    ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = color;
                importer.alphaSource = cutout || mask ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                importer.alphaIsTransparency = cutout;
                importer.mipmapEnabled = true;
                importer.mipMapsPreserveCoverage = cutout;
                importer.alphaTestReferenceValue = Cutoff;
                importer.wrapMode = foliage ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.filterMode = FilterMode.Trilinear;
                importer.anisoLevel = 8;
                importer.maxTextureSize = 2048;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                importer.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings ConfigureDiffusion()
        {
            string path = Root + "/DP_WillowLeaf.asset";
            var profile = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (profile == null)
            {
                profile = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(profile, path);
            }
            profile.scatteringDistance = new Color(0.29f, 0.43f, 0.16f);
            profile.transmissionTint = new Color(0.69f, 0.80f, 0.40f);
            EditorUtility.SetDirty(profile);
            AssetDatabase.SaveAssets();

            var defaults = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            if (defaults?.volumeProfile == null)
                throw new InvalidOperationException("HDRP has no default volume profile.");
            AddDiffusion(defaults.volumeProfile, profile);
            AddDiffusion(Load<VolumeProfile>("Assets/_Project/Environment/Trees/TreeLaboratoryVolume.asset"), profile);
            return profile;
        }

        private static void AddDiffusion(VolumeProfile volume, DiffusionProfileSettings profile)
        {
            if (!volume.TryGet(out DiffusionProfileList list))
            {
                list = volume.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, volume);
                EditorUtility.SetDirty(volume);
            }
            var entries = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (entries.Contains(profile))
                return;
            if (entries.Length >= 15)
                throw new InvalidOperationException($"No diffusion slots remain in {volume.name}.");
            list.diffusionProfiles.Override(entries.Append(profile).ToArray());
            EditorUtility.SetDirty(list);
        }

        private static Dictionary<string, Material> ConfigureMaterials(DiffusionProfileSettings diffusion)
        {
            Folder("Materials");
            var lit = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
            var result = new Dictionary<string, Material>(StringComparer.Ordinal);
            foreach (var entry in new (string id, string stem, Color color, float smoothness)[]
            {
                ("WillowBark", "Bark", Color.white, 0.32f),
                ("WillowFibre", "Fibre", Color.white, 0.41f),
                ("WillowBlade", "Leaf", Color.white, 0.41f),
                ("WillowSpray", "Leaf", Color.white, 0.41f),
                ("WillowTwig", null, new Color(0.101f, 0.089f, 0.043f), 0.42f),
                ("WillowMoss", null, new Color(0.063f, 0.103f, 0.019f), 0.23f),
                ("WillowMossTip", null, new Color(0.131f, 0.172f, 0.038f), 0.26f),
                ("WillowLichen", null, new Color(0.218f, 0.218f, 0.171f), 0.31f),
                ("WillowBiofilm", null, new Color(0.033f, 0.049f, 0.019f), 0.50f),
                ("WillowCatkinBract", null, new Color(0.292f, 0.313f, 0.084f), 0.19f),
                ("WillowCatkinAnther", null, new Color(0.67f, 0.47f, 0.046f), 0.36f),
                ("WillowBud", null, new Color(0.18f, 0.116f, 0.055f), 0.40f),
                ("WillowWater", null, new Color(0.075f, 0.155f, 0.152f, 0.59f), 0.91f)
            })
            {
                string path = $"{Root}/Materials/M_{entry.id}.mat";
                var material = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (material == null)
                {
                    material = new Material(lit);
                    AssetDatabase.CreateAsset(material, path);
                }
                bool clip = entry.id == "WillowSpray";
                bool leaf = entry.stem == "Leaf";
                bool water = entry.id == "WillowWater";
                material.SetColor("_BaseColor", entry.color);
                material.SetFloat("_Metallic", 0);
                material.SetFloat("_Smoothness", entry.smoothness);
                material.SetFloat("_SmoothnessRemapMin", 0);
                material.SetFloat("_SmoothnessRemapMax", 1);
                material.SetFloat("_SurfaceType", water ? 1f : 0f);
                material.SetFloat("_DoubleSidedEnable", clip || water ? 1f : 0f);
                material.SetFloat("_DoubleSidedNormalMode", 1f);
                material.SetFloat("_AlphaCutoffEnable", clip ? 1f : 0f);
                material.SetFloat("_AlphaCutoff", Cutoff);
                material.SetFloat("_UseShadowThreshold", 0);
                material.SetFloat("_EnableGeometricSpecularAA", 1f);
                if (entry.stem != null)
                {
                    Texture2D Map(string suffix) => Load<Texture2D>($"{Root}/Textures/T_Willow_{entry.stem}_{suffix}.png");
                    material.SetTexture("_BaseColorMap", Map("BaseColor"));
                    material.SetTexture("_MaskMap", Map("Mask"));
                    material.SetTexture("_NormalMap", Map("Normal"));
                    material.SetFloat("_NormalScale", leaf ? 0.44f : 0.74f);
                    if (leaf)
                    {
                        material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                        material.SetTexture("_ThicknessMap", Map("Thickness"));
                        material.SetVector("_ThicknessRemap", new Vector4(0.075f, 0.66f, 0f, 0f));
                        HDMaterial.SetDiffusionProfile(material, diffusion);
                    }
                }
                material.doubleSidedGI = clip;
                material.enableInstancing = true;
                HDMaterial.ValidateMaterial(material);
                EditorUtility.SetDirty(material);
                result.Add(entry.id, material);
            }
            result.Add("WillowLaboratoryGround",
                Load<Material>("Assets/_Project/Environment/Trees/Materials/M_Lab_Ground_Ground.mat"));
            return result;
        }

        private static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).FirstOrDefault(item => item.name == name)
                ?? throw new InvalidOperationException($"Missing {name} in {root.name}.");

        private static GameObject Group(string name, Scene scene, Transform parent = null)
        {
            var result = new GameObject(name);
            SceneManager.MoveGameObjectToScene(result, scene);
            if (parent != null)
                result.transform.SetParent(parent, false);
            return result;
        }

        private static GameObject Instantiate(GameObject model, Scene scene)
        {
            var result = (GameObject)PrefabUtility.InstantiatePrefab(model, scene);
            PrefabUtility.UnpackPrefabInstance(result, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            foreach (var group in result.GetComponentsInChildren<LODGroup>(true))
                Object.DestroyImmediate(group);
            foreach (var animator in result.GetComponentsInChildren<Animator>(true))
                Object.DestroyImmediate(animator);
            return result;
        }

        private static void Assign(Renderer renderer, IReadOnlyDictionary<string, Material> materials)
        {
            renderer.sharedMaterials = renderer.sharedMaterials.Select(material =>
                materials.TryGetValue(material.name, out var known) ? known :
                    throw new InvalidOperationException($"Unknown material {material.name} on {renderer.name}.")).ToArray();
        }

        private static void ConfigureLods(LODGroup group, LOD[] levels)
        {
            group.fadeMode = LODFadeMode.CrossFade;
            group.animateCrossFading = false;
            group.SetLODs(levels);
            group.RecalculateBounds();
        }

        private static void MakeCollisions(GameObject root, GameObject model, Scene scene)
        {
            var markers = model.GetComponentsInChildren<Transform>()
                .Where(item => item.name.StartsWith("COL_", StringComparison.Ordinal)).ToArray();
            var holder = Group("Trunk and Root Colliders", scene, root.transform);
            foreach (var start in markers.Where(item => item.name.EndsWith("_A", StringComparison.Ordinal)))
            {
                string prefix = start.name[..^1];
                var end = markers.Single(item => item.name == prefix + "B");
                float radius = int.Parse(start.name.Split('_')[2], CultureInfo.InvariantCulture) * 0.001f;
                Vector3 a = holder.transform.InverseTransformPoint(start.position);
                Vector3 b = holder.transform.InverseTransformPoint(end.position);
                var segment = Group(prefix.TrimEnd('_'), scene, holder.transform);
                segment.transform.SetLocalPositionAndRotation((a + b) * 0.5f, Quaternion.FromToRotation(Vector3.up, b - a));
                var collider = segment.AddComponent<CapsuleCollider>();
                collider.radius = radius;
                collider.height = Vector3.Distance(a, b) + 2f * radius;
            }
            foreach (var marker in markers)
                Object.DestroyImmediate(marker.gameObject);
        }

        private static int JointTier(string name) => name == "Wind_Stem" ? 0
            : name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 1
            : name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 2
            : name.StartsWith("Wind_Leaf_", StringComparison.Ordinal) ? 3 : -1;

        private static bool IsFoliage(Renderer renderer) =>
            renderer.name.StartsWith("WillowLeaves_", StringComparison.Ordinal) ||
            renderer.name.StartsWith("WillowSprays_", StringComparison.Ordinal);

        private static GameObject CreatePrefab(GameObject model, IReadOnlyDictionary<string, Material> materials)
        {
            Folder("Prefabs");
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = Group(Id, scene);
                var visuals = Instantiate(model, scene);
                visuals.name = "Salix alba Visuals and Rig";
                visuals.transform.SetParent(root.transform, false);
                MakeCollisions(root, visuals, scene);
                Object.DestroyImmediate(Find(visuals, "UnitReference_1m").gameObject);
                var renderers = visuals.GetComponentsInChildren<Renderer>(true);
                foreach (var renderer in renderers)
                {
                    Assign(renderer, materials);
                    if (renderer is SkinnedMeshRenderer skin)
                    {
                        var bounds = skin.localBounds;
                        bounds.Expand(1.7f);
                        skin.localBounds = bounds;
                        skin.quality = SkinQuality.Bone4;
                        skin.skinnedMotionVectors = true;
                        skin.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    }
                }

                float[] thresholds = { 0.69f, 0.265f, 0.022f };
                var levels = thresholds.Select((height, index) => new LOD(height, renderers
                    .Where(r => r.name.EndsWith($"_LOD{index}", StringComparison.Ordinal)).ToArray())
                    { fadeTransitionWidth = 0.145f }).ToArray();
                ConfigureLods(root.AddComponent<LODGroup>(), levels);

                var habitats = Group("Optional Root Microhabitats", scene, root.transform);
                var details = renderers.Where(renderer => renderer.name is "WillowRootlets" or "WillowBryophytes"
                    or "WillowLichens" or "WillowWaterlineBiofilm").ToArray();
                foreach (var detail in details)
                    detail.transform.SetParent(habitats.transform, true);
                ConfigureLods(habitats.AddComponent<LODGroup>(), new[]
                {
                    new LOD(0.12f, details) { fadeTransitionWidth = 0.1f }
                });

                var opening = Find(visuals, "WillowCatkins_immature").gameObject;
                var flowering = Find(visuals, "WillowCatkins_anthesis").gameObject;
                var dormant = Find(visuals, "WillowWinterBuds").gameObject;
                var organs = Group("Nearby Seasonal Organs", scene, root.transform);
                foreach (var organ in new[] { opening, flowering, dormant })
                    organ.transform.SetParent(organs.transform, true);
                ConfigureLods(organs.AddComponent<LODGroup>(), new[]
                {
                    new LOD(0.27f, organs.GetComponentsInChildren<Renderer>()) { fadeTransitionWidth = 0.14f }
                });
                opening.SetActive(false);
                flowering.SetActive(false);
                dormant.SetActive(false);
                var skeleton = visuals.GetComponentsInChildren<Transform>(true).Where(item => JointTier(item.name) >= 0)
                    .Select((item, i) => new WillowEnvironment.WindJoint
                    {
                        axis = item, rest = item.localRotation, tier = JointTier(item.name),
                        phase = i * 2.3999632f % (2 * Mathf.PI)
                    }).ToArray();
                var seasonalSurfaces = renderers.Where(r => r.name.Contains("_LOD", StringComparison.Ordinal))
                    .SelectMany(r => r.sharedMaterials.Select((m, slot) => (r, m, slot)))
                    .Where(item => item.m.name is "M_WillowBlade" or "M_WillowSpray" or "M_WillowBark" or "M_WillowFibre")
                    .Select(item => new WillowEnvironment.Surface
                    {
                        renderer = item.r, materialSlot = item.slot, leaf = IsFoliage(item.r)
                    }).ToArray();
                root.AddComponent<WillowEnvironment>().Configure(skeleton, seasonalSurfaces,
                    renderers.Where(IsFoliage).ToArray(), opening, flowering, dormant);
                return PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) ?? throw new IOException(PrefabPath);
            }
            finally { EditorSceneManager.ClosePreviewScene(scene); }
        }

        private static void CreateAccessories(GameObject model, IReadOnlyDictionary<string, Material> materials)
        {
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var instance = Instantiate(model, scene);
                foreach (var source in instance.GetComponentsInChildren<MeshRenderer>())
                {
                    Assign(source, materials);
                    var leaf = Object.Instantiate(source.gameObject);
                    SceneManager.MoveGameObjectToScene(leaf, scene);
                    leaf.name = source.name;
                    leaf.transform.SetLocalPositionAndRotation(Vector3.zero, source.transform.rotation);
                    string path = $"{Root}/Prefabs/{leaf.name}.prefab";
                    if (!PrefabUtility.SaveAsPrefabAsset(leaf, path))
                        throw new IOException(path);
                    Object.DestroyImmediate(leaf);
                }
            }
            finally { EditorSceneManager.ClosePreviewScene(scene); }
        }

        private static void InstallStation(GameObject prefab, IReadOnlyDictionary<string, Material> materials)
        {
            var scene = EditorSceneManager.GetSceneByPath(Laboratory);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(Laboratory, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            var roots = scene.GetRootGameObjects();
            if (roots.Any(item => item.name == StationName))
                return;
            var oak = roots.Single(item => item.name == "TREE_OAK_HERO_01");
            var reference = roots.SelectMany(item => item.GetComponentsInChildren<Camera>(true)).Single(c => c.name == "Reference Camera");
            var exploration = roots.SelectMany(item => item.GetComponentsInChildren<Camera>()).Single(c => c.enabled);
            var lighting = roots.Select(item => item.GetComponent<TreeLaboratoryLighting>()).Single(item => item != null);
            var station = Group(StationName, scene);
            var willow = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
            willow.transform.SetParent(station.transform, false);
            Vector3 front = Find(willow, "Axis_Front").position.normalized;
            Vector3 right = Find(willow, "Axis_Right").position.normalized;
            station.transform.position = oak.transform.position - front * 49f - right * 22f + Vector3.up * 2.13f;

            var sections = Instantiate(Load<GameObject>(SectionsPath), scene);
            sections.name = "Riverbank and Terrain Trials";
            sections.transform.SetParent(station.transform, false);
            foreach (var renderer in sections.GetComponentsInChildren<MeshRenderer>())
            {
                if (renderer.name == "WillowLaboratoryWater")
                {
                    renderer.sharedMaterial = materials["WillowWater"];
                    renderer.shadowCastingMode = ShadowCastingMode.Off;
                }
                else
                {
                    Assign(renderer, materials);
                    renderer.gameObject.AddComponent<MeshCollider>().sharedMesh = renderer.GetComponent<MeshFilter>().sharedMesh;
                }
            }
            var terrains = new[] { "bank", "slope", "flat" }.Select(mode => Find(sections, $"WillowTerrain_{mode}").gameObject).ToArray();
            terrains[1].SetActive(false);
            terrains[2].SetActive(false);
            station.AddComponent<WillowLaboratoryRun>().Configure(reference, exploration, lighting, prefab, willow,
                terrains, Find(sections, "WillowLaboratoryWater"), front, right);
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException(Laboratory);
        }

        private static void ValidateScale(GameObject source)
        {
            var gauge = Find(source, "UnitReference_1m").GetComponent<MeshRenderer>().bounds.size;
            var front = Find(source, "Axis_Front").position - source.transform.position;
            var right = Find(source, "Axis_Right").position - source.transform.position;
            if (Mathf.Abs(gauge.y - 1f) > 0.0005f || Mathf.Abs(gauge.x - 0.248f) > 0.0005f ||
                Mathf.Abs(gauge.z - 0.17f) > 0.0005f || Mathf.Abs(Vector3.Dot(front, right)) > 0.0005f ||
                Mathf.Abs(front.magnitude - 1f) > 0.0005f || Mathf.Abs(right.magnitude - 1f) > 0.0005f)
                throw new InvalidOperationException($"Incorrect scale or axes {gauge}, {front}, {right}.");
            Debug.Log($"Willow metre witness: {gauge:F4}, front {front:F3}, right {right:F3}");
        }

        public static void Validate()
        {
            var prefab = Load<GameObject>(PrefabPath);
            var group = prefab.GetComponent<LODGroup>();
            var levels = group.GetLODs();
            if (levels.Length != 3 || prefab.GetComponentInChildren<Animator>(true) != null)
                throw new InvalidOperationException("The willow prefab must have three native LODs and a directly driven rig.");
            foreach (var (lod, index) in levels.Select((value, i) => (value, i)))
            {
                long triangles = 0, vertices = 0;
                foreach (var renderer in lod.renderers)
                {
                    if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length == 0 || !skin.skinnedMotionVectors)
                        throw new InvalidOperationException($"Incomplete skeleton {renderer.name}.");
                    var mesh = skin.sharedMesh;
                    foreach (var attribute in new[] { VertexAttribute.Color, VertexAttribute.TexCoord0, VertexAttribute.TexCoord1,
                                  VertexAttribute.Normal, VertexAttribute.Tangent, VertexAttribute.BlendWeight })
                        if (!mesh.HasVertexAttribute(attribute))
                            throw new InvalidOperationException($"Missing {attribute} on {mesh.name}.");
                    if (skin.sharedMaterials.Any(material => material == null || material.shader.name != "HDRP/Lit"))
                        throw new InvalidOperationException($"Incorrect HDRP slots {renderer.name}.");
                    vertices += mesh.vertexCount;
                    for (int slot = 0; slot < mesh.subMeshCount; slot++)
                        triangles += mesh.GetIndexCount(slot) / 3;
                }
                Debug.Log($"Willow LOD{index}: {triangles} triangles, {vertices} vertices, {lod.renderers.Length} renderers");
            }
            Scene fresh = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            try
            {
                var instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab, fresh);
                instance.transform.position = new Vector3(470, 12, -522);
                Physics.SyncTransforms();
                var p = instance.transform.position;
                var colliders = instance.GetComponentsInChildren<CapsuleCollider>();
                bool torso = colliders.Any(collider => collider.Raycast(new Ray(p + new Vector3(0, 1.65f, -2), Vector3.forward), out _, 3f));
                if (colliders.Length != 14 || !torso || Vector3.Distance(Find(instance, "Anchor_RootCollar").position, p) > 0.001f)
                    throw new InvalidOperationException($"Standalone placement: {colliders.Length} capsules, torso hit {torso}.");
                Debug.Log("Willow standalone prefab: stable pivot, 14 capsules and trunk raycast passed.");
            }
            finally { EditorSceneManager.CloseScene(fresh, true); }
        }

        public static void BuildPlayer()
        {
            string[] arguments = System.Environment.GetCommandLineArgs();
            int index = Array.IndexOf(arguments, "-willow-build-path");
            if (index < 0 || index + 1 >= arguments.Length)
                throw new ArgumentException("Missing -willow-build-path.");
            string output = Path.GetFullPath(arguments[index + 1]);
            Directory.CreateDirectory(Path.GetDirectoryName(output));
            bool timings = PlayerSettings.enableFrameTimingStats;
            try
            {
                PlayerSettings.enableFrameTimingStats = true;
                BuildReport report = BuildPipeline.BuildPlayer(new[] { Laboratory }, output, BuildTarget.StandaloneWindows64,
                    BuildOptions.Development);
                if (report.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException($"Willow laboratory build: {report.summary.result}");
            }
            finally { PlayerSettings.enableFrameTimingStats = timings; }
        }
    }
}
