using System;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.Trees.Editor
{
    internal static class WildCherryLibraryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Trees/Rosaceae/Prunus/avium";
        private const string Id = "TREE_WILD_CHERRY_HERO_01";
        private const string ModelPath = Root + "/" + Id + ".fbx";
        private const string GroundParts = Root + "/PRUNUS_AVIUM_GROUND_PARTS.fbx";
        private const string PrefabPath = Root + "/" + Id + ".prefab";
        private const string Laboratory = "Assets/_Project/Scenes/TreeLaboratory.unity";

        public static void ImportAndBuild()
        {
            Import();
            TreeLaboratoryBuilder.BuildPlayer();
        }

        [MenuItem("Evoria/Tree Laboratory/Import Wild Cherry")]
        public static void Import()
        {
            ConfigureModel(ModelPath, true);
            ConfigureModel(GroundParts, false);
            ConfigureTextures();
            DiffusionProfileSettings diffusion = GetDiffusionProfile();
            if (!AssetDatabase.IsValidFolder(Root + "/Materials"))
                AssetDatabase.CreateFolder(Root, "Materials");
            var labels = new[] { "Bark", "Twig", "Leaf", "Autumn", "Stem", "Gland", "Petal", "Calyx", "Anther",
                "Bud", "FruitGreen", "FruitRipe", "Wound", "Gum", "Lichen", "Moss" };
            var materials = labels.ToDictionary(label => "Cherry_" + label, label => MakeMaterial(label, diffusion));
            BuildPrefabs((renderer, source) => materials.TryGetValue(source.name, out Material material) ? material
                : throw new InvalidOperationException($"{renderer.name} has an unknown material: {source.name}."),
                materials["Cherry_Leaf"], materials["Cherry_Autumn"]);
            Validate();
            RegisterDiffusionProfile(diffusion);
            AddToLaboratory(Load<GameObject>(PrefabPath));
            AssetDatabase.SaveAssets();
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException("Missing asset", path);

        private static void ConfigureModel(string path, bool skin)
        {
            var importer = (ModelImporter)AssetImporter.GetAtPath(path) ?? throw new FileNotFoundException(path);
            importer.globalScale = 1f;
            importer.useFileScale = true;
            importer.bakeAxisConversion = true;
            importer.preserveHierarchy = true;
            importer.animationType = skin ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
            importer.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
            importer.importAnimation = false;
            importer.importCameras = false;
            importer.importLights = false;
            importer.importNormals = ModelImporterNormals.Import;
            importer.importTangents = ModelImporterTangents.CalculateMikk;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
            importer.meshCompression = ModelImporterMeshCompression.Off;
            importer.SaveAndReimport();
        }

        private static void ConfigureTextures()
        {
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" }))
            {
                string path = AssetDatabase.GUIDToAssetPath(guid);
                string name = Path.GetFileNameWithoutExtension(path);
                var texture = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = name.EndsWith("_BaseColor", StringComparison.Ordinal);
                bool foliage = name.StartsWith("T_Cherry_Leaf_", StringComparison.Ordinal);
                bool clip = foliage && color;
                texture.textureType = name.EndsWith("_Normal", StringComparison.Ordinal) ? TextureImporterType.NormalMap : TextureImporterType.Default;
                texture.sRGBTexture = color;
                texture.npotScale = TextureImporterNPOTScale.None;
                texture.alphaSource = clip || name.EndsWith("_Mask", StringComparison.Ordinal) ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
                texture.alphaIsTransparency = clip;
                texture.mipmapEnabled = true;
                texture.mipMapsPreserveCoverage = clip;
                texture.alphaTestReferenceValue = 0.43f;
                texture.textureCompression = TextureImporterCompression.CompressedHQ;
                texture.wrapMode = foliage ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                texture.filterMode = FilterMode.Trilinear;
                texture.anisoLevel = 8;
                texture.maxTextureSize = 2048;
                texture.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings GetDiffusionProfile()
        {
            string path = Root + "/DP_WildCherryLeaf.asset";
            var profile = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (profile == null)
            {
                profile = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(profile, path);
            }
            profile.scatteringDistance = new Color(0.37f, 0.44f, 0.13f);
            profile.transmissionTint = new Color(0.58f, 0.72f, 0.22f);
            EditorUtility.SetDirty(profile);
            AssetDatabase.SaveAssets();
            return profile;
        }

        private static void RegisterDiffusionProfile(DiffusionProfileSettings diffusion)
        {
            var settings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            VolumeProfile profile = settings?.volumeProfile ?? throw new InvalidOperationException("HDRP default Volume is unavailable.");
            if (!profile.TryGet(out DiffusionProfileList profiles))
            {
                profiles = profile.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(profiles, profile);
                EditorUtility.SetDirty(profile);
            }
            var entries = profiles.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (entries.Contains(diffusion))
                return;
            var valid = entries.Where(entry => entry != null).ToArray();
            if (valid.Length >= 15)
                throw new InvalidOperationException("No available slot in HDRP's default Diffusion Profile List.");
            profiles.diffusionProfiles.Override(valid.Append(diffusion).ToArray());
            EditorUtility.SetDirty(profiles);
        }

        private static Material MakeMaterial(string label, DiffusionProfileSettings diffusion)
        {
            string path = $"{Root}/Materials/M_Cherry_{label}.mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (mat == null)
            {
                Shader lit = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("Missing HDRP/Lit shader.");
                mat = new Material(lit);
                AssetDatabase.CreateAsset(mat, path);
            }
            bool leaves = label is "Leaf" or "Autumn";
            bool bark = label is "Bark" or "Twig";
            bool twoSided = leaves || label is "Petal" or "Moss" or "Wound" or "Stem";
            if (leaves || bark)
            {
                string group = bark ? "Bark" : "Leaf";
                string color = label == "Autumn" ? "Leaf_Autumn" : group;
                Texture2D Map(string source, string channel) => Load<Texture2D>($"{Root}/Textures/T_Cherry_{source}_{channel}.png");
                mat.SetTexture("_BaseColorMap", Map(color, "BaseColor"));
                mat.SetTexture("_NormalMap", Map(group, "Normal"));
                mat.SetTexture("_MaskMap", Map(group, "Mask"));
                mat.SetFloat("_NormalScale", bark ? 0.85f : 0.53f);
                if (leaves)
                {
                    mat.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    mat.SetTexture("_ThicknessMap", Map("Leaf", "Thickness"));
                    mat.SetVector("_ThicknessRemap", new Vector4(0.12f, 0.71f, 0, 0));
                    HDMaterial.SetDiffusionProfile(mat, diffusion);
                }
            }
            var finish = label switch
            {
                "Twig" => (new Color(1f, 0.78f, 0.64f), 0.45f),
                "Stem" => (new Color(0.38f, 0.43f, 0.20f), 0.44f),
                "Gland" => (new Color(0.57f, 0.21f, 0.13f), 0.52f),
                "Petal" => (new Color(0.95f, 0.94f, 0.90f), 0.29f),
                "Calyx" => (new Color(0.42f, 0.36f, 0.16f), 0.36f),
                "Anther" => (new Color(0.84f, 0.63f, 0.18f), 0.38f),
                "Bud" => (new Color(0.47f, 0.25f, 0.15f), 0.47f),
                "FruitRipe" => (new Color(0.41f, 0.083f, 0.11f), 0.65f),
                "FruitGreen" => (new Color(0.65f, 0.55f, 0.25f), 0.59f),
                "Gum" => (new Color(0.63f, 0.31f, 0.055f), 0.77f),
                "Wound" => (new Color(0.48f, 0.33f, 0.26f), 0.28f),
                "Lichen" => (new Color(0.48f, 0.51f, 0.43f), 0.08f),
                "Moss" => (new Color(0.25f, 0.31f, 0.11f), 0.13f),
                _ => (Color.white, 0.45f),
            };
            mat.SetColor("_BaseColor", finish.Item1);
            mat.SetFloat("_Smoothness", finish.Item2);
            mat.SetFloat("_Metallic", 0f);
            mat.SetFloat("_CoatMask", label is "Gum" or "FruitRipe" ? 0.23f : 0f);
            mat.SetFloat("_DoubleSidedEnable", twoSided ? 1f : 0f);
            mat.SetFloat("_DoubleSidedNormalMode", 1f);
            mat.SetFloat("_AlphaCutoffEnable", leaves ? 1f : 0f);
            mat.SetFloat("_AlphaCutoff", 0.43f);
            mat.SetFloat("_EnableGeometricSpecularAA", 1f);
            mat.doubleSidedGI = twoSided;
            mat.enableInstancing = true;
            HDMaterial.ValidateMaterial(mat);
            EditorUtility.SetDirty(mat);
            return mat;
        }

        private static void BuildPrefabs(Func<Renderer, Material, Material> replace, Material green, Material autumn)
        {
            Scene preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var prefab = new GameObject(Id);
                SceneManager.MoveGameObjectToScene(prefab, preview);
                var model = InstantiateModel(ModelPath, preview);
                model.name = "Cherry geometry and joints";
                model.transform.SetParent(prefab.transform, false);
                Transform marker = Find(model, "Cherry_Unit_1m");
                Vector3 cube = marker.GetComponent<Renderer>().bounds.size;
                if ((cube - Vector3.one).sqrMagnitude > 0.0001f)
                    throw new InvalidOperationException($"The FBX scale reference is {cube}, expected 1 m on every axis.");
                Object.DestroyImmediate(marker.gameObject);
                Transform collision = Find(model, "COL_Cherry_TrunkAndRoots");
                var collider = collision.gameObject.AddComponent<MeshCollider>();
                collider.sharedMesh = collision.GetComponent<MeshFilter>().sharedMesh;
                Object.DestroyImmediate(collision.GetComponent<MeshRenderer>());
                Object.DestroyImmediate(collision.GetComponent<MeshFilter>());

                Renderer[] renderers = model.GetComponentsInChildren<Renderer>(true);
                AssignMaterials(renderers, replace);
                foreach (var skin in renderers.OfType<SkinnedMeshRenderer>())
                {
                    Bounds bounds = skin.localBounds;
                    bounds.Expand(1.6f);
                    skin.localBounds = bounds;
                    skin.skinnedMotionVectors = true;
                }
                var lod = prefab.AddComponent<LODGroup>();
                lod.fadeMode = LODFadeMode.CrossFade;
                lod.animateCrossFading = false;
                lod.SetLODs(new[] { 0.58f, 0.235f, 0.043f }.Select((height, index) => new LOD(height,
                    renderers.Where(r => r.name.StartsWith($"Cherry_LOD{index}_", StringComparison.Ordinal)).ToArray())
                    { fadeTransitionWidth = 0.17f }).ToArray());
                lod.RecalculateBounds();
                var micro = new GameObject("Cherry microhabitats");
                micro.transform.SetParent(prefab.transform, false);
                var small = renderers.Where(r => r.name.StartsWith("Cherry_Habitat_", StringComparison.Ordinal) || r.name == "Cherry_Optional_Gum").ToArray();
                foreach (Renderer piece in small)
                    piece.transform.SetParent(micro.transform, true);
                var microLod = micro.AddComponent<LODGroup>();
                microLod.SetLODs(new[] { new LOD(0.048f, small) });
                microLod.RecalculateBounds();
                Find(prefab, "Cherry_Optional_Gum").gameObject.SetActive(false);

                var parts = new[] { "Blossom", "FruitGreen", "FruitRipe", "Bud" }.Select(name => Find(model, "Cherry_Season_" + name).gameObject).ToArray();
                foreach (var part in parts)
                {
                    var group = part.AddComponent<LODGroup>();
                    group.SetLODs(new[] { new LOD(part.name.EndsWith("Blossom", StringComparison.Ordinal) ? 0.11f : 0.32f,
                        new[] { part.GetComponent<Renderer>() }) });
                    group.RecalculateBounds();
                    part.SetActive(false);
                }
                var joints = model.GetComponentsInChildren<Transform>(true).Select(axis => (axis, tier: Tier(axis.name)))
                    .Where(entry => entry.tier >= 0).Select((entry, index) => new WildCherryEnvironment.Joint
                    { axis = entry.axis, restRotation = entry.axis.localRotation, tier = entry.tier, phase = index * 2.3999632f }).ToArray();
                prefab.AddComponent<WildCherryEnvironment>().Configure(joints,
                    renderers.Where(r => r.name.EndsWith("_Foliage", StringComparison.Ordinal)).ToArray(),
                    renderers.Where(r => r.name.EndsWith("_Petiole", StringComparison.Ordinal)).ToArray(),
                    renderers.Where(r => r.name.EndsWith("_Wood", StringComparison.Ordinal) || r.name.EndsWith("_Branches", StringComparison.Ordinal)).ToArray(),
                    parts, green, autumn);
                Save(prefab, PrefabPath);

                var litter = InstantiateModel(GroundParts, preview);
                AssignMaterials(litter.GetComponentsInChildren<Renderer>(), replace);
                foreach (string partName in new[] { "Cherry_FallenPetal", "Cherry_FallenFruit" })
                {
                    Transform part = Find(litter, partName);
                    part.SetParent(null, true);
                    part.SetPositionAndRotation(Vector3.zero, Quaternion.identity);
                    Save(part.gameObject, $"{Root}/{partName}.prefab");
                }
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static void AssignMaterials(Renderer[] renderers, Func<Renderer, Material, Material> replace)
        {
            foreach (Renderer renderer in renderers)
            {
                renderer.sharedMaterials = renderer.sharedMaterials.Select(source => replace(renderer, source)).ToArray();
                renderer.motionVectorGenerationMode = MotionVectorGenerationMode.Object;
            }
        }

        private static GameObject InstantiateModel(string path, Scene scene)
        {
            var model = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(path), scene);
            PrefabUtility.UnpackPrefabInstance(model, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
            return model;
        }

        private static int Tier(string name) => name == "Wind_Stem" ? 0 : name.StartsWith("Wind_Bough_", StringComparison.Ordinal) ? 1
            : name.StartsWith("Wind_Spray_", StringComparison.Ordinal) ? 2 : -1;

        private static Transform Find(GameObject root, string name) => root.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private static void Save(GameObject root, string path)
        {
            if (PrefabUtility.SaveAsPrefabAsset(root, path) == null)
                throw new IOException("Could not save " + path);
        }

        private static void AddToLaboratory(GameObject prefab)
        {
            Scene scene = EditorSceneManager.GetSceneByPath(Laboratory);
            if (!scene.isLoaded)
                scene = EditorSceneManager.OpenScene(Laboratory, OpenSceneMode.Additive);
            if (scene.isDirty)
                throw new InvalidOperationException("Save pending edits to TreeLaboratory before applying the cherry integration.");

            GameObject[] roots = scene.GetRootGameObjects();
            var oak = roots.Single(root => root.name == "TREE_OAK_HERO_01");
            var lighting = roots.Select(root => root.GetComponent<TreeLaboratoryLighting>()).Single(component => component != null);
            var camera = roots.SelectMany(root => root.GetComponentsInChildren<Camera>()).Single(c => c.name == "Reference Camera");
            var explorer = roots.SelectMany(root => root.GetComponentsInChildren<Camera>()).Single(c => c.CompareTag("MainCamera"));
            var ground = roots.SelectMany(root => root.GetComponentsInChildren<MeshCollider>()).Single(c => c.name == "TreeLaboratory_Ground");
            var tree = roots.SingleOrDefault(root => root.name == Id);
            if (tree == null)
            {
                Vector3 position = FindStation(oak, ground, roots);
                tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                tree.transform.position = position;
                PrefabUtility.RecordPrefabInstancePropertyModifications(tree.transform);
            }
            const string name = "Wild Cherry Laboratory Diagnostics";
            var diagnostics = roots.SingleOrDefault(root => root.name == name);
            if (diagnostics == null)
            {
                diagnostics = new GameObject(name);
                SceneManager.MoveGameObjectToScene(diagnostics, scene);
                diagnostics.AddComponent<WildCherryLaboratoryRun>();
            }
            diagnostics.GetComponent<WildCherryLaboratoryRun>().Configure(tree, lighting, camera, explorer, ground, oak);
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene))
                throw new IOException(Laboratory);
        }

        private static Vector3 FindStation(GameObject oak, MeshCollider ground, GameObject[] roots)
        {
            Vector3 origin = oak.transform.position;
            Vector3 front = (Find(oak, "Axis_Front").position - origin).normalized;
            Vector3 right = (Find(oak, "Axis_Right").position - origin).normalized;
            Vector3[] occupied = roots.Where(root => root.name.StartsWith("TREE_", StringComparison.Ordinal))
                .Select(root => root.transform.position).ToArray();
            Physics.SyncTransforms();
            foreach (var (side, distance) in new[] { (-30f, 35f), (-50f, 28f), (21f, 39f), (41f, 51f), (0f, -45f) })
            {
                Vector3 position = origin + side * right + distance * front;
                if (occupied.Any(tree => Vector3.ProjectOnPlane(tree - position, Vector3.up).sqrMagnitude < 22f * 22f))
                    continue;
                if (ground.Raycast(new Ray(position + Vector3.up * 16f, Vector3.down), out var hit, 32f))
                    return hit.point;
            }
            throw new InvalidOperationException("No open tree station is available on the laboratory ground.");
        }

        [MenuItem("Evoria/Tree Laboratory/Validate Wild Cherry")]
        public static void Validate()
        {
            GameObject prefab = Load<GameObject>(PrefabPath);
            Scene preview = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
            try
            {
                var tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, preview);
                var summary = new StringBuilder();
                var lod = tree.GetComponent<LODGroup>();
                var levels = lod.GetLODs();
                if (levels.Length != 3 || tree.transform.position != Vector3.zero || tree.GetComponent<WildCherryEnvironment>() == null)
                    throw new InvalidOperationException("The standalone prefab has an invalid root, LOD group or environment component.");
                Bounds envelope = levels[0].renderers[0].bounds;
                foreach (var renderer in levels[0].renderers)
                    envelope.Encapsulate(renderer.bounds);
                if (envelope.size.y < 19f || envelope.size.y > 23f)
                    throw new InvalidOperationException($"Unexpected cherry height: {envelope.size.y:F2} m including wind padding.");
                summary.AppendLine(FormattableString.Invariant($"Bounds with wind padding: {envelope.size.x:F3} × {envelope.size.y:F3} × {envelope.size.z:F3} m"));
                foreach (var (level, index) in levels.Select((level, index) => (level, index)))
                {
                    long triangles = 0;
                    int vertices = 0, submeshes = 0;
                    foreach (var renderer in level.renderers)
                    {
                        if (renderer is not SkinnedMeshRenderer skin || skin.bones.Length == 0 || skin.sharedMaterials.Any(m => m == null || m.shader.name != "HDRP/Lit"))
                            throw new InvalidOperationException($"{renderer.name} is missing native skinning or a HDRP material.");
                        Mesh mesh = skin.sharedMesh;
                        foreach (var channel in new[] { VertexAttribute.Color, VertexAttribute.TexCoord0, VertexAttribute.TexCoord1, VertexAttribute.Normal, VertexAttribute.Tangent })
                            if (!mesh.HasVertexAttribute(channel))
                                throw new InvalidOperationException($"{renderer.name} lost {channel} during FBX import.");
                        for (int n = 0; n < mesh.subMeshCount; n++)
                            triangles += mesh.GetIndexCount(n) / 3;
                        vertices += mesh.vertexCount;
                        submeshes += mesh.subMeshCount;
                    }
                    if (triangles == 0)
                        throw new InvalidOperationException($"LOD {index} contains no geometry.");
                    summary.AppendLine(FormattableString.Invariant($"LOD{index}: {triangles} triangles, {vertices} vertices, {submeshes} submeshes, {level.renderers.Length} renderers, threshold {level.screenRelativeTransitionHeight:F3}"));
                }
                var collider = tree.GetComponentInChildren<MeshCollider>();
                if (collider == null || collider.sharedMesh == null)
                    throw new InvalidOperationException("Missing trunk and roots collider.");
                summary.AppendLine($"Collider: {collider.sharedMesh.GetIndexCount(0) / 3} triangles");
                var maps = AssetDatabase.FindAssets("t:Texture2D", new[] { Root + "/Textures" })
                    .Select(asset => Load<Texture2D>(AssetDatabase.GUIDToAssetPath(asset))).ToArray();
                summary.AppendLine($"Runtime size in editor for {maps.Length} shared textures: {maps.Sum(UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong)} bytes");
                Debug.Log(summary.ToString());
                var args = System.Environment.GetCommandLineArgs();
                int indexOfReport = Array.IndexOf(args, "-wild-cherry-import-report");
                if (indexOfReport >= 0 && indexOfReport + 1 < args.Length)
                    File.WriteAllText(args[indexOfReport + 1], summary.ToString(), Encoding.UTF8);
            }
            finally
            {
                EditorSceneManager.CloseScene(preview, true);
            }
        }
    }
}
