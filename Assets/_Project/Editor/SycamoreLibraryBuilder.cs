using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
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
    internal static class SycamoreLibraryBuilder
    {
        internal const string Id = "TREE_SYCAMORE_MAPLE_HERO_01";
        internal const string Root = "Assets/_Project/Environment/Trees/Sapindaceae/Acer/pseudoplatanus";
        internal const string PrefabPath = Root + "/Prefabs/" + Id + ".prefab";
        internal const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";

        private static readonly string[] Models = { Id, "SYCAMORE_DRY_LEAF", "SYCAMORE_DRY_SAMARAS", "SYCAMORE_LITTER_PATCH", "SYCAMORE_UNIT_REFERENCE" };

        [MenuItem("Evoria/Tree Laboratory/Import and place Sycamore")]
        public static void Create()
        {
            AssetDatabase.Refresh();
            ConfigureImports();
            var materialProfiles = CreateMaterials(Diffusion());
            var prefab = CreateHero(materialProfiles);
            CreateAccessories(materialProfiles);
            Validate();
            if (!System.Environment.GetCommandLineArgs().Contains("-sycamore-import-only"))
                PlaceInLaboratory(prefab);
            AssetDatabase.SaveAssets();
        }

        public static void InstallInLaboratory()
        {
            Diffusion();
            PlaceInLaboratory(Load<GameObject>(PrefabPath));
            AssetDatabase.SaveAssets();
        }

        internal static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        internal static GameObject Model(string name) => Load<GameObject>($"{Root}/Models/{name}.fbx");

        private static void ConfigureImports()
        {
            foreach (string name in Models)
            {
                string path = $"{Root}/Models/{name}.fbx";
                var importer = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new FileNotFoundException(path);
                importer.globalScale = 1;
                importer.useFileScale = true;
                importer.bakeAxisConversion = true;
                importer.preserveHierarchy = true;
                importer.optimizeGameObjects = false;
                importer.animationType = name == Id ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
                importer.importAnimation = false;
                importer.importCameras = false;
                importer.importLights = false;
                importer.importNormals = ModelImporterNormals.Import;
                importer.importTangents = ModelImporterTangents.CalculateMikk;
                importer.importVertexColors = true;
                importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                importer.meshCompression = ModelImporterMeshCompression.Off;
                importer.SaveAndReimport();
            }

            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = path.EndsWith("_BaseColor.png", StringComparison.Ordinal);
                bool cutout = path.EndsWith("_Leaf_BaseColor.png", StringComparison.Ordinal);
                importer.textureType = path.EndsWith("_Normal.png", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = color;
                importer.alphaSource = color && !cutout ? TextureImporterAlphaSource.None : TextureImporterAlphaSource.FromInput;
                importer.alphaIsTransparency = cutout;
                importer.mipmapEnabled = true;
                importer.mipMapsPreserveCoverage = cutout;
                importer.alphaTestReferenceValue = 0.42f;
                importer.wrapMode = path.Contains("_Leaf_", StringComparison.Ordinal) ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.filterMode = FilterMode.Trilinear;
                importer.anisoLevel = 8;
                importer.maxTextureSize = 2048;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                importer.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings Diffusion()
        {
            string path = Root + "/Materials/DP_SycamoreLeaf.asset";
            var settings = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (settings == null)
            {
                settings = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(settings, path);
            }
            settings.scatteringDistance = new Color(0.24f, 0.46f, 0.17f);
            settings.transmissionTint = new Color(0.54f, 0.69f, 0.31f);
            EditorUtility.SetDirty(settings);

            var defaultProfile = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>()?.volumeProfile;
            if (defaultProfile == null || !defaultProfile.TryGet(out DiffusionProfileList list))
                throw new InvalidOperationException("The HDRP default volume must provide a Diffusion Profile List.");
            var existing = (list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>()).Where(p => p != null).ToArray();
            if (!existing.Contains(settings))
            {
                if (existing.Length >= 15)
                    throw new InvalidOperationException("The HDRP default diffusion list is full.");
                list.diffusionProfiles.Override(existing.Append(settings).ToArray());
                EditorUtility.SetDirty(list);
            }
            return settings;
        }

        private static Dictionary<string, Material> CreateMaterials(DiffusionProfileSettings profile)
        {
            var entries = new Dictionary<string, Material>();
            Shader shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
            Material Add(string name, Color color, float smoothness, bool twoSided = false)
            {
                string path = $"{Root}/Materials/M_{name}.mat";
                var material = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (material == null)
                {
                    material = new Material(shader);
                    AssetDatabase.CreateAsset(material, path);
                }
                material.SetColor("_BaseColor", color);
                material.SetFloat("_Metallic", 0f);
                material.SetFloat("_Smoothness", smoothness);
                material.SetFloat("_DoubleSidedEnable", twoSided ? 1 : 0);
                material.SetFloat("_DoubleSidedNormalMode", 1);
                material.SetFloat("_EnableGeometricSpecularAA", 1);
                material.enableInstancing = true;
                entries.Add(name, material);
                return material;
            }

            foreach (var row in new (string label, string maps, bool isLeaf, float normal)[]
            {
                ("MapleBark", "Bark", false, 0.94f),
                ("MapleYoung", "Young", false, 0.73f),
                ("MapleLeaf", "Leaf", true, 0.50f),
                ("MapleLitter", "Leaf", true, 0.56f)
            })
            {
                bool litter = row.label == "MapleLitter";
                var material = Add(row.label, litter ? new Color(2.33f, 0.69f, 0.32f, 1f) : Color.white, 0.34f, row.isLeaf);
                Texture2D Texture(string map) => Load<Texture2D>($"{Root}/Textures/T_Sycamore_{row.maps}_{map}.png");
                material.SetTexture("_BaseColorMap", Texture("BaseColor"));
                material.SetTexture("_NormalMap", Texture("Normal"));
                material.SetTexture("_MaskMap", Texture("Mask"));
                material.SetFloat("_NormalScale", row.normal);
                material.SetFloat("_AlphaCutoffEnable", row.isLeaf ? 1 : 0);
                material.SetFloat("_AlphaCutoff", 0.42f);
                material.SetFloat("_SmoothnessRemapMin", 0);
                material.SetFloat("_SmoothnessRemapMax", 1);
                if (row.isLeaf && !litter)
                {
                    material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    material.SetTexture("_ThicknessMap", Texture("Thickness"));
                    material.SetVector("_ThicknessRemap", new Vector4(0.035f, 0.43f, 0, 0));
                    HDMaterial.SetDiffusionProfile(material, profile);
                }
            }

            foreach (var row in new (string label, float r, float g, float b, float roughness, bool twoSided)[]
            {
                ("MaplePetiole", 0.145f, 0.097f, 0.048f, 0.68f, false),
                ("MapleBud", 0.184f, 0.240f, 0.071f, 0.55f, false),
                ("MapleFlower", 0.51f, 0.54f, 0.176f, 0.73f, false),
                ("MapleAnther", 0.45f, 0.29f, 0.084f, 0.71f, false),
                ("MapleSamara", 0.267f, 0.338f, 0.109f, 0.64f, true),
                ("MapleDryFruit", 0.347f, 0.205f, 0.071f, 0.76f, true),
                ("MapleDryVein", 0.177f, 0.100f, 0.047f, 0.68f, false),
                ("MapleWood", 0.38f, 0.229f, 0.120f, 0.79f, false),
                ("MapleMoss", 0.135f, 0.169f, 0.045f, 0.83f, true),
                ("MapleMossTip", 0.227f, 0.272f, 0.063f, 0.80f, true),
                ("MapleLichen", 0.195f, 0.212f, 0.161f, 0.82f, true),
                ("MapleLichenRim", 0.235f, 0.249f, 0.193f, 0.86f, true),
                ("MapleFungus", 0.204f, 0.132f, 0.085f, 0.82f, true),
                ("MapleFungusRim", 0.432f, 0.334f, 0.215f, 0.84f, true),
            })
                Add(row.label, new Color(row.r, row.g, row.b, 1), 1 - row.roughness, row.twoSided);

            foreach (var material in entries.Values)
            {
                HDMaterial.ValidateMaterial(material);
                EditorUtility.SetDirty(material);
            }
            return entries;
        }

        internal static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private static GameObject InstantiateModel(string id, Scene scene, Dictionary<string, Material> materials)
        {
            var model = (GameObject)PrefabUtility.InstantiatePrefab(Model(id), scene);
            PrefabUtility.UnpackPrefabInstance(model, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            foreach (var lod in model.GetComponentsInChildren<LODGroup>(true))
                Object.DestroyImmediate(lod);
            foreach (var renderer in model.GetComponentsInChildren<Renderer>(true))
                renderer.sharedMaterials = renderer.sharedMaterials.Select(m => materials[m.name]).ToArray();
            return model;
        }

        private static GameObject CreateHero(Dictionary<string, Material> materials)
        {
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = InstantiateModel(Id, scene, materials);
                root.name = Id;
                foreach (var filter in root.GetComponentsInChildren<MeshFilter>(true).Where(f => f.name.StartsWith("COL_Maple_", StringComparison.Ordinal)))
                {
                    filter.gameObject.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                    Object.DestroyImmediate(filter.GetComponent<MeshRenderer>());
                    Object.DestroyImmediate(filter);
                }

                foreach (var skin in root.GetComponentsInChildren<SkinnedMeshRenderer>(true))
                {
                    Bounds envelope = skin.localBounds;
                    envelope.Expand(1.4f);
                    skin.localBounds = envelope;
                    skin.skinnedMotionVectors = true;
                }

                var renderers = root.GetComponentsInChildren<Renderer>(true);
                var lod = root.AddComponent<LODGroup>();
                lod.fadeMode = LODFadeMode.CrossFade;
                float[] thresholds = { 0.69f, 0.33f, 0.025f };
                var levels = thresholds.Select((ratio, i) => new LOD(ratio, renderers.Where(r => r.name.EndsWith($"_LOD{i}", StringComparison.Ordinal)).ToArray())
                {
                    fadeTransitionWidth = 0.15f,
                }).ToArray();
                if (levels.Any(l => l.renderers.Length == 0))
                    throw new InvalidOperationException("Every sycamore LOD must contain renderers.");
                lod.SetLODs(levels);
                lod.RecalculateBounds();

                AddOptionalVisibility(root, scene, "Microhabitat detail", new[] { "Maple_Lichen", "Maple_Moss", "Maple_Fungi" }, 0.46f);
                foreach (string name in new[] { "Maple_SpringFlowers", "Maple_SummerSamaras", "Maple_AutumnSamaras", "Maple_WinterBuds" })
                {
                    var objectWithRenderer = Find(root, name);
                    var organLod = objectWithRenderer.gameObject.AddComponent<LODGroup>();
                    organLod.fadeMode = LODFadeMode.CrossFade;
                    organLod.SetLODs(new[] { new LOD(0.59f, objectWithRenderer.GetComponents<Renderer>()) { fadeTransitionWidth = 0.15f } });
                    organLod.RecalculateBounds();
                }

                var joints = new List<SycamoreEnvironment.WindJoint>();
                foreach (var transform in root.GetComponentsInChildren<Transform>(true))
                {
                    int tier = transform.name switch
                    {
                        "Wind_Stem" => 0,
                        string n when n.StartsWith("Wind_Bough_", StringComparison.Ordinal) => 1,
                        string n when n.StartsWith("Wind_Spray_", StringComparison.Ordinal) => 2,
                        string n when n.StartsWith("Wind_Leaf_", StringComparison.Ordinal) => 3,
                        _ => -1,
                    };
                    if (tier < 0)
                        continue;
                    joints.Add(new SycamoreEnvironment.WindJoint
                    {
                        axis = transform, rest = transform.localRotation, tier = tier,
                        phase = Mathf.Repeat(joints.Count * 2.399963f, Mathf.PI * 2)
                    });
                }
                if (joints.Count != 1 + 3 * 8)
                    throw new InvalidOperationException($"Expected stem and 24 descendants, imported {joints.Count} wind joints.");
                root.AddComponent<SycamoreEnvironment>().Configure(joints.ToArray(),
                    renderers.Where(r => r.name.StartsWith("Maple_FusedWood_", StringComparison.Ordinal) || r.name.StartsWith("Maple_YoungWood_", StringComparison.Ordinal)).ToArray(),
                    renderers.Where(IsFoliage).ToArray(),
                    Find(root, "Maple_SpringFlowers").gameObject, Find(root, "Maple_SummerSamaras").gameObject,
                    Find(root, "Maple_AutumnSamaras").gameObject, Find(root, "Maple_WinterBuds").gameObject);
                return PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) ?? throw new IOException(PrefabPath);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        internal static bool IsFoliage(Renderer renderer) =>
            renderer.name.StartsWith("Maple_Blade_", StringComparison.Ordinal) || renderer.name.StartsWith("Maple_Spray_", StringComparison.Ordinal);

        private static void AddOptionalVisibility(GameObject root, Scene scene, string name, string[] memberNames, float ratio)
        {
            var owner = new GameObject(name);
            SceneManager.MoveGameObjectToScene(owner, scene);
            owner.transform.SetParent(root.transform, false);
            var renderers = new List<Renderer>();
            foreach (string member in memberNames)
            {
                var child = Find(root, member);
                child.SetParent(owner.transform, true);
                renderers.Add(child.GetComponent<Renderer>());
            }
            var lod = owner.AddComponent<LODGroup>();
            lod.fadeMode = LODFadeMode.CrossFade;
            lod.SetLODs(new[] { new LOD(ratio, renderers.ToArray()) { fadeTransitionWidth = 0.15f } });
            lod.RecalculateBounds();
        }

        private static void CreateAccessories(Dictionary<string, Material> materials)
        {
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                foreach (string name in Models.Skip(1).Take(3))
                    PrefabUtility.SaveAsPrefabAsset(InstantiateModel(name, scene, materials), $"{Root}/Prefabs/{name}.prefab");

                const string fallId = "SYCAMORE_SAMARAS_FALL";
                var root = new GameObject(fallId);
                SceneManager.MoveGameObjectToScene(root, scene);
                var seed = InstantiateModel("SYCAMORE_DRY_SAMARAS", scene, materials);
                seed.name = "Rotor";
                seed.transform.SetParent(root.transform, false);
                string path = $"{Root}/Prefabs/{fallId}.anim";
                var clip = AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
                if (clip == null)
                {
                    clip = new AnimationClip();
                    AssetDatabase.CreateAsset(clip, path);
                }
                clip.ClearCurves();
                clip.legacy = true;
                clip.wrapMode = WrapMode.ClampForever;
                float duration = 2.15f;
                clip.SetCurve("Rotor", typeof(Transform), "localPosition.y", AnimationCurve.Linear(0, 1.83f, duration, 0.012f));
                clip.SetCurve("Rotor", typeof(Transform), "localPosition.x", AnimationCurve.EaseInOut(0, 0, duration, 0.38f));
                var rotation = new AnimationCurve[] { new(), new(), new(), new() };
                for (int frame = 0; frame <= 48; frame++)
                {
                    float t = frame / 48f;
                    float angle = 3120 * t;
                    Quaternion pose = Quaternion.Euler(8 + Mathf.Sin(t * 37) * 17 * (1 - t), angle, 6 * Mathf.Sin(t * 19));
                    rotation[0].AddKey(t * duration, pose.x);
                    rotation[1].AddKey(t * duration, pose.y);
                    rotation[2].AddKey(t * duration, pose.z);
                    rotation[3].AddKey(t * duration, pose.w);
                }
                for (int i = 0; i < rotation.Length; i++)
                    clip.SetCurve("Rotor", typeof(Transform), "localRotation." + "xyzw"[i], rotation[i]);
                clip.EnsureQuaternionContinuity();
                EditorUtility.SetDirty(clip);
                seed.transform.localPosition = Vector3.up * 1.83f;
                var animation = root.AddComponent<Animation>();
                animation.AddClip(clip, "SycamoreSamarasFall");
                animation.clip = clip;
                animation.playAutomatically = true;
                PrefabUtility.SaveAsPrefabAsset(root, $"{Root}/Prefabs/{fallId}.prefab");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static void PlaceInLaboratory(GameObject prefab)
        {
            Scene scene = EditorSceneManager.GetSceneByPath(Laboratory);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(Laboratory, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            var roots = scene.GetRootGameObjects();
            var ground = roots.SelectMany(r => r.GetComponentsInChildren<MeshCollider>()).Single(c => c.name == "TreeLaboratory_Ground");
            var instance = roots.SingleOrDefault(r => r.name == Id);
            if (instance == null)
            {
                var options = new[] { new Vector2(-27, 20), new Vector2(28, 31), new Vector2(-27, -29), new Vector2(36, -26),
                                      new Vector2(-47, 6), new Vector2(10, 47), new Vector2(-15, -52), new Vector2(52, 19) };
                var trees = roots.Where(r => r.name.StartsWith("TREE_", StringComparison.Ordinal)).Select(r => r.transform.position).ToArray();
                Physics.SyncTransforms();
                var grid = from x in Enumerable.Range(-3, 7)
                           from z in Enumerable.Range(-3, 7)
                           orderby Math.Abs(x) + Math.Abs(z)
                           select new Vector2(x * 23f, z * 23f);
                foreach (var point in options.Concat(grid))
                {
                    Vector3 candidate = new Vector3(point.x, 0, point.y);
                    if (trees.Any(p => (new Vector2(p.x, p.z) - point).sqrMagnitude < 19 * 19))
                        continue;
                    if (!ground.Raycast(new Ray(candidate + Vector3.up * 22, Vector3.down), out var contact, 45))
                        continue;
                    instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                    instance.transform.position = contact.point;
                    PrefabUtility.RecordPrefabInstancePropertyModifications(instance.transform);
                    break;
                }
                if (instance == null)
                    throw new InvalidOperationException("No free sycamore station was found on the Tree Laboratory floor.");
            }
            var lighting = roots.Select(r => r.GetComponent<TreeLaboratoryLighting>()).Single(c => c != null);
            var environment = instance.GetComponent<SycamoreEnvironment>();
            environment.ConnectLaboratory(lighting);
            PrefabUtility.RecordPrefabInstancePropertyModifications(environment);
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException($"Could not save {Laboratory}");
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Sycamore")]
        public static void Validate()
        {
            var metric = Find(Model("SYCAMORE_UNIT_REFERENCE"), "UnitReference_1m").GetComponent<MeshRenderer>().bounds.size;
            if (Mathf.Abs(metric.y - 1) > 0.002f || Mathf.Abs(metric.x - 0.248f) > 0.002f || Mathf.Abs(metric.z - 0.17f) > 0.002f)
                throw new InvalidOperationException($"Metric FBX probe mismatch: {metric:F4}");
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var tree = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(PrefabPath), scene);
                var group = tree.GetComponent<LODGroup>();
                var bounds = group.GetLODs()[0].renderers.Select(r => r.bounds).Aggregate((a, b) => { a.Encapsulate(b); return a; });
                if (tree.transform.position != Vector3.zero || Find(tree, "Anchor_Ground").position.sqrMagnitude > 0.00001f)
                    throw new InvalidOperationException("The sycamore pivot must be at the collar.");
                var colliders = tree.GetComponentsInChildren<Collider>();
                if (colliders.Length != 7 || tree.GetComponent<SycamoreEnvironment>() == null)
                    throw new InvalidOperationException("Expected one low trunk collider, six roots and environmental controls.");
                long triangles = 0;
                var textures = new HashSet<Texture>();
                foreach (LOD level in group.GetLODs())
                {
                    long levelTriangles = 0;
                    long vertices = 0;
                    foreach (var skin in level.renderers.Cast<SkinnedMeshRenderer>())
                    {
                        Mesh mesh = skin.sharedMesh;
                        var rigged = mesh.HasVertexAttribute(VertexAttribute.BlendWeight) && skin.bones.All(b => b != null);
                        bool data = mesh.HasVertexAttribute(VertexAttribute.Color) && mesh.HasVertexAttribute(VertexAttribute.Tangent) &&
                            mesh.HasVertexAttribute(VertexAttribute.TexCoord0) && mesh.HasVertexAttribute(VertexAttribute.TexCoord1);
                        if (!rigged || !data || skin.sharedMaterials.Any(m => m == null || m.shader.name != "HDRP/Lit"))
                            throw new InvalidOperationException($"Missing imported skin, PBR material or vertex channels on {skin.name}");
                        for (int i = 0; i < mesh.subMeshCount; i++)
                            levelTriangles += mesh.GetIndexCount(i) / 3;
                        vertices += mesh.vertexCount;
                        foreach (var material in skin.sharedMaterials)
                            foreach (int property in material.GetTexturePropertyNameIDs())
                                if (material.GetTexture(property) is Texture map)
                                    textures.Add(map);
                    }
                    Debug.Log($"SYCA LOD {level.screenRelativeTransitionHeight:F3} | {levelTriangles} triangles | {vertices} vertices | {level.renderers.Length} renderers");
                    triangles += levelTriangles;
                }
                long bytes = textures.Sum(t => Profiler.GetRuntimeMemorySizeLong(t));
                Debug.Log(FormattableString.Invariant($"SYCA clean scene | unit={metric:F4} | bounds including wind margin={bounds.size:F3} | root colliders={colliders.Length} | triangles across LODs={triangles} | textured runtime bytes={bytes}"));
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }
    }
}
