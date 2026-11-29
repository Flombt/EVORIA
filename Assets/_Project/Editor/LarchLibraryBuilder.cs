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
    internal static class LarchLibraryBuilder
    {
        private const string Id = "TREE_LARCH_HERO_01";
        private const string Root = "Assets/_Project/Environment/Trees/Pinaceae/Larix/decidua";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string StationName = "European Larch Station";
        private const string PrefabPath = Root + "/" + Id + ".prefab";
        private const string TerrainPath = Root + "/LarchLaboratoryTerrain.fbx";
        private const string PartsPath = Root + "/LarchAccessories.fbx";
        private static readonly string[] MaterialNames = { "Bark", "Shoot", "Cone", "SpringCone", "Habitat", "Needles" };
        private static readonly string[] Parts = { "Larch_Cone_Persistent", "Larch_Cone_Immature", "Larch_Cone_Fallen",
            "Larch_Duff_Cluster", "Larch_Fallen_Twig" };

        [MenuItem("Evoria/Tree Laboratory/Import European Larch")]
        public static void Import()
        {
            ConfigureImports();
            var diffusion = CreateDiffusion();
            var materials = MaterialNames.ToDictionary(name => name, name => CreateMaterial(name, diffusion));
            var prefab = BuildPrefab(materials);
            RegisterDiffusion(diffusion);
            AssetDatabase.SaveAssets();
            Validate();
            PlaceInLaboratory(prefab);
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static Transform Find(Transform root, string name) => root.GetComponentsInChildren<Transform>(true)
            .FirstOrDefault(item => item.name == name) ?? throw new InvalidOperationException($"Missing {name} in {root.name}.");

        private static void ConfigureImports()
        {
            foreach (string path in new[] { Root + "/" + Id + ".fbx", PartsPath, TerrainPath })
            {
                var importer = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new FileNotFoundException(path);
                importer.globalScale = 1f;
                importer.useFileScale = true;
                importer.bakeAxisConversion = true;
                importer.preserveHierarchy = true;
                importer.animationType = path.EndsWith(Id + ".fbx", StringComparison.Ordinal)
                    ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
                importer.importAnimation = false;
                importer.optimizeGameObjects = false;
                importer.importNormals = ModelImporterNormals.Import;
                importer.importTangents = ModelImporterTangents.CalculateMikk;
                importer.importCameras = false;
                importer.importLights = false;
                importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                importer.SaveAndReimport();
            }

            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool needles = name.StartsWith("T_Larch_Needles", StringComparison.Ordinal);
                bool cutout = color && needles;
                importer.textureType = name.EndsWith("_Normal", StringComparison.Ordinal)
                    ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = color;
                importer.alphaSource = name.EndsWith("_Mask", StringComparison.Ordinal) || cutout
                    ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                importer.alphaIsTransparency = cutout;
                importer.mipmapEnabled = true;
                importer.mipMapsPreserveCoverage = cutout;
                importer.alphaTestReferenceValue = 0.32f;
                importer.wrapMode = needles ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.anisoLevel = 8;
                importer.filterMode = FilterMode.Trilinear;
                importer.maxTextureSize = 2048;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                if (cutout)
                {
                    var settings = importer.GetPlatformTextureSettings("Standalone");
                    settings.overridden = true;
                    settings.format = TextureImporterFormat.BC7;
                    settings.maxTextureSize = 2048;
                    importer.SetPlatformTextureSettings(settings);
                }
                importer.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings CreateDiffusion()
        {
            const string path = Root + "/DP_LarchNeedles.asset";
            var profile = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (profile == null)
            {
                profile = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(profile, path);
            }
            profile.scatteringDistance = new Color(0.18f, 0.36f, 0.08f);
            profile.transmissionTint = new Color(0.40f, 0.62f, 0.23f);
            EditorUtility.SetDirty(profile);
            AssetDatabase.SaveAssets();
            return profile;
        }

        private static void RegisterDiffusion(DiffusionProfileSettings diffusion)
        {
            var volume = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>().volumeProfile;
            if (!volume.TryGet(out DiffusionProfileList list))
            {
                list = volume.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, volume);
                EditorUtility.SetDirty(volume);
            }
            var profiles = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (profiles.Contains(diffusion))
                return;
            if (profiles.Count(item => item != null) >= 15)
                throw new InvalidOperationException("The HDRP default Diffusion Profile List is full.");
            list.diffusionProfiles.Override(profiles.Where(item => item != null).Append(diffusion).ToArray());
            EditorUtility.SetDirty(list);
        }

        private static Material CreateMaterial(string name, DiffusionProfileSettings diffusion)
        {
            string path = $"{Root}/Materials/M_Larch_{name}.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material == null)
            {
                var lit = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
                material = new Material(lit);
                AssetDatabase.CreateAsset(material, path);
            }
            Texture2D Map(string channel) => Load<Texture2D>($"{Root}/Textures/T_Larch_{name}_{channel}.png");
            material.SetTexture("_BaseColorMap", Map("BaseColor"));
            material.SetTexture("_MaskMap", Map("Mask"));
            material.SetFloat("_Metallic", 0f);
            material.SetFloat("_EnableGeometricSpecularAA", 1f);
            material.SetFloat("_SmoothnessRemapMin", 0f);
            material.SetFloat("_SmoothnessRemapMax", 1f);
            bool leaves = name == "Needles";
            if (!leaves)
            {
                material.SetTexture("_NormalMap", Map("Normal"));
                material.SetFloat("_NormalScale", name == "Bark" ? 0.74f : 0.48f);
            }
            material.SetFloat("_DoubleSidedEnable", leaves || name.Contains("Cone", StringComparison.Ordinal) ? 1f : 0f);
            material.SetFloat("_DoubleSidedNormalMode", 1f);
            material.SetFloat("_AlphaCutoffEnable", leaves ? 1f : 0f);
            material.SetFloat("_AlphaCutoff", 0.32f);
            if (leaves)
            {
                material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                material.SetTexture("_ThicknessMap", Map("Thickness"));
                material.SetVector("_ThicknessRemap", new Vector4(0.06f, 0.29f, 0f, 0f));
                HDMaterial.SetDiffusionProfile(material, diffusion);
            }
            material.enableInstancing = true;
            HDMaterial.ValidateMaterial(material);
            EditorUtility.SetDirty(material);
            return material;
        }

        private static GameObject BuildPrefab(Dictionary<string, Material> materials)
        {
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var source = Load<GameObject>(Root + "/" + Id + ".fbx");
                var root = new GameObject(Id);
                SceneManager.MoveGameObjectToScene(root, scene);
                var model = (GameObject)PrefabUtility.InstantiatePrefab(source, scene);
                PrefabUtility.UnpackPrefabInstance(model, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                model.name = "Larch anatomy";
                model.transform.SetParent(root.transform, false);
                foreach (var previous in model.GetComponentsInChildren<LODGroup>())
                    Object.DestroyImmediate(previous);
                foreach (Renderer renderer in model.GetComponentsInChildren<Renderer>())
                    renderer.sharedMaterials = renderer.sharedMaterials.Select(material => materials[material.name]).ToArray();

                var parts = Load<GameObject>(PartsPath).transform;
                var savedParts = new Dictionary<string, GameObject>();
                foreach (string name in Parts)
                {
                    var part = Find(parts, name);
                    var item = new GameObject(name);
                    SceneManager.MoveGameObjectToScene(item, scene);
                    item.AddComponent<MeshFilter>().sharedMesh = part.GetComponent<MeshFilter>().sharedMesh;
                    item.AddComponent<MeshRenderer>().sharedMaterial = materials[part.GetComponent<MeshRenderer>().sharedMaterial.name];
                    string path = $"{Root}/Accessories/{name}.prefab";
                    savedParts.Add(name, PrefabUtility.SaveAsPrefabAsset(item, path));
                    Object.DestroyImmediate(item);
                }

                var cone = (GameObject)PrefabUtility.InstantiatePrefab(savedParts["Larch_Cone_Immature"], scene);
                cone.name = "SpringCone";
                Vector3 coneTarget = Find(model.transform, "Anchor_ConeStudy").position + new Vector3(0.036f, -0.014f, 0.043f);
                Transform joint = Find(model.transform, "Anchor_Fork");
                joint.SetParent(Find(model.transform, "BoughJoint_05"), true);
                Find(model.transform, "Anchor_Perch").SetParent(Find(model.transform, "SprayJoint_08"), true);
                cone.transform.SetParent(model.transform, true);
                cone.transform.position = coneTarget;
                cone.SetActive(false);

                var skin = model.GetComponentsInChildren<SkinnedMeshRenderer>();
                foreach (var renderer in skin)
                {
                    Bounds reserve = renderer.localBounds;
                    reserve.Expand(new Vector3(1.55f, 0.58f, 1.55f));
                    renderer.localBounds = reserve;
                    renderer.skinnedMotionVectors = true;
                }
                var larchLod = root.AddComponent<LODGroup>();
                larchLod.fadeMode = LODFadeMode.CrossFade;
                larchLod.animateCrossFading = false;
                float[] heights = { 0.62f, 0.28f, 0.022f };
                larchLod.SetLODs(heights.Select((height, i) => new LOD(height,
                    skin.Where(renderer => renderer.name.EndsWith($"_LOD{i}", StringComparison.Ordinal)).Cast<Renderer>().ToArray())
                    { fadeTransitionWidth = 0.11f }).ToArray());
                larchLod.RecalculateBounds();

                var habitats = Find(model.transform, "Larch_Microhabitat").gameObject;
                var habitatLod = habitats.AddComponent<LODGroup>();
                habitatLod.SetLODs(new[] { new LOD(0.16f, new[] { habitats.GetComponent<Renderer>() }) });
                habitatLod.RecalculateBounds();
                CreateCollision(root.transform, model.transform, scene);

                static bool Needle(Renderer renderer) => renderer.name.Contains("Needles") || renderer.name.Contains("Sprays");
                var joints = model.GetComponentsInChildren<Transform>().Where(item => item.name == "CrownJoint" ||
                    item.name.StartsWith("BoughJoint_", StringComparison.Ordinal) ||
                    item.name.StartsWith("SprayJoint_", StringComparison.Ordinal)).Select(item =>
                {
                    int tier = item.name == "CrownJoint" ? 0 : item.name.StartsWith("Bough", StringComparison.Ordinal) ? 1 : 2;
                    int id = tier == 0 ? 0 : int.Parse(item.name.AsSpan(item.name.LastIndexOf('_') + 1));
                    return new LarchEnvironment.WindJoint
                    {
                        joint = item, rest = item.localRotation, tier = tier, phase = id * 2.39996323f + tier * 0.83f
                    };
                }).ToArray();
                root.AddComponent<LarchEnvironment>().Configure(joints,
                    skin.Where(renderer => renderer.name.StartsWith("Larch_Wood", StringComparison.Ordinal)).ToArray(),
                    skin.Where(Needle).ToArray(), cone);
                return PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) ?? throw new IOException("Could not save larch prefab.");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static void CreateCollision(Transform tree, Transform model, Scene scene)
        {
            var compound = new GameObject("Larch Solid Colliders");
            SceneManager.MoveGameObjectToScene(compound, scene);
            compound.transform.SetParent(tree, false);
            var bole = model.GetComponentsInChildren<Transform>().Where(item => item.name.StartsWith("Contact_Bole_", StringComparison.Ordinal))
                .OrderBy(item => item.position.y).Select(item => item.position).ToArray();
            Segment("COL_Bole_Base", new Vector3(0f, -0.36f, 0f), bole[0], 0.392f);
            for (int i = 0; i < bole.Length - 1; i++)
                Segment($"COL_Bole_{i}", bole[i], bole[i + 1], Mathf.Max(0.21f, 0.398f - 0.034f * i));
            float[] outerRadii = { 0.133f, 0.106f, 0.108f, 0.082f, 0.110f };
            for (int root = 0; root < outerRadii.Length; root++)
            {
                Vector3 Joint(int j) => Find(model, $"Contact_Root_{root}_{j}").position;
                Segment($"COL_Root_{root}_Inner", Joint(0), Joint(1), outerRadii[root] * 1.45f);
                Segment($"COL_Root_{root}_Outer", Joint(1), Joint(2), outerRadii[root]);
            }

            void Segment(string name, Vector3 a, Vector3 b, float radius)
            {
                var item = new GameObject(name);
                SceneManager.MoveGameObjectToScene(item, scene);
                item.transform.SetParent(compound.transform, false);
                item.transform.SetPositionAndRotation((a + b) * 0.5f, Quaternion.FromToRotation(Vector3.up, b - a));
                var capsule = item.AddComponent<CapsuleCollider>();
                capsule.height = Vector3.Distance(a, b) + radius * 2f;
                capsule.radius = radius;
            }
        }

        private static void PlaceInLaboratory(GameObject prefab)
        {
            Scene scene = SceneManager.GetSceneByPath(Laboratory);
            bool isOpen = scene.IsValid() && scene.isLoaded;
            if (!isOpen)
                scene = EditorSceneManager.OpenScene(Laboratory, OpenSceneMode.Additive);
            try
            {
                var roots = scene.GetRootGameObjects();
                var previous = roots.SingleOrDefault(item => item.name == StationName);
                if (previous != null)
                    Object.DestroyImmediate(previous);
                var neighbors = roots.Where(item => item != null && (item.name.StartsWith("TREE_", StringComparison.Ordinal) ||
                    item.name.EndsWith(" Station", StringComparison.Ordinal))).ToArray();
                var light = roots.Select(item => item != null ? item.GetComponent<TreeLaboratoryLighting>() : null).Single(item => item != null);
                var rig = roots.Single(item => item != null && item.name == "Exploration Rig");
                var station = new GameObject(StationName);
                SceneManager.MoveGameObjectToScene(station, scene);
                station.transform.position = new Vector3(58f, 0.55f, -17f);
                var larch = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                larch.transform.SetParent(station.transform, false);
                Transform Point(string name, Vector3 relative)
                {
                    var item = new GameObject(name);
                    SceneManager.MoveGameObjectToScene(item, scene);
                    item.transform.SetParent(station.transform, false);
                    item.transform.localPosition = relative;
                    return item.transform;
                }

                var terrain = Load<GameObject>(TerrainPath).transform;
                var groundMaterial = Load<Material>("Assets/_Project/Environment/Trees/Materials/M_Lab_Ground_Ground.mat");
                string[] groundNames = { "LarchGround_Slope", "LarchGround_Flat", "LarchGround_Stones" };
                var surfaces = new GameObject[groundNames.Length];
                for (int i = 0; i < surfaces.Length; i++)
                {
                    var part = Point(groundNames[i], Vector3.zero).gameObject;
                    var mesh = Find(terrain, groundNames[i]).GetComponent<MeshFilter>().sharedMesh;
                    part.AddComponent<MeshFilter>().sharedMesh = mesh;
                    part.AddComponent<MeshRenderer>().sharedMaterial = groundMaterial;
                    part.AddComponent<MeshCollider>().sharedMesh = mesh;
                    part.SetActive(i == 0);
                    surfaces[i] = part;
                }
                PlaceDuff(scene, station.transform, surfaces[0].GetComponent<Collider>());

                var camera = Point("Larch Reference Camera", Vector3.zero).gameObject.AddComponent<Camera>();
                camera.enabled = false;
                camera.nearClipPlane = 0.009f;
                camera.farClipPlane = 380f;
                camera.allowDynamicResolution = false;
                camera.gameObject.AddComponent<HDAdditionalCameraData>().antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
                Vector3 treeBase = station.transform.position;
                Transform target = larch.transform;
                Vector3 near = Find(target, "Anchor_ShootStudy").position - treeBase;
                Vector3 side = (Find(target, "Anchor_ShootSide").position - treeBase - near).normalized;
                Vector3 cone = Find(target, "Anchor_ConeStudy").position - treeBase;
                var states = new List<LarchLaboratory.ViewState>();
                TreeLaboratoryRun.Pose View(string label, Vector3 eye, Vector3 aim, float horizontal,
                    TreeLabCondition condition = TreeLabCondition.Daylight, int lod = 0,
                    LarchSeason season = LarchSeason.Summer, int ground = 0, float wind = 0)
                {
                    Transform pose = Point(label, eye);
                    pose.rotation = Quaternion.LookRotation(aim - eye);
                    states.Add(new LarchLaboratory.ViewState { pose = pose, season = season, terrain = ground, wind = wind });
                    return new TreeLaboratoryRun.Pose { transform = pose, horizontalFov = horizontal, condition = condition, forcedLod = lod };
                }
                Vector3 hero = new(-28f, 6.3f, -43f);
                Vector3 crown = new(0.24f, 14.0f, 0.08f);
                Vector3 collar = new(-0.39f, 0.28f, -0.30f);
                Vector3 rootsEye = new(-1.75f, 1.05f, -2.35f);
                var poses = new[]
                {
                    View("01-larch-daylight", hero, crown, 59),
                    View("02-larch-roots-slope", rootsEye, collar, 48),
                    View("03-larch-roots-flat", rootsEye, collar, 48, TreeLabCondition.Overcast, ground: 1),
                    View("04-larch-roots-stony", rootsEye, collar, 48, ground: 2),
                    View("05-larch-bark-wet", new Vector3(0.15f, 1.23f, -0.61f), new Vector3(0.10f, 1.29f, -0.24f), 49, TreeLabCondition.WetSurfaces),
                    View("06-larch-needles", near - side * 0.22f + Vector3.up * 0.105f, near, 52, TreeLabCondition.Overcast),
                    View("07-larch-cones", cone - side * 0.188f + Vector3.up * 0.068f, cone, 41),
                    View("08-larch-backlight", new Vector3(-4f, 1.70f, -7.2f), new Vector3(0, 10.5f, 0), 76, TreeLabCondition.Backlight),
                    View("09-larch-dawn", hero, crown, 59, TreeLabCondition.Dawn),
                    View("10-larch-night", hero, crown, 59, TreeLabCondition.Night),
                    View("11-larch-autumn", hero, crown, 59, TreeLabCondition.Daylight, season: LarchSeason.Autumn),
                    View("12-larch-winter", hero, crown, 59, TreeLabCondition.Overcast, season: LarchSeason.Winter),
                    View("13-larch-lod1", hero, crown, 59, lod: 1),
                    View("14-larch-lod2", hero, crown, 59, lod: 2),
                    View("15-larch-wind", new Vector3(-5.3f, 3.0f, -9.1f), new Vector3(0, 9.7f, 0), 80, wind: 14f),
                };
                var benchmark = View("Larch Benchmark", new Vector3(0, 6.2f, -31f), new Vector3(0, 14f, 7f), 76, lod: -1);
                var entry = View("Larch Entry", new Vector3(-3.8f, 0.05f, -8.0f), new Vector3(0, 0.05f, 0), 78, lod: -1);
                var run = station.AddComponent<TreeLaboratoryRun>();
                run.Configure(camera, rig.GetComponentInChildren<Camera>(), light, larch, poses, benchmark.transform);
                run.ConfigureAdditionalSubject(LarchLaboratory.DiagnosticArgument, neighbors,
                    Find(target, "Anchor_BarkShelter"), Find(target, "Anchor_LarchRoot"), null, null);
                station.AddComponent<LarchLaboratory>().Configure(larch.GetComponent<LarchEnvironment>(),
                    run, light, rig.transform, entry.transform, surfaces, states.ToArray());
                if (!EditorSceneManager.SaveScene(scene))
                    throw new IOException("Could not save the larch station in TreeLaboratory.");
            }
            finally
            {
                if (!isOpen)
                    EditorSceneManager.CloseScene(scene, true);
            }
        }

        private static void PlaceDuff(Scene scene, Transform ground, Collider surface)
        {
            var litter = Load<GameObject>(Root + "/Accessories/Larch_Duff_Cluster.prefab");
            var fallen = Load<GameObject>(Root + "/Accessories/Larch_Cone_Fallen.prefab");
            Physics.SyncTransforms();
            var terrain = surface.transform;
            for (int i = 0; i < 20; i++)
            {
                float heading = i * 2.39996323f;
                float radius = 0.75f + 0.51f * Mathf.Sqrt(i);
                Vector3 position = terrain.position + new Vector3(Mathf.Cos(heading) * radius, 1.1f, Mathf.Sin(heading) * radius);
                if (!surface.Raycast(new Ray(position, Vector3.down), out var hit, 2f))
                    continue;
                var item = (GameObject)PrefabUtility.InstantiatePrefab(i % 6 == 3 ? fallen : litter, scene);
                item.transform.SetParent(ground, false);
                item.transform.SetPositionAndRotation(hit.point, Quaternion.FromToRotation(Vector3.up, hit.normal) * Quaternion.Euler(0, i * 137.5078f, 0));
            }
        }

        [MenuItem("Evoria/Tree Laboratory/Validate European Larch")]
        public static void Validate()
        {
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var asset = Load<GameObject>(PrefabPath);
                var tree = (GameObject)PrefabUtility.InstantiatePrefab(asset, scene);
                var unit = Find(Load<GameObject>(TerrainPath).transform, "Larch_UnitReference_1m").GetComponent<MeshFilter>().sharedMesh.bounds.size;
                if (Vector3.Distance(unit, new Vector3(0.248f, 1f, 0.17f)) > 0.003f)
                    throw new InvalidOperationException($"Unexpected metric FBX dimensions {unit}.");
                var levels = tree.GetComponent<LODGroup>().GetLODs();
                if (levels.Length != 3 || tree.GetComponentsInChildren<CapsuleCollider>().Length < 14)
                    throw new InvalidOperationException("The autonomous larch prefab is incomplete.");
                var bounds = levels[0].renderers[0].bounds;
                long previous = long.MaxValue;
                for (int i = 0; i < levels.Length; i++)
                {
                    long triangles = 0;
                    foreach (SkinnedMeshRenderer renderer in levels[i].renderers)
                    {
                        var mesh = renderer.sharedMesh;
                        if (renderer.bones.Length < 2 || renderer.rootBone == null ||
                            !mesh.HasVertexAttribute(VertexAttribute.Color) || !mesh.HasVertexAttribute(VertexAttribute.TexCoord0) ||
                            !mesh.HasVertexAttribute(VertexAttribute.Normal) || !mesh.HasVertexAttribute(VertexAttribute.Tangent) ||
                            renderer.sharedMaterials.Any(material => material.shader.name != "HDRP/Lit"))
                            throw new InvalidOperationException("FBX lost an anatomy, shading or wind channel on " + renderer.name);
                        if (i == 0)
                            bounds.Encapsulate(renderer.bounds);
                        for (int submesh = 0; submesh < mesh.subMeshCount; submesh++)
                            triangles += mesh.GetIndexCount(submesh) / 3;
                    }
                    if (triangles <= 0 || triangles >= previous)
                        throw new InvalidOperationException($"Invalid triangle progression at LOD{i}.");
                    previous = triangles;
                    Debug.Log($"Larch LOD{i}: {triangles} triangles, {levels[i].renderers.Length} skinned renderers");
                }
                if (bounds.max.y < 28.5f || bounds.max.y > 30f || Find(tree.transform, "Anchor_Ground").position.sqrMagnitude > 0.000004f)
                    throw new InvalidOperationException($"Incorrect larch height or origin: {bounds}.");
                Debug.Log($"Larch scene-independent prefab, 1 m witness, bounds {bounds.size.ToString("F3")}, heights, channels and capsules verified.");
                var textures = AssetDatabase.GetDependencies(PrefabPath, true)
                    .Where(path => path.StartsWith(Root + "/Textures/", StringComparison.Ordinal)).Select(Load<Texture2D>).ToArray();
                Debug.Log($"Larch textures: {textures.Length}; {textures.Sum(UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong)} bytes Unity runtime size.");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }
    }
}
