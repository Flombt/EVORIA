using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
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
    internal static class SilverFirLibraryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Trees/Pinaceae/Abies/alba";
        private const string Id = "TREE_SILVER_FIR_HERO_01";
        private const string ModelPath = Root + "/" + Id + ".fbx";
        private const string PrefabPath = Root + "/" + Id + ".prefab";
        private const string LitterPath = Root + "/Fir_NeedleLitter";
        private const string ScenePath = "Assets/_Project/Scenes/TreeLaboratory.unity";
        private const float AlphaCutoff = .36f;
        private static readonly string[] SurfaceLabels =
        {
            "Bark", "YoungBark", "EndGrain", "Needles", "Sprays", "ConeGreen", "ConeRipe", "Lichen", "Moss", "Snow", "NeedleLitter"
        };

        [MenuItem("Evoria/Tree Laboratory/Import European Silver Fir")]
        public static void Import()
        {
            ConfigureModel(ModelPath, true);
            ConfigureModel(LitterPath + ".fbx", false);
            ConfigureTextures();
            DiffusionProfileSettings diffusion = ConfigureDiffusionProfile();
            if (!AssetDatabase.IsValidFolder(Root + "/Materials"))
                AssetDatabase.CreateFolder(Root, "Materials");
            var materials = SurfaceLabels.ToDictionary(label => label, label => ConfigureMaterial(label, diffusion));
            GameObject tree = CreatePrefab(Load<GameObject>(ModelPath), materials, PrefabPath, true);
            GameObject litter = CreatePrefab(Load<GameObject>(LitterPath + ".fbx"), materials, LitterPath + ".prefab", false);
            AssetDatabase.SaveAssets();
            Validate();
            PlaceInLaboratory(tree, litter);
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).First(t => t.name == name);

        private static void ConfigureModel(string path, bool rigged)
        {
            var importer = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new FileNotFoundException(path);
            importer.globalScale = 1;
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
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            importer.meshCompression = ModelImporterMeshCompression.Off;
            importer.isReadable = false;
            importer.SaveAndReimport();
        }

        private static void ConfigureTextures()
        {
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var texture = (TextureImporter)AssetImporter.GetAtPath(path);
                bool baseColor = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool coverage = name == "T_Fir_Sprays_BaseColor";
                bool packed = name.EndsWith("_Mask", StringComparison.Ordinal);
                texture.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                texture.sRGBTexture = baseColor;
                texture.alphaSource = coverage || packed ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                texture.alphaIsTransparency = coverage;
                texture.mipmapEnabled = true;
                texture.mipMapsPreserveCoverage = coverage;
                texture.alphaTestReferenceValue = AlphaCutoff;
                texture.wrapMode = name.StartsWith("T_Fir_Sprays_", StringComparison.Ordinal)
                    || name.StartsWith("T_Fir_Needles_", StringComparison.Ordinal) ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                texture.npotScale = TextureImporterNPOTScale.None;
                texture.anisoLevel = 8;
                texture.filterMode = FilterMode.Trilinear;
                texture.maxTextureSize = 2048;
                texture.textureCompression = TextureImporterCompression.CompressedHQ;
                texture.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings ConfigureDiffusionProfile()
        {
            const string path = Root + "/DP_FirNeedles.asset";
            var diffusion = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (diffusion == null)
            {
                diffusion = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(diffusion, path);
            }
            diffusion.scatteringDistance = new Color(.31f, .48f, .18f);
            diffusion.transmissionTint = new Color(.54f, .65f, .34f);
            EditorUtility.SetDirty(diffusion);

            var profile = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>()?.volumeProfile;
            if (profile == null || !profile.TryGet(out DiffusionProfileList list))
                throw new InvalidOperationException("The HDRP default Volume must contain a Diffusion Profile List.");
            var entries = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (!entries.Contains(diffusion))
            {
                if (entries.Count(entry => entry != null) >= 15)
                    throw new InvalidOperationException("The HDRP default Diffusion Profile List is full.");
                list.diffusionProfiles.Override(entries.Where(entry => entry != null).Append(diffusion).ToArray());
                EditorUtility.SetDirty(list);
            }
            AssetDatabase.SaveAssets();
            return diffusion;
        }

        private static Material ConfigureMaterial(string label, DiffusionProfileSettings diffusion)
        {
            string path = $"{Root}/Materials/M_Fir_{label}.mat";
            var asset = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (asset == null)
            {
                asset = new Material(Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable."));
                AssetDatabase.CreateAsset(asset, path);
            }
            Texture2D Map(string channel) => Load<Texture2D>($"{Root}/Textures/T_Fir_{label}_{channel}.png");
            bool leaf = label is "Needles" or "Sprays";
            bool twoSided = label is "ConeGreen" or "ConeRipe" or "Lichen" or "NeedleLitter";
            asset.SetColor("_BaseColor", label == "Snow" ? new Color(.84f, .88f, .92f) : Color.white);
            if (label != "Snow")
            {
                asset.SetTexture("_BaseColorMap", Map("BaseColor"));
                asset.SetTexture("_NormalMap", Map("Normal"));
                asset.SetTexture("_MaskMap", Map("Mask"));
            }
            asset.SetFloat("_NormalScale", label == "Bark" ? .76f : leaf ? .37f : .60f);
            asset.SetFloat("_Metallic", 0);
            asset.SetFloat("_Smoothness", .29f);
            asset.SetFloat("_DoubleSidedEnable", twoSided ? 1 : 0);
            asset.SetFloat("_DoubleSidedNormalMode", 1);
            asset.SetFloat("_AlphaCutoffEnable", label == "Sprays" ? 1 : 0);
            asset.SetFloat("_AlphaCutoff", AlphaCutoff);
            asset.SetFloat("_UseShadowThreshold", 0);
            asset.SetFloat("_EnableGeometricSpecularAA", 1);
            if (leaf)
            {
                asset.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                asset.SetTexture("_ThicknessMap", Map("Thickness"));
                asset.SetVector("_ThicknessRemap", new Vector4(.16f, .77f, 0, 0));
                HDMaterial.SetDiffusionProfile(asset, diffusion);
            }
            asset.doubleSidedGI = twoSided;
            asset.enableInstancing = true;
            HDMaterial.ValidateMaterial(asset);
            EditorUtility.SetDirty(asset);
            return asset;
        }

        private static GameObject CreatePrefab(GameObject model, IReadOnlyDictionary<string, Material> materials,
            string path, bool tree)
        {
            Scene preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject(Path.GetFileNameWithoutExtension(path));
                SceneManager.MoveGameObjectToScene(root, preview);
                var child = (GameObject)PrefabUtility.InstantiatePrefab(model, preview);
                PrefabUtility.UnpackPrefabInstance(child, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                child.transform.SetParent(root.transform, false);
                child.name = tree ? "Geometry and Wind Hierarchy" : "Litter Geometry";
                if (tree)
                {
                    Object.DestroyImmediate(Find(child, "UnitReference_1m").gameObject);
                    Object.DestroyImmediate(Find(child, "Axis_Front").gameObject);
                    Object.DestroyImmediate(Find(child, "Axis_Right").gameObject);
                    foreach (var group in child.GetComponentsInChildren<LODGroup>(true))
                        Object.DestroyImmediate(group);
                    foreach (var animator in child.GetComponentsInChildren<Animator>(true))
                        Object.DestroyImmediate(animator);
                    var collisions = Group(root.transform, "Colliders");
                    foreach (var filter in child.GetComponentsInChildren<MeshFilter>(true).Where(x => x.name.StartsWith("COL_", StringComparison.Ordinal)))
                    {
                        filter.transform.SetParent(collisions, true);
                        filter.gameObject.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                        Object.DestroyImmediate(filter.GetComponent<MeshRenderer>());
                        Object.DestroyImmediate(filter);
                    }
                }

                Renderer[] renderers = child.GetComponentsInChildren<Renderer>(true);
                foreach (var renderer in renderers)
                {
                    renderer.sharedMaterials = renderer.sharedMaterials.Select(slot =>
                        materials.TryGetValue(slot.name, out var mapped) ? mapped
                            : throw new InvalidOperationException($"Unknown FBX material {slot.name} on {renderer.name}.")).ToArray();
                    if (renderer is SkinnedMeshRenderer skin)
                    {
                        Bounds bounds = skin.localBounds;
                        bounds.Expand(2.0f);
                        skin.localBounds = bounds;
                        skin.quality = SkinQuality.Bone4;
                        skin.skinnedMotionVectors = true;
                        skin.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    }
                }
                if (tree)
                    WireTree(root, child, renderers);
                return PrefabUtility.SaveAsPrefabAsset(root, path) ?? throw new IOException(path);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static void WireTree(GameObject root, GameObject child, Renderer[] renderers)
        {
            float[] screenHeights = { .70f, .245f, .019f };
            ConfigureLods(root.AddComponent<LODGroup>(), screenHeights.Select((height, lod) =>
                new LOD(height, renderers.Where(r => r.name.EndsWith("_L" + lod, StringComparison.Ordinal)).ToArray())
                { fadeTransitionWidth = .12f }).ToArray());

            var habitat = Group(root.transform, "Optional Basal Habitats");
            var epiphytes = renderers.Where(r => r.name is "Fir_Lichen" or "Fir_Moss").ToArray();
            foreach (var renderer in epiphytes)
                renderer.transform.SetParent(habitat, true);
            ConfigureLods(habitat.gameObject.AddComponent<LODGroup>(), new[] { new LOD(.15f, epiphytes) { fadeTransitionWidth = .14f } });
            Transform[] transforms = child.GetComponentsInChildren<Transform>(true);
            foreach (var name in new[] { "Anchor_Perch", "Anchor_Fork" })
            {
                var anchor = Find(child, name);
                anchor.SetParent(Find(child, "Wind_Bough_005"), true);
            }
            var joints = transforms.Where(t => Tier(t.name) >= 0).Select((axis, index) => new SilverFirEnvironment.Joint
            {
                axis = axis, rest = axis.localRotation, tier = Tier(axis.name), phase = index * 2.3999632f % (2 * Mathf.PI)
            }).ToArray();
            var groups = Enum.GetValues(typeof(SilverFirSeason)).Cast<SilverFirSeason>().Select(season =>
                new SilverFirEnvironment.SeasonGroup
                {
                    season = season,
                    meshes = renderers.Where(r => r.name.StartsWith($"Season_{season}_", StringComparison.Ordinal))
                        .Select(r => r.gameObject).ToArray()
                }).ToArray();
            root.AddComponent<SilverFirEnvironment>().Configure(joints, groups,
                renderers.Where(r => r.name.StartsWith("Fir_Core", StringComparison.Ordinal)
                    || r.name.StartsWith("Fir_Boughs", StringComparison.Ordinal)).ToArray(),
                renderers.Where(IsFoliage).ToArray());
        }

        private static int Tier(string name) => name.StartsWith("Wind_Stem_", StringComparison.Ordinal) ? name[^1] - '0'
            : name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 3
            : name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 4
            : -1;

        private static bool IsFoliage(Renderer r) => r.name.StartsWith("Fir_Needles", StringComparison.Ordinal)
            || r.name.StartsWith("Fir_Sprays", StringComparison.Ordinal);

        private static Transform Group(Transform parent, string name)
        {
            var group = new GameObject(name);
            SceneManager.MoveGameObjectToScene(group, parent.gameObject.scene);
            group.transform.SetParent(parent, false);
            return group.transform;
        }

        private static void ConfigureLods(LODGroup group, LOD[] lods)
        {
            if (lods.Any(lod => lod.renderers.Length == 0))
                throw new InvalidOperationException($"Unassigned renderers on {group.name}.");
            group.fadeMode = LODFadeMode.CrossFade;
            group.animateCrossFading = false;
            group.SetLODs(lods);
            group.RecalculateBounds();
        }

        private static void PlaceInLaboratory(GameObject prefab, GameObject litter)
        {
            Scene scene = EditorSceneManager.GetSceneByPath(ScenePath);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(ScenePath, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            var roots = scene.GetRootGameObjects();
            var oak = roots.Single(obj => obj.name == "TREE_OAK_HERO_01");
            var lighting = roots.Select(obj => obj.GetComponent<TreeLaboratoryLighting>()).Single(component => component != null);
            var ground = roots.SelectMany(obj => obj.GetComponentsInChildren<MeshCollider>())
                .Single(c => c.name == "TreeLaboratory_Ground");
            var diagnostic = roots.SelectMany(obj => obj.GetComponentsInChildren<Camera>()).Single(c => c.name == "Reference Camera");
            var exploration = roots.SelectMany(obj => obj.GetComponentsInChildren<Camera>()).Single(c => c.enabled);
            Vector3 right = (Find(oak, "Axis_Right").position - oak.transform.position).normalized;
            Vector3 front = (Find(oak, "Axis_Front").position - oak.transform.position).normalized;
            var fir = roots.SingleOrDefault(obj => obj.name == Id);
            if (fir == null)
            {
                Physics.SyncTransforms();
                Vector3 occupiedCenter = oak.transform.position;
                Vector3[] occupied = roots.Where(obj => obj.name.StartsWith("TREE_", StringComparison.Ordinal))
                    .Select(obj => obj.transform.position).ToArray();
                Vector3? plot = null;
                foreach (var (x, z) in new[] { (-25f, 3.1f), (-31f, -17f), (-23f, 24f), (25f, 25f), (0f, -32f), (-39f, 8f) })
                {
                    Vector3 point = occupiedCenter + x * right + z * front;
                    if (occupied.Any(p => (p - point).sqrMagnitude < 14 * 14))
                        continue;
                    if (!ground.Raycast(new Ray(point + 18 * Vector3.up, Vector3.down), out var hit, 36))
                        continue;
                    plot = hit.point;
                    break;
                }
                if (!plot.HasValue)
                    throw new InvalidOperationException("No open silver fir plot fits the laboratory floor.");
                fir = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                fir.transform.position = plot.Value;
                PrefabUtility.RecordPrefabInstancePropertyModifications(fir.transform);
            }
            var fallen = roots.SingleOrDefault(obj => obj.name == "Fir_NeedleLitter");
            if (fallen == null)
            {
                fallen = (GameObject)PrefabUtility.InstantiatePrefab(litter, scene);
                fallen.transform.position = fir.transform.position;
                PrefabUtility.RecordPrefabInstancePropertyModifications(fallen.transform);
            }
            var runner = roots.Select(obj => obj.GetComponent<SilverFirLaboratoryRun>()).FirstOrDefault(c => c != null);
            if (runner == null)
            {
                var host = new GameObject("Silver Fir Laboratory Diagnostics");
                SceneManager.MoveGameObjectToScene(host, scene);
                runner = host.AddComponent<SilverFirLaboratoryRun>();
            }
            runner.Configure(diagnostic, exploration, lighting, fir, ground, fallen, right, front);
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException(ScenePath);
        }

        public static void Validate()
        {
            var model = Load<GameObject>(ModelPath);
            var meter = Find(model, "UnitReference_1m").GetComponent<MeshRenderer>().bounds.size;
            Vector3 front = Find(model, "Axis_Front").position;
            if (Mathf.Abs(meter.y - 1) > .002f || Mathf.Abs(meter.x - .248f) > .002f
                || Mathf.Abs(meter.z - .170f) > .002f || Mathf.Abs(front.z + 1) > .002f)
                throw new InvalidOperationException($"The FBX scale or axes drifted, marker={meter}, front={front}.");
            var prefab = Load<GameObject>(PrefabPath);
            var group = prefab.GetComponent<LODGroup>();
            var lods = group.GetLODs();
            if (lods.Length != 3 || prefab.GetComponentsInChildren<MeshCollider>().Length != 7
                || prefab.GetComponent<SilverFirEnvironment>() == null || Find(prefab, "Anchor_Ground").position.sqrMagnitude > 1e-7)
                throw new InvalidOperationException("The autonomous tree prefab is incomplete.");
            var report = new StringBuilder().AppendLine($"Unity {Application.unityVersion}, meter {meter}, front {front}, LOD size {group.size:F3}");
            long runtimeMeshBytes = 0;
            for (int i = 0; i < lods.Length; i++)
            {
                long normal = 0;
                long seasonal = 0;
                var perLod = lods[i].renderers;
                foreach (var renderer in perLod)
                {
                    if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length == 0)
                        throw new InvalidOperationException($"Missing native skin on {renderer.name}");
                    var mesh = skin.sharedMesh;
                    foreach (VertexAttribute channel in new[] { VertexAttribute.Normal, VertexAttribute.Tangent, VertexAttribute.TexCoord0, VertexAttribute.Color })
                        if (!mesh.HasVertexAttribute(channel))
                            throw new InvalidOperationException($"Missing {channel} on {renderer.name}");
                    if (renderer.sharedMaterials.Any(mat => mat.shader.name != "HDRP/Lit"))
                        throw new InvalidOperationException($"Invalid HDRP material on {renderer.name}");
                    runtimeMeshBytes += Profiler.GetRuntimeMemorySizeLong(mesh);
                    long triangles = Enumerable.Range(0, mesh.subMeshCount).Sum(submesh => (long)mesh.GetIndexCount(submesh) / 3);
                    if (renderer.name.StartsWith("Season_", StringComparison.Ordinal) && !renderer.name.StartsWith("Season_Summer_", StringComparison.Ordinal))
                        seasonal += triangles;
                    else
                        normal += triangles;
                    report.AppendLine($"{renderer.name} {mesh.vertexCount} vertices, {triangles} triangles, {skin.bones.Length} bones");
                }
                report.AppendLine($"LOD{i} | {lods[i].screenRelativeTransitionHeight:F3} | {normal} summer triangles | {seasonal} inactive seasonal triangles");
            }
            var textures = AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }).Select(AssetDatabase.GUIDToAssetPath)
                .Select(Load<Texture2D>).ToArray();
            report.AppendLine($"{runtimeMeshBytes} mesh bytes, {textures.Length} textures, {textures.Sum(t => Profiler.GetRuntimeMemorySizeLong(t))} texture bytes");
            var result = report.ToString();
            Debug.Log(result);
            string audit = Argument("-silver-fir-audit");
            if (audit != null)
                File.WriteAllText(audit, result);
        }

        private static string Argument(string name)
        {
            var args = System.Environment.GetCommandLineArgs();
            int i = Array.IndexOf(args, name);
            return i >= 0 && i + 1 < args.Length ? args[i + 1] : null;
        }

        public static void BuildPlayer()
        {
            string path = Argument("-silver-fir-build") ?? throw new ArgumentException("Supply -silver-fir-build.");
            var result = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = new[] { ScenePath },
                locationPathName = path,
                target = BuildTarget.StandaloneWindows64,
                options = BuildOptions.Development
            });
            if (result.summary.result != BuildResult.Succeeded)
                throw new InvalidOperationException($"Silver fir laboratory build {result.summary.result}.");
        }
    }
}
