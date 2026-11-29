using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using Evoria.Trees;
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
    internal static class BlackAlderLibraryBuilder
    {
        private const string AssetRoot = "Assets/_Project/Environment/Trees/Betulaceae/Alnus/glutinosa";
        private const string Id = "TREE_BLACK_ALDER_HERO_01";
        private const string Models = AssetRoot + "/Models/";
        private const string MainModel = Models + Id + ".fbx";
        private const string PartsModel = Models + "ALNUS_GLUTINOSA_PARTS.fbx";
        private const string BankModel = Models + "BlackAlderLaboratory_Bank.fbx";
        private const string Prefab = AssetRoot + "/Prefabs/" + Id + ".prefab";
        private const string LaboratoryScene = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const string GroundMaterial = "Assets/_Project/Environment/Trees/Materials/M_Lab_Ground_Ground.mat";
        private const float Cutout = 0.41f;

        [MenuItem("Evoria/Tree Laboratory/Import Black Alder")]
        public static void Import()
        {
            foreach (string path in new[] { MainModel, PartsModel, BankModel })
                Load<GameObject>(path);
            Load<SceneAsset>(LaboratoryScene);
            EnsureFolder("Materials");
            EnsureFolder("Prefabs");
            ConfigureTextures();
            var diffusion = DiffusionProfile();
            var materials = CreateMaterials(diffusion);
            ConfigureModel(MainModel, true, materials);
            ConfigureModel(PartsModel, false, materials);
            ConfigureModel(BankModel, false, materials);
            var prefab = BuildPrefab(Load<GameObject>(MainModel));
            BuildParts(Load<GameObject>(PartsModel));
            Validate();
            RegisterDiffusion(diffusion);
            PlaceInLaboratory(prefab);
            AssetDatabase.SaveAssets();
        }

        public static void ImportAndBuildLaboratory()
        {
            Import();
            TreeLaboratoryBuilder.BuildPlayer();
        }

        private static T Load<T>(string path) where T : Object => AssetDatabase.LoadAssetAtPath<T>(path)
            ?? throw new FileNotFoundException(path);

        private static void EnsureFolder(string name)
        {
            if (!AssetDatabase.IsValidFolder(AssetRoot + "/" + name))
                AssetDatabase.CreateFolder(AssetRoot, name);
        }

        private static void ConfigureTextures()
        {
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { AssetRoot + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool packed = name.EndsWith("_Mask", StringComparison.Ordinal);
                bool leafAtlas = name.StartsWith("T_BlackAlder_Leaves_", StringComparison.Ordinal);
                bool cutout = color && leafAtlas;
                importer.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = color;
                importer.alphaSource = packed || cutout ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                importer.alphaIsTransparency = cutout;
                importer.mipmapEnabled = true;
                importer.mipMapsPreserveCoverage = cutout;
                importer.alphaTestReferenceValue = Cutout;
                importer.wrapMode = leafAtlas || name.Contains("_SmallSurfaces_") ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.filterMode = FilterMode.Trilinear;
                importer.anisoLevel = 8;
                importer.maxTextureSize = 2048;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                if (packed || cutout)
                    importer.SetPlatformTextureSettings(new TextureImporterPlatformSettings
                    {
                        name = "Standalone", overridden = true, maxTextureSize = 2048,
                        format = TextureImporterFormat.BC7, compressionQuality = 80,
                    });
                importer.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings DiffusionProfile()
        {
            string path = AssetRoot + "/DP_BlackAlderLeaf.asset";
            var diffusion = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (diffusion == null)
            {
                diffusion = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(diffusion, path);
            }
            diffusion.scatteringDistance = new Color(0.21f, 0.37f, 0.11f);
            diffusion.transmissionTint = new Color(0.44f, 0.61f, 0.19f);
            EditorUtility.SetDirty(diffusion);
            AssetDatabase.SaveAssetIfDirty(diffusion);
            return diffusion;
        }

        private static void RegisterDiffusion(DiffusionProfileSettings diffusion)
        {
            var settings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            if (settings?.volumeProfile == null)
                throw new InvalidOperationException("The HDRP project needs its default Volume Profile.");
            AddDiffusion(settings.volumeProfile, diffusion);
            AddDiffusion(Load<VolumeProfile>("Assets/_Project/Environment/Trees/TreeLaboratoryVolume.asset"), diffusion);
        }

        private static void AddDiffusion(VolumeProfile volume, DiffusionProfileSettings diffusion)
        {
            if (!volume.TryGet(out DiffusionProfileList list))
            {
                list = volume.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, volume);
                EditorUtility.SetDirty(volume);
            }
            var profiles = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (profiles.Contains(diffusion))
                return;
            if (profiles.Count(profile => profile != null) >= 15)
                throw new InvalidOperationException($"The diffusion profile list is full on {volume.name}.");
            list.diffusionProfiles.Override(profiles.Where(profile => profile != null).Append(diffusion).ToArray());
            EditorUtility.SetDirty(list);
        }

        private static Dictionary<string, Material> CreateMaterials(DiffusionProfileSettings diffusion)
        {
            var shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
            var materials = new Dictionary<string, Material> { ["Ground"] = Load<Material>(GroundMaterial) };
            foreach (var (label, maps, normal, leaf, clip, doubleSided) in new[]
            {
                ("AlderBark", "Bark", 0.84f, false, false, false),
                ("AlderTwigs", "Twigs", 0.49f, false, false, false),
                ("AlderLeaf", "Leaves", 0.63f, true, true, true),
                ("AlderSpray", "Leaves", 0.52f, true, true, true),
                ("AlderSmall", "SmallSurfaces", 0.56f, false, false, true),
                ("AlderLitter", "Leaves", 0.62f, false, true, true),
            })
            {
                string path = $"{AssetRoot}/Materials/M_{label}.mat";
                var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (mat == null)
                {
                    mat = new Material(shader);
                    AssetDatabase.CreateAsset(mat, path);
                }
                Texture2D Map(string channel) => Load<Texture2D>($"{AssetRoot}/Textures/T_BlackAlder_{maps}_{channel}.png");
                mat.SetTexture("_BaseColorMap", Map("BaseColor"));
                mat.SetTexture("_MaskMap", Map("Mask"));
                mat.SetTexture("_NormalMap", Map("Normal"));
                mat.SetFloat("_NormalScale", normal);
                mat.SetFloat("_Metallic", 0f);
                mat.SetFloat("_DoubleSidedEnable", doubleSided ? 1f : 0f);
                mat.SetFloat("_DoubleSidedNormalMode", 1f);
                mat.SetFloat("_AlphaCutoffEnable", clip ? 1f : 0f);
                mat.SetFloat("_AlphaCutoff", Cutout);
                mat.SetFloat("_UseShadowThreshold", 0f);
                mat.SetFloat("_EnableGeometricSpecularAA", 1f);
                if (leaf)
                {
                    mat.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    mat.SetTexture("_ThicknessMap", Map("Thickness"));
                    mat.SetVector("_ThicknessRemap", new Vector4(0.10f, 0.61f, 0f, 0f));
                    HDMaterial.SetDiffusionProfile(mat, diffusion);
                }
                mat.doubleSidedGI = doubleSided;
                mat.enableInstancing = true;
                HDMaterial.ValidateMaterial(mat);
                EditorUtility.SetDirty(mat);
                materials.Add(label, mat);
            }
            return materials;
        }

        private static void ConfigureModel(string path, bool skinned, Dictionary<string, Material> materials)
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
            importer.meshCompression = ModelImporterMeshCompression.Off;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            foreach (KeyValuePair<string, Material> entry in materials)
                importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), entry.Key), entry.Value);
            importer.SaveAndReimport();
        }

        private static Transform Find(GameObject parent, string name) => parent.GetComponentsInChildren<Transform>(true)
            .SingleOrDefault(t => t.name == name) ?? throw new InvalidOperationException($"Missing {name} on {parent.name}.");

        private static GameObject BuildPrefab(GameObject model)
        {
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject(Id);
                SceneManager.MoveGameObjectToScene(root, scene);
                var meshRoot = Instantiate(model, scene);
                meshRoot.name = "Alder Meshes and Wind Hierarchy";
                meshRoot.transform.SetParent(root.transform, false);
                if (meshRoot.TryGetComponent(out Animator animator))
                    Object.DestroyImmediate(animator);
                foreach (LODGroup inherited in meshRoot.GetComponentsInChildren<LODGroup>(true))
                    Object.DestroyImmediate(inherited);
                var scale = Find(meshRoot, "UnitReference_1m").GetComponent<MeshRenderer>();
                Vector3 dimensions = scale.bounds.size;
                if (Mathf.Abs(dimensions.y - 1) > 0.003f || Mathf.Abs(dimensions.x - 0.248f) > 0.003f || Mathf.Abs(dimensions.z - 0.170f) > 0.003f)
                    throw new InvalidOperationException($"FBX unit reference is {dimensions}, expected 0.248 × 1 × 0.170 m.");
                Object.DestroyImmediate(scale.gameObject);
                AddColliders(meshRoot, root.transform);

                var renderers = meshRoot.GetComponentsInChildren<Renderer>(true);
                var leaves = renderers.Where(r => r.name.StartsWith("Alder_Foliage_", StringComparison.Ordinal)).ToArray();
                var petioles = renderers.Where(r => r.name.StartsWith("Alder_Petioles_", StringComparison.Ordinal)).ToArray();
                var flowers = renderers.Where(r => r.name.StartsWith("Alder_Flowers_", StringComparison.Ordinal)).ToArray();
                var buds = renderers.Where(r => r.name.StartsWith("Alder_Buds_", StringComparison.Ordinal)).ToArray();
                foreach (var renderer in renderers)
                {
                    renderer.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    if (renderer is SkinnedMeshRenderer skin)
                    {
                        var bounds = skin.localBounds;
                        bounds.Expand(1.45f);
                        skin.localBounds = bounds;
                        skin.skinnedMotionVectors = true;
                        skin.quality = SkinQuality.Bone4;
                    }
                }
                foreach (var renderer in flowers.Concat(buds))
                    renderer.enabled = false;

                var lod = root.AddComponent<LODGroup>();
                var levels = new[] { 0.67f, 0.29f, 0.024f }.Select((height, index) => new LOD(height,
                    renderers.Where(r => r.name.EndsWith($"_LOD{index}", StringComparison.Ordinal)).ToArray()) { fadeTransitionWidth = 0.14f }).ToArray();
                lod.fadeMode = LODFadeMode.CrossFade;
                lod.animateCrossFading = false;
                lod.SetLODs(levels);
                lod.RecalculateBounds();

                var joints = meshRoot.GetComponentsInChildren<Transform>(true)
                    .Where(t => t.name.Length > 3 && t.name[0] == 'W' && t.name[1] is >= '0' and <= '3' && t.name[2] == '_')
                    .Select((axis, index) => new BlackAlderEnvironment.Joint
                    { axis = axis, rest = axis.localRotation, tier = axis.name[1] - '0', phase = index * 2.3999632f % (2 * Mathf.PI) }).ToArray();
                if (joints.Select(j => j.tier).Distinct().Count() != 4)
                    throw new InvalidOperationException("The four alder wind tiers did not survive FBX import.");
                Find(meshRoot, "Anchor_Fork").SetParent(Find(meshRoot, "W1_ShoreFork"), true);
                Find(meshRoot, "Anchor_Perch").SetParent(Find(meshRoot, "W1_BankLow"), true);
                Find(meshRoot, "Anchor_Foliage").SetParent(Find(meshRoot, "W1_BankLow"), true);
                var bark = renderers.Where(r => r.name.StartsWith("Alder_Surface_", StringComparison.Ordinal)
                    || r.name.StartsWith("Alder_Branches_", StringComparison.Ordinal) || r.name.StartsWith("Alder_Twigs_", StringComparison.Ordinal)).ToArray();
                root.AddComponent<BlackAlderEnvironment>().Configure(joints, bark, leaves, petioles, buds, flowers);
                return Save(root, Prefab);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static GameObject Instantiate(GameObject model, Scene scene)
        {
            var instance = (GameObject)PrefabUtility.InstantiatePrefab(model, scene);
            PrefabUtility.UnpackPrefabInstance(instance, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            return instance;
        }

        private static GameObject Save(GameObject root, string path) => PrefabUtility.SaveAsPrefabAsset(root, path)
            ?? throw new IOException($"Failed to save {path}.");

        private static void AddColliders(GameObject meshRoot, Transform root)
        {
            var markers = meshRoot.GetComponentsInChildren<Transform>(true).Where(t => t.name.StartsWith("COL_", StringComparison.Ordinal)).ToArray();
            var collision = new GameObject("Compound Colliders").transform;
            SceneManager.MoveGameObjectToScene(collision.gameObject, root.gameObject.scene);
            collision.SetParent(root, false);
            foreach (Transform start in markers.Where(t => t.name.EndsWith("_Start", StringComparison.Ordinal)))
            {
                string key = start.name[..^6];
                Vector3 a = start.position;
                Vector3 b = Find(meshRoot, key + "_End").position;
                float radius = Vector3.Distance(a, Find(meshRoot, key + "_Radius").position);
                var capsule = new GameObject(key).AddComponent<CapsuleCollider>();
                SceneManager.MoveGameObjectToScene(capsule.gameObject, root.gameObject.scene);
                capsule.transform.SetParent(collision, false);
                capsule.transform.SetPositionAndRotation((a + b) * 0.5f, Quaternion.FromToRotation(Vector3.up, b - a));
                capsule.radius = radius;
                capsule.height = Vector3.Distance(a, b) + 2 * radius;
            }
            foreach (Transform marker in markers)
                Object.DestroyImmediate(marker.gameObject);
        }

        private static void BuildParts(GameObject model)
        {
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var instance = Instantiate(model, scene);
                foreach (Transform part in instance.transform.Cast<Transform>().ToArray())
                {
                    part.SetParent(null, true);
                    Save(part.gameObject, $"{AssetRoot}/Prefabs/{part.name}.prefab");
                }
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static void PlaceInLaboratory(GameObject prefab)
        {
            var scene = EditorSceneManager.GetSceneByPath(LaboratoryScene);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(LaboratoryScene, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            var roots = scene.GetRootGameObjects();
            var lighting = roots.Select(r => r.GetComponent<TreeLaboratoryLighting>()).Single(c => c != null);
            var sun = roots.Single(r => r.name == "Laboratory Sun").GetComponent<Light>();
            var volume = roots.Single(r => r.name == "Laboratory Global Volume").GetComponent<Volume>();
            var explorer = roots.SelectMany(r => r.GetComponentsInChildren<CharacterController>(true))
                .Single(c => c.GetComponentInChildren<Camera>(true) != null);
            var station = roots.SingleOrDefault(r => r.name == "Black Alder Bank Station");
            if (station == null)
            {
                station = new GameObject("Black Alder Bank Station");
                SceneManager.MoveGameObjectToScene(station, scene);
                station.transform.position = new Vector3(-130, 0, 74);
                var bank = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(BankModel), station.transform);
                bank.name = "Alder Bank Substrate";
                var filter = bank.GetComponentInChildren<MeshFilter>();
                filter.gameObject.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                PrefabUtility.InstantiatePrefab(prefab, station.transform);
                var camera = new GameObject("Black Alder Reference Camera").AddComponent<Camera>();
                SceneManager.MoveGameObjectToScene(camera.gameObject, scene);
                camera.transform.SetParent(station.transform, false);
                camera.nearClipPlane = 0.015f;
                camera.farClipPlane = 450;
                camera.enabled = false;
                var hd = camera.gameObject.AddComponent<HDAdditionalCameraData>();
                hd.antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
                station.AddComponent<BlackAlderLaboratory>();
                PlaceLitter(station.transform);
            }
            var entry = station.GetComponent<BlackAlderLaboratory>();
            entry.Configure(station.GetComponentInChildren<BlackAlderEnvironment>(), lighting, sun, volume,
                station.GetComponentInChildren<Camera>(), explorer.transform, station.GetComponentInChildren<MeshCollider>());
            EditorUtility.SetDirty(entry);
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException($"Could not save {LaboratoryScene}.");
        }

        private static void PlaceLitter(Transform station)
        {
            var tree = station.GetComponentInChildren<BlackAlderEnvironment>().gameObject;
            Vector3 right = Find(tree, "Axis_Right").position - tree.transform.position;
            Vector3 front = Find(tree, "Axis_Front").position - tree.transform.position;
            var ground = station.GetComponentInChildren<MeshCollider>();
            var rng = new System.Random(506291);
            Physics.SyncTransforms();
            for (int i = 0; i < 26; i++)
            {
                string id = i % 3 == 0 ? "Alder_Organ_Fallen" : "Alder_LitterLeaf";
                float x = (float)rng.NextDouble() * 1.17f + 0.08f;
                float y = (float)rng.NextDouble() * 0.83f + 0.31f;
                Vector3 location = station.position + right.normalized * x + front.normalized * y;
                if (!ground.Raycast(new Ray(location + Vector3.up * 2, Vector3.down), out RaycastHit hit, 3f))
                    continue;
                var part = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>($"{AssetRoot}/Prefabs/{id}.prefab"), station);
                var rotation = Quaternion.FromToRotation(Vector3.up, hit.normal) * Quaternion.Euler(0, i * 137.508f, 0);
                part.transform.SetPositionAndRotation(hit.point + hit.normal * 0.0016f, rotation);
                PrefabUtility.RecordPrefabInstancePropertyModifications(part.transform);
            }
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Black Alder")]
        public static void Validate()
        {
            Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            try
            {
                var instance = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(Prefab), scene);
                if (instance.transform.position != Vector3.zero || instance.transform.localScale != Vector3.one)
                    throw new InvalidOperationException("The alder pivot must be the origin at unit scale.");
                Physics.SyncTransforms();
                var solids = instance.GetComponentsInChildren<CapsuleCollider>();
                var stem = solids.Single(c => c.name == "COL_Stem2");
                var root = solids.Single(c => c.name == "COL_Creek");
                if (solids.Length != 7 || !stem.Raycast(new Ray(new Vector3(2, 1.65f, 0), Vector3.left), out _, 3f)
                    || !root.Raycast(new Ray(root.transform.position + Vector3.up * 0.55f, Vector3.down), out _, 1f))
                    throw new InvalidOperationException("The standalone alder failed its compound collider check.");
                LOD[] levels = instance.GetComponent<LODGroup>().GetLODs();
                long meshMemory = 0;
                for (int i = 0; i < levels.Length; i++)
                {
                    var lod = levels[i];
                    if (lod.renderers.Length == 0 || lod.renderers.Any(r => r.sharedMaterials.Any(m => m == null || m.shader.name != "HDRP/Lit")))
                        throw new InvalidOperationException($"LOD {i} is missing HDRP/Lit materials or renderers.");
                    long triangles = 0, summerTriangles = 0, vertices = 0;
                    foreach (Renderer renderer in lod.renderers)
                    {
                        bool weighted = renderer is SkinnedMeshRenderer;
                        Mesh mesh = renderer is SkinnedMeshRenderer skin ? skin.sharedMesh : renderer.GetComponent<MeshFilter>().sharedMesh;
                        if (!mesh.HasVertexAttribute(VertexAttribute.TexCoord0) || !mesh.HasVertexAttribute(VertexAttribute.TexCoord1)
                            || !mesh.HasVertexAttribute(VertexAttribute.Normal) || !mesh.HasVertexAttribute(VertexAttribute.Tangent)
                            || weighted && (mesh.bindposeCount == 0 || !mesh.HasVertexAttribute(VertexAttribute.Color)))
                            throw new InvalidOperationException($"Missing UVs, orientation, color or binding in {renderer.name}.");
                        for (int part = 0; part < mesh.subMeshCount; part++)
                        {
                            long faces = mesh.GetIndexCount(part) / 3;
                            triangles += faces;
                            if (renderer.enabled)
                                summerTriangles += faces;
                        }
                        meshMemory += Profiler.GetRuntimeMemorySizeLong(mesh);
                        vertices += mesh.vertexCount;
                    }
                    Debug.Log($"Black Alder imported LOD{i}: {summerTriangles} summer triangles, {triangles} including seasonal organs, {vertices} vertices, {lod.renderers.Length} renderers, threshold {lod.screenRelativeTransitionHeight}.");
                }
                var maps = AssetDatabase.FindAssets("t:Texture2D", new[] { AssetRoot + "/Textures" })
                    .Select(guid => Load<Texture2D>(AssetDatabase.GUIDToAssetPath(guid))).ToArray();
                Debug.Log($"Black Alder standalone test passed: {solids.Length} capsules, {meshMemory} mesh bytes, {maps.Length} textures, {maps.Sum(Profiler.GetRuntimeMemorySizeLong)} texture bytes.");
            }
            finally
            {
                EditorSceneManager.CloseScene(scene, true);
            }
        }
    }
}
