using System;
using System.IO;
using System.Linq;
using Evoria.Trees;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.Trees.Editor
{
    internal static class BeechLibraryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Trees/Fagaceae/Fagus/sylvatica";
        private const string Id = "TREE_BEECH_HERO_01";
        private const string SourceModel = Root + "/" + Id + ".fbx";
        private const string PartsModel = Root + "/FAGUS_SYLVATICA_BOTANICAL_PARTS.fbx";
        private const string PrefabPath = Root + "/" + Id + ".prefab";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";

        [MenuItem("Evoria/Tree Laboratory/Import European Beech")]
        public static void Import()
        {
            ConfigureImports();
            var diffusion = CreateDiffusionProfile();
            var prefab = BuildPrefab(Load<GameObject>(SourceModel), diffusion);
            ConfigureBotanicalParts();
            RegisterDiffusionProfile(diffusion);
            PlaceInLaboratory(prefab);
            AssetDatabase.SaveAssets();
            Validate();
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void ConfigureImports()
        {
            ConfigureModel(SourceModel, true);
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var texture = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool atlas = name.StartsWith("T_Beech_Leaf_", StringComparison.Ordinal);
                bool coverage = name == "T_Beech_Leaf_BaseColor";
                bool packed = name.EndsWith("_Mask", StringComparison.Ordinal) || name.EndsWith("_Detail", StringComparison.Ordinal);
                texture.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                texture.sRGBTexture = color;
                texture.alphaSource = coverage || packed ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                texture.alphaIsTransparency = coverage;
                texture.mipmapEnabled = true;
                texture.mipMapsPreserveCoverage = coverage;
                texture.alphaTestReferenceValue = 0.44f;
                texture.wrapMode = atlas ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                texture.anisoLevel = 8;
                texture.filterMode = FilterMode.Trilinear;
                texture.maxTextureSize = name == "T_Beech_Bark_BaseColor" ? 4096 : 2048;
                texture.textureCompression = TextureImporterCompression.CompressedHQ;
                texture.SaveAndReimport();
            }
        }

        private static ModelImporter ConfigureModel(string path, bool skinned)
        {
            var importer = (ModelImporter)AssetImporter.GetAtPath(path) ?? throw new FileNotFoundException(path);
            importer.globalScale = 1f;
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
            importer.SaveAndReimport();
            return importer;
        }

        private static void ConfigureBotanicalParts()
        {
            var importer = ConfigureModel(PartsModel, false);
            foreach (string label in new[] { "Bark", "Blade", "Bud", "Flower", "Cupule" })
            {
                var material = Load<Material>($"{Root}/Materials/M_Beech_{label}.mat");
                importer.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material), $"Beech_{label}"), material);
            }
            importer.SaveAndReimport();
        }

        private static DiffusionProfileSettings CreateDiffusionProfile()
        {
            const string path = Root + "/DP_BeechLeaf.asset";
            var profile = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (profile == null)
            {
                profile = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(profile, path);
            }
            profile.scatteringDistance = new Color(0.32f, 0.51f, 0.15f);
            profile.transmissionTint = new Color(0.63f, 0.78f, 0.26f);
            EditorUtility.SetDirty(profile);
            AssetDatabase.SaveAssets();
            return profile;
        }

        private static void RegisterDiffusionProfile(DiffusionProfileSettings diffusion)
        {
            var settings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            if (settings?.volumeProfile == null)
                throw new InvalidOperationException("The HDRP project has no default Volume Profile.");
            VolumeProfile global = settings.volumeProfile;
            if (!global.TryGet(out DiffusionProfileList list))
            {
                list = global.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, global);
                EditorUtility.SetDirty(global);
            }
            var entries = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (entries.Contains(diffusion))
                return;
            if (entries.Count(entry => entry != null) >= 15)
                throw new InvalidOperationException("The HDRP default Diffusion Profile List is full.");
            list.diffusionProfiles.Override(entries.Where(entry => entry != null).Append(diffusion).ToArray());
            EditorUtility.SetDirty(list);
        }

        private static Material CreateMaterial(string label, DiffusionProfileSettings diffusion)
        {
            string path = $"{Root}/Materials/M_Beech_{label}.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material == null)
            {
                var lit = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit is unavailable.");
                material = new Material(lit);
                AssetDatabase.CreateAsset(material, path);
            }
            bool foliage = label is "Blade" or "Shoot";
            bool twoSided = foliage || label is "Moss" or "Cupule" or "Litter";
            bool clip = label == "Shoot";
            string source = foliage || label == "Litter" ? "Leaf" : label;
            Texture2D Map(string channel) => Load<Texture2D>($"{Root}/Textures/T_Beech_{source}_{channel}.png");

            material.SetTexture("_BaseColorMap", Map("BaseColor"));
            material.SetTexture("_NormalMap", Map("Normal"));
            material.SetTexture("_MaskMap", Map("Mask"));
            material.SetFloat("_NormalScale", label == "Bark" ? 0.84f : 0.67f);
            material.SetFloat("_Metallic", 0f);
            material.SetFloat("_DoubleSidedEnable", twoSided ? 1f : 0f);
            material.SetFloat("_DoubleSidedNormalMode", 1f);
            material.SetFloat("_AlphaCutoffEnable", clip ? 1f : 0f);
            material.SetFloat("_AlphaCutoff", 0.44f);
            material.SetFloat("_UseShadowThreshold", 0f);
            material.SetFloat("_EnableGeometricSpecularAA", 1f);
            if (foliage)
            {
                material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                material.SetTexture("_ThicknessMap", Map("Thickness"));
                material.SetVector("_ThicknessRemap", new Vector4(0.075f, 0.72f, 0f, 0f));
                HDMaterial.SetDiffusionProfile(material, diffusion);
            }
            if (label == "Bark")
            {
                material.SetTexture("_CoatMaskMap", Map("Coat"));
                material.SetFloat("_CoatMask", 0f);
                material.SetTexture("_DetailMap", Map("Detail"));
                material.SetTextureScale("_DetailMap", new Vector2(3.45f, 3.45f));
                material.SetFloat("_DetailAlbedoScale", 0.28f);
                material.SetFloat("_DetailNormalScale", 0.52f);
                material.SetFloat("_DetailSmoothnessScale", 0.22f);
            }
            material.doubleSidedGI = twoSided;
            material.enableInstancing = true;
            HDMaterial.ValidateMaterial(material);
            EditorUtility.SetDirty(material);
            return material;
        }

        private static GameObject BuildPrefab(GameObject model, DiffusionProfileSettings diffusion)
        {
            if (!AssetDatabase.IsValidFolder(Root + "/Materials"))
                AssetDatabase.CreateFolder(Root, "Materials");
            var materials = new[] { "Bark", "Wood", "Blade", "Shoot", "Moss", "Lichen", "Algae", "Fungus", "Bud", "Flower", "Cupule", "Litter" }
                .ToDictionary(label => "Beech_" + label, label => CreateMaterial(label, diffusion));
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject(Id);
                SceneManager.MoveGameObjectToScene(root, scene);
                var modelInstance = (GameObject)PrefabUtility.InstantiatePrefab(model, scene);
                PrefabUtility.UnpackPrefabInstance(modelInstance, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                modelInstance.name = "Beech Meshes and Wind Hierarchy";
                modelInstance.transform.SetParent(root.transform, false);
                foreach (var oldGroup in modelInstance.GetComponentsInChildren<LODGroup>(true))
                    Object.DestroyImmediate(oldGroup);
                foreach (var animator in modelInstance.GetComponentsInChildren<Animator>(true))
                    Object.DestroyImmediate(animator);

                var colliderNode = Find(modelInstance, "COL_Beech_Wood");
                var filter = colliderNode.GetComponent<MeshFilter>();
                var collider = colliderNode.gameObject.AddComponent<MeshCollider>();
                collider.sharedMesh = filter.sharedMesh;
                Object.DestroyImmediate(colliderNode.GetComponent<MeshRenderer>());
                Object.DestroyImmediate(filter);

                var renderers = modelInstance.GetComponentsInChildren<Renderer>(true);
                foreach (Renderer renderer in renderers)
                {
                    Material[] authored = renderer.sharedMaterials;
                    for (int i = 0; i < authored.Length; i++)
                    {
                        if (authored[i] == null || !materials.TryGetValue(authored[i].name, out var replacement))
                            throw new InvalidOperationException($"Missing material {authored[i]?.name} on {renderer.name}.");
                        authored[i] = renderer.name == "Beech_Habitat_Litter" ? materials["Beech_Litter"] : replacement;
                    }
                    renderer.sharedMaterials = authored;
                    renderer.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
                    if (renderer is SkinnedMeshRenderer skin)
                    {
                        var bounds = skin.localBounds;
                        Vector3 scale = (skin.rootBone == null ? skin.transform : skin.rootBone).lossyScale;
                        float unitsPerSkinUnit = Mathf.Max(Mathf.Abs(scale.x), Mathf.Abs(scale.y), Mathf.Abs(scale.z));
                        bounds.Expand(1.85f / Mathf.Max(unitsPerSkinUnit, 0.00001f));
                        skin.localBounds = bounds;
                        skin.skinnedMotionVectors = true;
                        skin.quality = SkinQuality.Bone4;
                    }
                }

                var lod = root.AddComponent<LODGroup>();
                float[] thresholds = { 0.79f, 0.34f, 0.16f, 0.016f };
                var levels = thresholds.Select((height, index) =>
                    new LOD(height, renderers.Where(r => r.name.StartsWith($"Beech_LOD{index}_", StringComparison.Ordinal)).ToArray())
                    { fadeTransitionWidth = 0.14f }).ToArray();
                ConfigureLods(lod, levels);
                Bounds crownBounds = RestBounds(levels[0], root.transform);
                lod.localReferencePoint = crownBounds.center;
                lod.size = crownBounds.size.y + 1.85f;

                Transform habitatRoot = Group(root.transform, "Optional Microhabitats");
                Transform shootJoint = Find(modelInstance, "Wind_Spray_LowCurtain");
                Transform spring = Group(root.transform, "Season Spring");
                Transform autumn = Group(root.transform, "Season Autumn");
                Transform winter = Group(root.transform, "Season Winter");
                var habitats = renderers.Where(r => r.name.StartsWith("Beech_Habitat_", StringComparison.Ordinal)).ToArray();
                foreach (var renderer in habitats)
                    renderer.transform.SetParent(habitatRoot, true);
                ConfigureLods(habitatRoot.gameObject.AddComponent<LODGroup>(),
                    new[] { new LOD(0.25f, habitats) { fadeTransitionWidth = 0.18f } });

                Transform springBranch = Group(shootJoint, "Branch Spring");
                Transform autumnBranch = Group(shootJoint, "Branch Autumn");
                Transform winterBranch = Group(shootJoint, "Branch Winter");
                Transform marcescentBranch = Group(shootJoint, "Optional Marcescent Leaves");
                foreach (var renderer in renderers.Where(r => r.name.StartsWith("Beech_Season_", StringComparison.Ordinal)))
                {
                    Transform season = renderer.name.Contains("_Spring_") ? spring : renderer.name.Contains("_Autumn_") ? autumn : winter;
                    Transform branch = season == spring ? springBranch : season == autumn ? autumnBranch : winterBranch;
                    if (renderer.name.Contains("_Marcescent_"))
                        branch = marcescentBranch;
                    renderer.transform.SetParent(renderer.name.Contains("_Branch_") ? branch : season, true);
                }
                spring.gameObject.SetActive(false);
                autumn.gameObject.SetActive(false);
                winter.gameObject.SetActive(false);
                springBranch.gameObject.SetActive(false);
                autumnBranch.gameObject.SetActive(false);
                winterBranch.gameObject.SetActive(false);
                marcescentBranch.gameObject.SetActive(false);
                Transform[] skeleton = modelInstance.GetComponentsInChildren<Transform>(true);
                var joints = skeleton.Where(t => JointTier(t.name) >= 0).Select((axis, index) => new BeechEnvironment.WindJoint
                {
                    axis = axis, rest = axis.localRotation, tier = JointTier(axis.name), phase = (index * 2.3999632f) % (2 * Mathf.PI),
                }).ToArray();
                root.AddComponent<BeechEnvironment>().Configure(joints,
                    renderers.Where(r => r.name.Contains("_FusedWood") || r.name.Contains("_Twig_") || r.name.Contains("_Petiole_")).ToArray(),
                    renderers.Where(IsFoliage).ToArray(), new[] { spring.gameObject, springBranch.gameObject },
                    new[] { autumn.gameObject, autumnBranch.gameObject }, new[] { winter.gameObject, winterBranch.gameObject },
                    marcescentBranch.gameObject);
                return PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) ?? throw new IOException(PrefabPath);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static int JointTier(string name) => name == "Wind_Stem" ? 0
            : name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 1
            : name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 2
            : name.StartsWith("Wind_Leaf_", StringComparison.Ordinal) ? 3 : -1;

        private static bool IsFoliage(Renderer renderer) => renderer.name.StartsWith("Beech_LOD", StringComparison.Ordinal)
            && (renderer.name.Contains("_Blade_") || renderer.name.Contains("_Shoot_"));

        private static Transform Group(Transform owner, string name)
        {
            var group = new GameObject(name);
            SceneManager.MoveGameObjectToScene(group, owner.gameObject.scene);
            group.transform.SetParent(owner, false);
            return group.transform;
        }

        private static void ConfigureLods(LODGroup group, LOD[] levels)
        {
            if (levels.Any(level => level.renderers.Length == 0))
                throw new InvalidOperationException($"Missing LOD renderers on {group.name}.");
            group.fadeMode = LODFadeMode.CrossFade;
            group.animateCrossFading = false;
            group.SetLODs(levels);
            group.RecalculateBounds();
        }

        private static Bounds RestBounds(LOD lod, Transform root)
        {
            var bounds = new Bounds(Vector3.zero, Vector3.zero);
            foreach (SkinnedMeshRenderer renderer in lod.renderers.Cast<SkinnedMeshRenderer>())
            {
                var local = renderer.sharedMesh.bounds;
                var matrix = root.worldToLocalMatrix * renderer.transform.localToWorldMatrix;
                for (int corner = 0; corner < 8; corner++)
                    bounds.Encapsulate(matrix.MultiplyPoint3x4(new Vector3(
                        (corner & 1) == 0 ? local.min.x : local.max.x,
                        (corner & 2) == 0 ? local.min.y : local.max.y,
                        (corner & 4) == 0 ? local.min.z : local.max.z)));
            }
            return bounds;
        }

        private static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).First(t => t.name == name);

        private static void PlaceInLaboratory(GameObject prefab)
        {
            Scene scene = EditorSceneManager.GetSceneByPath(Laboratory);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(Laboratory, Application.isBatchMode ? OpenSceneMode.Single : OpenSceneMode.Additive);
            GameObject[] roots = scene.GetRootGameObjects();
            GameObject oak = roots.Single(root => root.name == "TREE_OAK_HERO_01");
            var ground = roots.SelectMany(root => root.GetComponentsInChildren<MeshCollider>()).Single(c => c.name == "TreeLaboratory_Ground");
            var lighting = roots.Select(root => root.GetComponent<TreeLaboratoryLighting>()).Single(c => c != null);
            var camera = roots.SelectMany(root => root.GetComponentsInChildren<Camera>()).Single(c => c.name == "Reference Camera");
            var exploration = roots.SelectMany(root => root.GetComponentsInChildren<Camera>()).Single(c => c.enabled);
            var beech = roots.SingleOrDefault(root => root.name == Id);
            GameObject laboratorySet = ground.transform.root.gameObject;
            Vector3 front = (Find(laboratorySet, "Axis_Front").position - laboratorySet.transform.position).normalized;
            Vector3 right = (Find(laboratorySet, "Axis_Right").position - laboratorySet.transform.position).normalized;
            if (beech == null)
            {
                beech = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                Vector3 point = oak.transform.position + right * 28.5f - front * 2.2f;
                Physics.SyncTransforms();
                if (!ground.Raycast(new Ray(point + 30 * Vector3.up, Vector3.down), out var hit, 60))
                    throw new InvalidOperationException("The comparison tree must sit on the laboratory ground.");
                beech.transform.position = hit.point;
                PrefabUtility.RecordPrefabInstancePropertyModifications(beech.transform);
                var rig = exploration.transform.parent;
                Vector3 middle = Vector3.Lerp(oak.transform.position, hit.point, 0.5f);
                Vector3 overlook = middle + front * 41f;
                if (ground.Raycast(new Ray(overlook + 12 * Vector3.up, Vector3.down), out var playView, 24f))
                {
                    rig.SetPositionAndRotation(playView.point + Vector3.up * 0.31f, Quaternion.LookRotation(-front));
                    exploration.transform.localRotation = Quaternion.Euler(-13.5f, 0, 0);
                    PrefabUtility.RecordPrefabInstancePropertyModifications(rig);
                    PrefabUtility.RecordPrefabInstancePropertyModifications(exploration.transform);
                }
            }
            var diagnostics = roots.SingleOrDefault(root => root.name == "Beech Laboratory Diagnostics");
            if (diagnostics == null)
            {
                diagnostics = new GameObject("Beech Laboratory Diagnostics");
                SceneManager.MoveGameObjectToScene(diagnostics, scene);
                diagnostics.AddComponent<BeechLaboratoryRun>();
            }
            diagnostics.GetComponent<BeechLaboratoryRun>().Configure(camera, exploration, lighting, oak, beech, ground, right, front);
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException(Laboratory);
        }

        public static void Validate()
        {
            GameObject prefab = Load<GameObject>(PrefabPath);
            var group = prefab.GetComponent<LODGroup>();
            LOD[] levels = group.GetLODs();
            Mesh collider = prefab.GetComponentInChildren<MeshCollider>().sharedMesh;
            if (levels.Length != 4 || collider == null)
                throw new InvalidOperationException("Incomplete beech prefab.");
            long largestBuffer = 0;
            string[] summary = levels.Select((lod, index) =>
            {
                long triangles = 0;
                foreach (Renderer renderer in lod.renderers)
                {
                    if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length == 0)
                        throw new InvalidOperationException($"Missing native skin: {renderer.name}.");
                    var mesh = skin.sharedMesh;
                    if (!mesh.HasVertexAttribute(VertexAttribute.Color) || !mesh.HasVertexAttribute(VertexAttribute.TexCoord1) ||
                        !mesh.HasVertexAttribute(VertexAttribute.Normal) || !mesh.HasVertexAttribute(VertexAttribute.Tangent))
                        throw new InvalidOperationException($"Incomplete wind, UV or tangent data: {renderer.name}.");
                    for (int stream = 0; stream < mesh.vertexBufferCount; stream++)
                        largestBuffer = Math.Max(largestBuffer, (long)mesh.vertexCount * mesh.GetVertexBufferStride(stream));
                    for (int submesh = 0; submesh < mesh.subMeshCount; submesh++)
                        triangles += (long)mesh.GetIndexCount(submesh) / 3;
                }
                return FormattableString.Invariant($"LOD{index} {lod.screenRelativeTransitionHeight:F3} {lod.renderers.Length} {triangles}");
            }).ToArray();
            var bounds = RestBounds(levels[0], prefab.transform);
            if (bounds.max.y < 28f || bounds.max.y > 32f || group.size < 29f || group.size > 35f ||
                Vector3.Distance(Find(prefab, "Anchor_Ground").position, prefab.transform.position) > 0.002f)
                throw new InvalidOperationException($"Beech pivot or bounds are invalid: geometry {bounds}, LOD size {group.size}.");
            var texturePaths = AssetDatabase.GetDependencies(PrefabPath, true).Where(path => path.StartsWith(Root + "/Textures/", StringComparison.Ordinal)).ToArray();
            long textureBytes = texturePaths.Sum(path => UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(Load<Texture2D>(path)));
            int bones = prefab.GetComponentsInChildren<Transform>(true).Count(t => JointTier(t.name) >= 0);
            GameObject parts = Load<GameObject>(PartsModel);
            int pieces = parts.GetComponentsInChildren<Renderer>(true).Length;
            if (bones < 28 || pieces < 22)
                throw new InvalidOperationException("Incomplete botanical pieces or hierarchical wind.");
            var output = string.Join("\n", summary.Append(FormattableString.Invariant(
                $"Height {bounds.max.y:F3} | Crown X {bounds.size.x:F3} Z {bounds.size.z:F3} | Below pivot {-bounds.min.y:F3} | LOD size {group.size:F3}"))
                .Append($"Wind joints {bones} | Largest vertex stream {largestBuffer} bytes | Collider {collider.GetIndexCount(0) / 3} triangles")
                .Append($"Shared textures {texturePaths.Length} | Editor runtime size {textureBytes} bytes | Reusable botanical renderers {pieces}"));
            Debug.Log("Beech prefab verified. Threshold, renderer count and triangles:\n" + output);
            string[] args = System.Environment.GetCommandLineArgs();
            int file = Array.IndexOf(args, "-beech-audit");
            if (file >= 0 && file + 1 < args.Length)
                File.WriteAllText(args[file + 1], output + "\n");
        }
    }
}
