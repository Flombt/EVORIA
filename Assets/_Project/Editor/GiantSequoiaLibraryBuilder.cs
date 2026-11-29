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
    internal static class GiantSequoiaLibraryBuilder
    {
        internal const string Id = "TREE_GIANT_SEQUOIA_HERO_01";
        internal const string Folder = "Assets/_Project/Environment/Trees/Cupressaceae/Sequoiadendron/giganteum";
        private const string MainModel = Folder + "/" + Id + ".fbx";
        private const string OrganModel = Folder + "/SEQUOIADENDRON_GIGANTEUM_PARTS.fbx";
        private const string Prefab = Folder + "/" + Id + ".prefab";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";

        [MenuItem("Evoria/Tree Laboratory/Import Giant Sequoia")]
        public static void Import()
        {
            ConfigureModel(MainModel, skinned: true);
            ConfigureModel(OrganModel, skinned: false);
            ConfigureTextures();
            var diffusion = ConfigureDiffusion();
            var materials = MaterialLibrary(diffusion);
            var sheet = BuildPrefabs(Asset<GameObject>(MainModel), Asset<GameObject>(OrganModel), materials);
            AssetDatabase.SaveAssets();
            Validate();
            Integrate(sheet);
        }

        private static void ConfigureModel(string path, bool skinned)
        {
            var settings = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new FileNotFoundException(path);
            settings.globalScale = 1f;
            settings.useFileScale = true;
            settings.bakeAxisConversion = true;
            settings.preserveHierarchy = true;
            settings.animationType = skinned ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
            settings.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
            settings.optimizeGameObjects = false;
            settings.importAnimation = false;
            settings.importCameras = false;
            settings.importLights = false;
            settings.importBlendShapes = false;
            settings.importNormals = ModelImporterNormals.Import;
            settings.importTangents = ModelImporterTangents.CalculateMikk;
            settings.meshCompression = ModelImporterMeshCompression.Off;
            settings.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            settings.SaveAndReimport();
        }

        private static void ConfigureTextures()
        {
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Folder + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool coverage = name == "T_Sequoia_Spray_BaseColor";
                bool packed = name.EndsWith("_Mask", StringComparison.Ordinal) || name.EndsWith("_Detail", StringComparison.Ordinal);
                bool atlas = name.StartsWith("T_Sequoia_Spray", StringComparison.Ordinal) ||
                    name.StartsWith("T_Sequoia_Awl", StringComparison.Ordinal) || name.StartsWith("T_Sequoia_Cone", StringComparison.Ordinal);
                importer.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = color;
                importer.alphaSource = packed || coverage ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                importer.alphaIsTransparency = coverage;
                importer.mipmapEnabled = true;
                importer.mipMapsPreserveCoverage = coverage;
                importer.alphaTestReferenceValue = 0.36f;
                importer.wrapMode = atlas ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.filterMode = FilterMode.Trilinear;
                importer.anisoLevel = 8;
                importer.maxTextureSize = 2048;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                importer.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings ConfigureDiffusion()
        {
            const string path = Folder + "/DP_SequoiaAwl.asset";
            var diffusion = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (diffusion == null)
            {
                diffusion = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(diffusion, path);
            }

            diffusion.scatteringDistance = new Color(0.13f, 0.24f, 0.075f);
            diffusion.transmissionTint = new Color(0.64f, 0.78f, 0.37f);
            EditorUtility.SetDirty(diffusion);
            var settings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            var profile = settings?.volumeProfile ?? throw new InvalidOperationException("HDRP default volume profile is missing.");
            if (!profile.TryGet(out DiffusionProfileList list))
            {
                list = profile.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, profile);
                EditorUtility.SetDirty(profile);
            }

            var active = (list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>()).Where(p => p != null).ToList();
            if (active.Contains(diffusion))
                return diffusion;
            if (active.Count >= 15)
                throw new InvalidOperationException("The HDRP default diffusion list has reached its fifteen-profile capacity.");
            active.Add(diffusion);
            list.diffusionProfiles.Override(active.ToArray());
            EditorUtility.SetDirty(list);
            return diffusion;
        }

        private static Dictionary<string, Material> MaterialLibrary(DiffusionProfileSettings diffusion)
        {
            DirectoryAsset("Materials");
            Shader shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit unavailable.");
            var materials = new Dictionary<string, Material>();
            foreach (string label in new[] { "Bark", "Wood", "Awl", "Spray", "Cone", "Moss", "Lichen", "Snow" })
            {
                string path = $"{Folder}/Materials/M_Sequoia_{label}.mat";
                var material = AssetDatabase.LoadAssetAtPath<Material>(path);
                if (material == null)
                {
                    material = new Material(shader);
                    AssetDatabase.CreateAsset(material, path);
                }

                bool leaf = label is "Spray" or "Awl";
                bool twoSided = label is "Spray" or "Moss" or "Lichen" or "Cone";
                Texture2D Map(string channel) => Asset<Texture2D>($"{Folder}/Textures/T_Sequoia_{label}_{channel}.png");
                Color baseColor = label switch
                {
                    "Moss" => new Color(0.083f, 0.109f, 0.035f),
                    "Lichen" => new Color(0.148f, 0.163f, 0.114f),
                    "Snow" => new Color(0.76f, 0.79f, 0.79f),
                    _ => Color.white,
                };
                material.SetColor("_BaseColor", baseColor);
                material.SetFloat("_Metallic", 0);
                material.SetFloat("_Smoothness", label == "Snow" ? 0.30f : 0.19f);
                material.SetFloat("_DoubleSidedEnable", twoSided ? 1 : 0);
                material.SetFloat("_DoubleSidedNormalMode", 1);
                material.SetFloat("_AlphaCutoffEnable", label == "Spray" ? 1 : 0);
                material.SetFloat("_AlphaCutoff", 0.36f);
                material.SetFloat("_UseShadowThreshold", 0);
                material.SetFloat("_EnableGeometricSpecularAA", 1);
                material.SetFloat("_NormalScale", label == "Bark" ? 0.92f : 0.58f);
                if (label is "Bark" or "Wood" or "Awl" or "Spray" or "Cone")
                {
                    material.SetTexture("_BaseColorMap", Map("BaseColor"));
                    material.SetTexture("_NormalMap", Map("Normal"));
                    material.SetTexture("_MaskMap", Map("Mask"));
                }
                if (label == "Bark")
                {
                    material.SetTexture("_CoatMaskMap", Map("Coat"));
                    material.SetFloat("_CoatMask", 0);
                    material.SetTexture("_DetailMap", Map("Detail"));
                    material.SetTextureScale("_DetailMap", new Vector2(4f, 4f));
                    material.SetFloat("_DetailAlbedoScale", 0.23f);
                    material.SetFloat("_DetailNormalScale", 0.6f);
                    material.SetFloat("_DetailSmoothnessScale", 0.22f);
                }
                if (leaf)
                {
                    material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    material.SetTexture("_ThicknessMap", Map("Thickness"));
                    material.SetVector("_ThicknessRemap", new Vector4(0.28f, 0.88f, 0, 0));
                    HDMaterial.SetDiffusionProfile(material, diffusion);
                }

                material.doubleSidedGI = twoSided;
                material.enableInstancing = true;
                HDMaterial.ValidateMaterial(material);
                EditorUtility.SetDirty(material);
                materials.Add("Sequoia_" + label, material);
            }
            return materials;
        }

        private static GameObject BuildPrefabs(GameObject model, GameObject organs, Dictionary<string, Material> materials)
        {
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                GameObject root = NewRoot(Id, scene);
                var imported = (GameObject)PrefabUtility.InstantiatePrefab(model, scene);
                PrefabUtility.UnpackPrefabInstance(imported, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                imported.name = "Sequoia Rig and Geometry";
                imported.transform.SetParent(root.transform, false);
                foreach (var previous in imported.GetComponentsInChildren<LODGroup>(true))
                    Object.DestroyImmediate(previous);
                foreach (var animator in imported.GetComponentsInChildren<Animator>(true))
                    Object.DestroyImmediate(animator);
                GameObject scaleGauge = Node(imported, "ScaleGauge_1m_ReviewOnly").gameObject;
                Mesh gaugeMesh = scaleGauge.GetComponent<MeshFilter>().sharedMesh;
                if (Vector3.Distance(gaugeMesh.bounds.size, Vector3.one) > 0.006f)
                    throw new InvalidOperationException("The imported scale gauge is not a one-metre cube.");
                Object.DestroyImmediate(scaleGauge);
                foreach (MeshFilter filter in imported.GetComponentsInChildren<MeshFilter>(true)
                             .Where(f => f.name.StartsWith("COL_", StringComparison.Ordinal)))
                {
                    filter.gameObject.AddComponent<MeshCollider>().sharedMesh = filter.sharedMesh;
                    Object.DestroyImmediate(filter.GetComponent<MeshRenderer>());
                    Object.DestroyImmediate(filter);
                }

                Renderer[] renderers = imported.GetComponentsInChildren<Renderer>(true);
                foreach (Renderer renderer in renderers)
                {
                    ReplaceMaterials(renderer, materials);
                    renderer.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    if (renderer is SkinnedMeshRenderer skin)
                    {
                        Bounds bounds = skin.localBounds;
                        bounds.Expand(1.25f);
                        skin.localBounds = bounds;
                        skin.skinnedMotionVectors = true;
                        skin.quality = SkinQuality.Bone4;
                    }
                }

                float[] thresholds = { 0.63f, 0.31f, 0.020f };
                var levels = thresholds.Select((threshold, index) => new LOD(threshold,
                    renderers.Where(renderer => renderer.name.StartsWith($"Sequoia_LOD{index}_", StringComparison.Ordinal)).ToArray())
                    { fadeTransitionWidth = 0.12f }).ToArray();
                SetLods(root.AddComponent<LODGroup>(), levels);

                GameObject habitat = NewRoot("Optional Floor Habitats", scene);
                habitat.transform.SetParent(root.transform, false);
                var habitatRenderers = renderers.Where(r => r.name.StartsWith("Sequoia_Habitat_", StringComparison.Ordinal)).ToArray();
                foreach (Renderer renderer in habitatRenderers)
                    renderer.transform.SetParent(habitat.transform, true);
                if (habitatRenderers.Length > 0)
                    SetLods(habitat.AddComponent<LODGroup>(), new[] { new LOD(0.14f, habitatRenderers) { fadeTransitionWidth = 0.18f } });

                var joints = imported.GetComponentsInChildren<Transform>(true).Where(axis => Tier(axis.name) >= 0)
                    .Select((axis, index) => new SequoiaEnvironment.WindJoint
                    {
                        axis = axis, rest = axis.localRotation, tier = Tier(axis.name),
                        phase = index * 2.3999632f % (2 * Mathf.PI),
                    }).ToArray();
                var bark = renderers.Where(r => r.sharedMaterial == materials["Sequoia_Bark"]).ToArray();
                var leaves = renderers.Where(r => r.sharedMaterial == materials["Sequoia_Spray"] || r.sharedMaterial == materials["Sequoia_Awl"]).ToArray();
                var snow = renderers.Where(r => r.name.EndsWith("_Snow", StringComparison.Ordinal)).ToArray();
                foreach (var layer in snow)
                    layer.forceRenderingOff = true;
                root.AddComponent<SequoiaEnvironment>().Configure(joints, bark, leaves, snow);
                GameObject prefab = PrefabUtility.SaveAsPrefabAsset(root, Prefab) ?? throw new IOException(Prefab);

                DirectoryAsset("Parts");
                foreach (MeshFilter part in organs.GetComponentsInChildren<MeshFilter>(true))
                {
                    string name = part.name;
                    GameObject partRoot = NewRoot(name, scene);
                    partRoot.AddComponent<MeshFilter>().sharedMesh = part.sharedMesh;
                    var renderer = partRoot.AddComponent<MeshRenderer>();
                    renderer.sharedMaterials = part.GetComponent<MeshRenderer>().sharedMaterials;
                    ReplaceMaterials(renderer, materials);
                    string path = $"{Folder}/Parts/{name}.prefab";
                    if (PrefabUtility.SaveAsPrefabAsset(partRoot, path) == null)
                        throw new IOException(path);
                }
                return prefab;
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static int Tier(string name) => name == "Wind_Stem" ? 0 :
            name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 1 :
            name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 2 :
            name.StartsWith("Wind_Leaf_", StringComparison.Ordinal) ? 3 : -1;

        private static void ReplaceMaterials(Renderer renderer, Dictionary<string, Material> replacements)
        {
            Material[] list = renderer.sharedMaterials;
            for (int slot = 0; slot < list.Length; slot++)
            {
                Material authored = list[slot];
                if (authored == null || !replacements.TryGetValue(authored.name, out Material replacement))
                    throw new InvalidOperationException($"Unmapped material {authored?.name} on {renderer.name}.");
                list[slot] = replacement;
            }
            renderer.sharedMaterials = list;
        }

        private static void SetLods(LODGroup group, LOD[] levels)
        {
            if (levels.Any(level => level.renderers.Length == 0))
                throw new InvalidOperationException($"Missing renderers on {group.name}.");
            group.fadeMode = LODFadeMode.CrossFade;
            group.animateCrossFading = false;
            group.SetLODs(levels);
            group.RecalculateBounds();
        }

        private static void Integrate(GameObject prefab)
        {
            Scene scene = SceneManager.GetSceneByPath(Laboratory);
            if (scene.IsValid() && scene.isDirty)
                throw new InvalidOperationException("Save the open Tree Laboratory before importing the giant sequoia.");
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(Laboratory, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            GameObject[] roots = scene.GetRootGameObjects();
            var oak = roots.Single(root => root.name == "TREE_OAK_HERO_01");
            var terrain = roots.SelectMany(root => root.GetComponentsInChildren<MeshCollider>()).Single(c => c.name == "TreeLaboratory_Ground");
            var light = roots.Select(root => root.GetComponent<TreeLaboratoryLighting>()).Single(c => c != null);
            var player = roots.SelectMany(root => root.GetComponentsInChildren<Camera>()).Single(c => c.enabled);
            var sequoia = roots.SingleOrDefault(root => root.name == Id);
            if (sequoia == null)
            {
                Vector3 right = (Node(oak, "Axis_Right").position - oak.transform.position).normalized;
                Vector3 front = (Node(oak, "Axis_Front").position - oak.transform.position).normalized;
                Vector3 station = oak.transform.position + right * 99f + front * 47f;
                Physics.SyncTransforms();
                if (!terrain.Raycast(new Ray(station + 20f * Vector3.up, Vector3.down), out RaycastHit hit, 45))
                    throw new InvalidOperationException("The sequoia station lies outside the laboratory terrain.");
                sequoia = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                sequoia.transform.position = hit.point;
                PrefabUtility.RecordPrefabInstancePropertyModifications(sequoia.transform);
            }

            GameObject diagnostics = roots.SingleOrDefault(root => root.name == "Giant Sequoia Diagnostics");
            if (diagnostics == null)
            {
                diagnostics = NewRoot("Giant Sequoia Diagnostics", scene);
                var cameraNode = NewRoot("Sequoia Reference Camera", scene);
                cameraNode.transform.SetParent(diagnostics.transform, false);
                var camera = cameraNode.AddComponent<Camera>();
                camera.nearClipPlane = 0.018f;
                camera.farClipPlane = 680f;
                camera.allowDynamicResolution = false;
                camera.enabled = false;
                cameraNode.AddComponent<HDAdditionalCameraData>().antialiasing = HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing;
                diagnostics.AddComponent<SequoiaLaboratoryRun>();
            }
            diagnostics.GetComponent<SequoiaLaboratoryRun>().Configure(
                diagnostics.GetComponentInChildren<Camera>(true), player, terrain, light, sequoia,
                Node(sequoia, "Axis_Right"), Node(sequoia, "Axis_Front"), Node(sequoia, "Anchor_Root_SouthFan"));
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException(Laboratory);
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Giant Sequoia Import")]
        public static void Validate()
        {
            GameObject prefab = Asset<GameObject>(Prefab);
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var isolated = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                if (isolated.transform.position != Vector3.zero || isolated.transform.localScale != Vector3.one)
                    throw new InvalidOperationException("The tree's ground pivot and metre scale are invalid.");
                float unit = Vector3.Distance(Node(isolated, "UnitReference_1m").position, isolated.transform.position);
                if (Mathf.Abs(unit - 1f) > 0.005f)
                    throw new InvalidOperationException($"The FBX metre marker measures {unit:F4} m.");
                var colliders = isolated.GetComponentsInChildren<MeshCollider>(true);
                if (colliders.Length < 6 || colliders.Any(c => c.sharedMesh == null))
                    throw new InvalidOperationException("The ground-contact collider compound is incomplete.");

                var details = new StringBuilder();
                var textures = new HashSet<Texture>();
                var lod = isolated.GetComponent<LODGroup>();
                LOD[] levels = lod.GetLODs();
                if (levels.Length != 3)
                    throw new InvalidOperationException("Expected three linked LOD levels.");
                for (int level = 0; level < levels.Length; level++)
                {
                    long triangles = 0;
                    long vertices = 0;
                    long largestBuffer = 0;
                    int materials = 0;
                    Bounds bounds = default;
                    foreach (Renderer renderer in levels[level].renderers)
                    {
                        if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length == 0)
                            throw new InvalidOperationException("Missing armature on " + renderer.name);
                        Mesh mesh = skin.sharedMesh;
                        foreach (VertexAttribute required in new[] { VertexAttribute.Color, VertexAttribute.TexCoord0, VertexAttribute.TexCoord1,
                                                                     VertexAttribute.Normal, VertexAttribute.Tangent })
                            if (!mesh.HasVertexAttribute(required))
                                throw new InvalidOperationException($"Missing {required} on {renderer.name}.");
                        if (!renderer.name.EndsWith("_Snow", StringComparison.Ordinal))
                        {
                            if (bounds.size == Vector3.zero)
                                bounds = skin.bounds;
                            else
                                bounds.Encapsulate(skin.bounds);
                        }
                        triangles += Enumerable.Range(0, mesh.subMeshCount).Sum(i => (long)mesh.GetIndexCount(i) / 3);
                        vertices += mesh.vertexCount;
                        for (int stream = 0; stream < mesh.vertexBufferCount; stream++)
                            largestBuffer = Math.Max(largestBuffer, (long)mesh.GetVertexBufferStride(stream) * mesh.vertexCount);
                        foreach (Material material in renderer.sharedMaterials)
                        {
                            if (material == null || material.shader.name != "HDRP/Lit")
                                throw new InvalidOperationException("A renderer has no validated HDRP material: " + renderer.name);
                            materials++;
                            foreach (string field in material.GetTexturePropertyNames())
                            {
                                Texture texture = material.GetTexture(field);
                                if (texture != null && AssetDatabase.GetAssetPath(texture).StartsWith(Folder, StringComparison.Ordinal))
                                    textures.Add(texture);
                            }
                        }
                    }
                    details.AppendLine(FormattableString.Invariant(
                        $"LOD{level}: {triangles} triangles, {vertices} vertices, {levels[level].renderers.Length} renderers, {materials} slots, screen={levels[level].screenRelativeTransitionHeight:F3}, vertex_buffer={largestBuffer} B, bounds={bounds.size.ToString("F3")}"));
                }
                details.AppendLine(FormattableString.Invariant(
                    $"Marker={unit:F3} m; colliders={colliders.Length}; LOD bounds={lod.size:F3} m; textures={textures.Count}; texture_memory={textures.Sum(Profiler.GetRuntimeMemorySizeLong)} B"));
                string[] args = System.Environment.GetCommandLineArgs();
                int indexArg = Array.IndexOf(args, "-sequoia-import-audit");
                if (indexArg >= 0 && indexArg + 1 < args.Length)
                    File.WriteAllText(args[indexArg + 1], details.ToString());
                Debug.Log("Giant sequoia prefab successfully instantiated in a fresh scene.\n" + details);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static Transform Node(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private static T Asset<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static GameObject NewRoot(string name, Scene scene)
        {
            var result = new GameObject(name);
            SceneManager.MoveGameObjectToScene(result, scene);
            return result;
        }

        private static void DirectoryAsset(string name)
        {
            if (!AssetDatabase.IsValidFolder(Folder + "/" + name))
                AssetDatabase.CreateFolder(Folder, name);
        }
    }
}
