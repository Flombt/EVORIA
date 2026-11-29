using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using Evoria.Trees;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.Editor
{
    public static class MangroveLibraryBuilder
    {
        internal const string AssetRoot = "Assets/_Project/Environment/Trees/Rhizophoraceae/Rhizophora/mangle";
        internal const string TreeId = "TREE_RED_MANGROVE_HERO_01";
        internal const string StationModel = AssetRoot + "/MangroveScaleReference_1m.fbx";
        internal const string FloatingId = "PROP_RED_MANGROVE_FLOATING_01";
        internal const string PrefabPath = AssetRoot + "/" + TreeId + ".prefab";
        private const string ModelPath = AssetRoot + "/" + TreeId + ".fbx";
        internal const string LabFolder = AssetRoot + "/Laboratory";

        [Serializable]
        internal sealed class Placement
        {
            public string id;
            public Capsule[] capsules;
            public Contact[] contacts;
            public float[] tides;
        }

        [Serializable]
        internal struct Capsule
        {
            public string name;
            public Vector3 a;
            public Vector3 b;
            public float radius;
        }

        [Serializable]
        internal struct Contact
        {
            public string name;
            public Vector3 point;
        }

        internal readonly struct Basis
        {
            internal readonly Vector3 x;
            internal readonly Vector3 y;
            internal readonly Vector3 z;

            internal Basis(GameObject owner)
            {
                Transform root = owner.transform;
                x = root.InverseTransformPoint(Find(owner, "Anchor_BasisX").position);
                y = root.InverseTransformPoint(Find(owner, "Anchor_BasisY").position);
                z = root.InverseTransformPoint(Find(owner, "Anchor_BasisZ").position);
            }

            internal Vector3 Point(Vector3 authored) => x * authored.x + y * authored.y + z * authored.z;
        }

        [MenuItem("Evoria/Tree Laboratory/Import Red Mangrove Hero")]
        public static void Import()
        {
            AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
            Placement placement = ReadPlacement();
            ConfigureImports();
            EnsureFolder(AssetRoot, "Materials");
            EnsureFolder(AssetRoot, "Laboratory");
            Dictionary<string, Material> materials = CreateMaterials(CreateDiffusionProfile());
            CreateTreePrefab(placement, materials);
            CreateFloatingPrefab(materials["M_Mangrove_Organ"]);
            AssetDatabase.SaveAssets();
            Validate();
            MangroveLaboratoryBuilder.Place(Load<GameObject>(PrefabPath), placement);
        }

        private static Placement ReadPlacement()
        {
            var text = Load<TextAsset>(AssetRoot + "/MangrovePlacement.json");
            Placement data = JsonUtility.FromJson<Placement>(text.text);
            if (data == null || data.id != TreeId || data.capsules == null || data.capsules.Length < 2 ||
                data.capsules.Any(c => c.radius <= 0f || (c.b - c.a).sqrMagnitude < 1e-6f) ||
                data.tides == null || data.tides.Length != 3 || data.contacts == null || data.contacts.Length == 0)
                throw new InvalidDataException("The red mangrove placement data does not match the model.");
            return data;
        }

        private static void ConfigureImports()
        {
            foreach (string texture in Directory.EnumerateFiles(AssetRoot + "/Textures", "*.png"))
            {
                string path = texture.Replace('\\', '/');
                var importer = (TextureImporter)AssetImporter.GetAtPath(path);
                bool color = path.EndsWith("_BaseColor.png", StringComparison.Ordinal);
                bool normal = path.EndsWith("_Normal.png", StringComparison.Ordinal);
                bool atlas = path.Contains("_Leaf_") || path.Contains("_Organ_");
                bool leafCoverage = color && path.Contains("_Leaf_");
                importer.textureType = normal ? TextureImporterType.NormalMap : TextureImporterType.Default;
                importer.sRGBTexture = color;
                importer.flipGreenChannel = false;
                importer.alphaIsTransparency = leafCoverage;
                importer.mipMapsPreserveCoverage = leafCoverage;
                importer.alphaTestReferenceValue = 0.48f;
                importer.mipmapEnabled = true;
                importer.wrapMode = atlas ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
                importer.npotScale = TextureImporterNPOTScale.None;
                importer.anisoLevel = 8;
                importer.maxTextureSize = 2048;
                importer.textureCompression = TextureImporterCompression.CompressedHQ;
                importer.SaveAndReimport();
            }
            foreach (string path in new[] { ModelPath, AssetRoot + "/" + FloatingId + ".fbx", StationModel })
            {
                var importer = AssetImporter.GetAtPath(path) as ModelImporter ?? throw new FileNotFoundException(path);
                importer.globalScale = 1f;
                importer.animationType = path == ModelPath ? ModelImporterAnimationType.Generic : ModelImporterAnimationType.None;
                importer.avatarSetup = ModelImporterAvatarSetup.NoAvatar;
                importer.importAnimation = false;
                importer.importCameras = false;
                importer.importLights = false;
                importer.optimizeGameObjects = false;
                importer.importNormals = ModelImporterNormals.Import;
                importer.importTangents = ModelImporterTangents.CalculateMikk;
                importer.meshCompression = ModelImporterMeshCompression.Off;
                importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
                importer.SaveAndReimport();
            }
        }

        private static DiffusionProfileSettings CreateDiffusionProfile()
        {
            const string path = AssetRoot + "/DP_MangroveLeaf.asset";
            var diffusion = AssetDatabase.LoadAssetAtPath<DiffusionProfileSettings>(path);
            if (diffusion == null)
            {
                diffusion = ScriptableObject.CreateInstance<DiffusionProfileSettings>();
                AssetDatabase.CreateAsset(diffusion, path);
            }
            diffusion.scatteringDistance = new Color(0.43f, 0.82f, 0.24f);
            diffusion.transmissionTint = new Color(0.53f, 0.69f, 0.33f);
            EditorUtility.SetDirty(diffusion);
            AssetDatabase.SaveAssetIfDirty(diffusion);

            var globalSettings = GraphicsSettings.GetRenderPipelineSettings<HDRPDefaultVolumeProfileSettings>();
            VolumeProfile global = globalSettings?.volumeProfile ??
                throw new InvalidOperationException("An HDRP default Volume is required to register leaf transmission.");
            if (!global.TryGet(out DiffusionProfileList list))
            {
                list = global.Add<DiffusionProfileList>(true);
                AssetDatabase.AddObjectToAsset(list, global);
                EditorUtility.SetDirty(global);
            }
            var existing = list.diffusionProfiles.value ?? Array.Empty<DiffusionProfileSettings>();
            if (!existing.Contains(diffusion))
            {
                if (existing.Count(profile => profile != null) >= 15)
                    throw new InvalidOperationException("The HDRP default Diffusion Profile List has no free slot.");
                list.diffusionProfiles.Override(existing.Where(p => p != null).Append(diffusion).ToArray());
                EditorUtility.SetDirty(list);
            }
            return diffusion;
        }

        private static Dictionary<string, Material> CreateMaterials(DiffusionProfileSettings diffusion)
        {
            var mats = new Dictionary<string, Material>(StringComparer.Ordinal);
            Add("Bark", "Bark", Color.white, 0.91f);
            Add("Rhizophore", "Rhizophore", Color.white, 0.79f);
            Add("Tidal0", "Rhizophore", new Color(0.73f, 0.77f, 0.65f), 0.79f);
            Add("Tidal1", "Rhizophore", new Color(0.84f, 0.855f, 0.76f), 0.79f);
            Add("Tidal2", "Rhizophore", new Color(0.94f, 0.92f, 0.87f), 0.79f);
            Add("Leaf", "Leaf", Color.white, 0.62f);
            Add("Spray", "Leaf", Color.white, 0.49f);
            Add("Organ", "Organ", Color.white, 0.67f);
            return mats;

            void Add(string label, string surface, Color tint, float normal)
            {
                string name = "M_Mangrove_" + label;
                Material material = GetLitMaterial(AssetRoot + "/Materials/" + name + ".mat");
                material.SetColor("_BaseColor", tint);
                material.SetTexture("_BaseColorMap", Map(surface, "BaseColor"));
                material.SetTexture("_NormalMap", Map(surface, "Normal"));
                material.SetTexture("_MaskMap", Map(surface, "Mask"));
                material.SetFloat("_NormalScale", normal);
                material.SetFloat("_Metallic", 0f);
                material.SetFloat("_EnableGeometricSpecularAA", 1f);
                bool foliage = label is "Leaf" or "Spray";
                bool cutout = label == "Spray";
                bool bothSides = cutout || label == "Organ";
                material.SetFloat("_DoubleSidedEnable", bothSides ? 1f : 0f);
                material.SetFloat("_DoubleSidedNormalMode", 1f);
                material.doubleSidedGI = bothSides;
                material.SetFloat("_AlphaCutoffEnable", cutout ? 1f : 0f);
                material.SetFloat("_AlphaCutoff", 0.48f);
                if (foliage)
                {
                    material.SetFloat("_MaterialID", (float)MaterialId.LitTranslucent);
                    material.SetTexture("_ThicknessMap", Map("Leaf", "Thickness"));
                    material.SetVector("_ThicknessRemap", new Vector4(0.10f, 0.70f, 0, 0));
                    HDMaterial.SetDiffusionProfile(material, diffusion);
                }
                material.enableInstancing = true;
                HDMaterial.ValidateMaterial(material);
                EditorUtility.SetDirty(material);
                mats.Add(name, material);
            }
        }

        private static Texture2D Map(string surface, string map) =>
            Load<Texture2D>($"{AssetRoot}/Textures/T_Mangrove_{surface}_{map}.png");

        internal static Material GetLitMaterial(string path)
        {
            Material material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material != null)
                return material;
            Shader lit = Shader.Find("HDRP/Lit");
            if (lit == null)
                throw new InvalidOperationException("HDRP/Lit is unavailable.");
            material = new Material(lit) { name = Path.GetFileNameWithoutExtension(path) };
            AssetDatabase.CreateAsset(material, path);
            return material;
        }

        private static void CreateTreePrefab(Placement data, Dictionary<string, Material> materials)
        {
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                GameObject root = new(TreeId);
                SceneManager.MoveGameObjectToScene(root, scene);
                var geometry = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(ModelPath), scene);
                geometry.name = "Geometry";
                geometry.transform.SetParent(root.transform, false);

                var levels = new[] { new List<Renderer>(), new List<Renderer>(), new List<Renderer>() };
                var wood = new List<MangroveEnvironment.Surface>();
                var foliage = new List<MangroveEnvironment.Surface>();
                foreach (Renderer renderer in geometry.GetComponentsInChildren<Renderer>(true))
                {
                    Material[] replacements = renderer.sharedMaterials.Select(mat =>
                        mat != null && materials.TryGetValue(mat.name, out var result) ? result :
                            throw new InvalidOperationException($"{renderer.name}: no HDRP remap for {mat?.name}.")).ToArray();
                    renderer.sharedMaterials = replacements;
                    if (renderer is SkinnedMeshRenderer skinned)
                    {
                        skinned.quality = SkinQuality.Bone4;
                        skinned.skinnedMotionVectors = true;
                        Bounds bounds = skinned.localBounds;
                        bounds.Expand(0.56f);
                        skinned.localBounds = bounds;
                    }
                    int lod = renderer.name.EndsWith("_LOD2", StringComparison.Ordinal) ? 2 :
                        renderer.name.EndsWith("_LOD1", StringComparison.Ordinal) ? 1 : 0;
                    levels[lod].Add(renderer);
                    for (int slot = 0; slot < replacements.Length; slot++)
                    {
                        Material mat = replacements[slot];
                        var surface = new MangroveEnvironment.Surface
                            { renderer = renderer, slot = slot, dryColor = mat.GetColor("_BaseColor") };
                        switch (mat.name)
                        {
                            case "M_Mangrove_Tidal0":
                                surface.tidalHeight = 0.08f;
                                surface.tidalBlend = 0.14f;
                                break;
                            case "M_Mangrove_Tidal1":
                                surface.tidalHeight = 0.35f;
                                surface.tidalBlend = 0.19f;
                                break;
                            case "M_Mangrove_Tidal2":
                                surface.tidalHeight = 0.68f;
                                surface.tidalBlend = 0.23f;
                                break;
                        }
                        if (renderer.name.StartsWith("MangroveWood", StringComparison.Ordinal))
                            wood.Add(surface);
                        else if (mat.name is "M_Mangrove_Leaf" or "M_Mangrove_Spray")
                            foliage.Add(surface);
                    }
                }
                var lodGroup = root.AddComponent<LODGroup>();
                if (levels.Any(renderers => renderers.Count == 0))
                    throw new InvalidOperationException("The FBX must contain all three render levels.");
                lodGroup.fadeMode = LODFadeMode.CrossFade;
                lodGroup.animateCrossFading = false;
                lodGroup.SetLODs(new[]
                {
                    new LOD(0.44f, levels[0].ToArray()) { fadeTransitionWidth = 0.14f },
                    new LOD(0.19f, levels[1].ToArray()) { fadeTransitionWidth = 0.14f },
                    new LOD(0.021f, levels[2].ToArray()) { fadeTransitionWidth = 0.11f },
                });
                lodGroup.RecalculateBounds();
                lodGroup.size += 0.46f;

                BuildColliders(root, data);
                MangroveEnvironment.WindJoint[] joints = geometry.GetComponentsInChildren<Transform>(true)
                    .Where(t => t.name.StartsWith("Wind_", StringComparison.Ordinal) && t.name != "Wind_Anchored")
                    .Select((t, index) => new MangroveEnvironment.WindJoint
                    {
                        bone = t,
                        rest = t.localRotation,
                        tier = t.name == "Wind_Stem" ? 0 : t.name.StartsWith("Wind_Bough_") ? 1 : t.name.StartsWith("Wind_Spray_") ? 2 : 3,
                        phase = (index * 0.6180339f % 1f) * Mathf.PI * 2f,
                    }).ToArray();
                if (joints.Length < 20)
                    throw new InvalidOperationException("The FBX is missing the branch deformation hierarchy.");
                GameObject flowers = Find(root, "Attached_Cymes").gameObject;
                GameObject propagules = Find(root, "Attached_Propagules").gameObject;
                flowers.SetActive(false);
                root.AddComponent<MangroveEnvironment>().Configure(joints, wood.ToArray(), foliage.ToArray(), flowers, propagules);
                if (PrefabUtility.SaveAsPrefabAsset(root, PrefabPath) == null)
                    throw new IOException($"Unable to save {PrefabPath}.");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static void BuildColliders(GameObject root, Placement data)
        {
            var map = new Basis(root);
            Transform holder = Child(root.transform, "Collision");
            foreach (Capsule entry in data.capsules)
            {
                Transform child = Child(holder, entry.name);
                Vector3 a = map.Point(entry.a), b = map.Point(entry.b);
                child.localPosition = (a + b) * 0.5f;
                child.localRotation = Quaternion.FromToRotation(Vector3.up, b - a);
                var collider = child.gameObject.AddComponent<CapsuleCollider>();
                collider.direction = 1;
                collider.radius = entry.radius;
                collider.height = Vector3.Distance(a, b) + 2f * entry.radius;
            }
        }

        private static void CreateFloatingPrefab(Material material)
        {
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var model = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(AssetRoot + "/" + FloatingId + ".fbx"), scene);
                var root = new GameObject(FloatingId);
                SceneManager.MoveGameObjectToScene(root, scene);
                model.name = "Geometry";
                model.transform.SetParent(root.transform, false);
                model.GetComponentInChildren<Renderer>().sharedMaterial = material;
                if (PrefabUtility.SaveAsPrefabAsset(root, AssetRoot + "/" + FloatingId + ".prefab") == null)
                    throw new IOException("Unable to save the floating propagule prefab.");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        public static void Validate()
        {
            Scene scene = EditorSceneManager.NewPreviewScene();
            try
            {
                GameObject root = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(PrefabPath), scene);
                if (root.transform.position != Vector3.zero || root.transform.localScale != Vector3.one)
                    throw new InvalidOperationException("The standalone prefab must have a stable metre-scale ground pivot.");
                var axes = new Basis(root);
                if (new[] { axes.x, axes.y, axes.z }.Any(axis => Mathf.Abs(axis.magnitude - 1) > 0.001f) ||
                    Vector3.Dot(axes.z, Vector3.up) < 0.999f || Mathf.Abs(Vector3.Dot(axes.x, axes.y)) > 0.001f)
                    throw new InvalidOperationException("The FBX's three metre markers do not match Unity.");

                var cube = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(StationModel), scene);
                Vector3 dimensions = cube.GetComponentInChildren<Renderer>().bounds.size;
                if ((dimensions - Vector3.one).sqrMagnitude > 0.000004f)
                    throw new InvalidOperationException($"The FBX reference cube measures {dimensions}, expected 1 m.");
                var report = new StringBuilder().AppendLine($"Unity {Application.unityVersion} | 1-m cube {dimensions:F4}")
                    .AppendLine("Standalone prefab placed in a new preview scene");
                var allMeshes = new HashSet<Mesh>();
                var textures = new HashSet<Texture>();
                var lods = root.GetComponent<LODGroup>().GetLODs();
                long previous = long.MaxValue;
                for (int i = 0; i < lods.Length; i++)
                {
                    long triangles = 0, vertices = 0;
                    int slots = 0;
                    foreach (Renderer renderer in lods[i].renderers)
                    {
                        Mesh mesh = renderer is SkinnedMeshRenderer skin ? skin.sharedMesh : renderer.GetComponent<MeshFilter>().sharedMesh;
                        allMeshes.Add(mesh);
                        foreach (VertexAttribute a in new[] { VertexAttribute.Normal, VertexAttribute.Tangent, VertexAttribute.TexCoord0, VertexAttribute.Color })
                            if (!mesh.HasVertexAttribute(a))
                                throw new InvalidOperationException($"{renderer.name} has no {a}.");
                        if (renderer is SkinnedMeshRenderer && !mesh.HasVertexAttribute(VertexAttribute.TexCoord1))
                            throw new InvalidOperationException($"{renderer.name} lost the environment channel.");
                        for (int slot = 0; slot < mesh.subMeshCount; slot++)
                            triangles += (long)mesh.GetIndexCount(slot) / 3;
                        vertices += mesh.vertexCount;
                        foreach (Material material in renderer.sharedMaterials)
                        {
                            if (material == null || material.shader.name != "HDRP/Lit" || material.GetTexture("_BaseColorMap") == null)
                                throw new InvalidOperationException($"Missing HDRP surface on {renderer.name}.");
                            foreach (string name in material.GetTexturePropertyNames())
                                if (material.GetTexture(name) is Texture texture)
                                    textures.Add(texture);
                            slots++;
                        }
                    }
                    if (triangles >= previous)
                        throw new InvalidOperationException("LOD triangle counts must fall at each transition.");
                    previous = triangles;
                    report.AppendLine(FormattableString.Invariant($"LOD{i}: {triangles} triangles | {vertices} imported vertices | {lods[i].renderers.Length} renderers | {slots} slots | {lods[i].screenRelativeTransitionHeight:F3} threshold"));
                }
                Placement placement = ReadPlacement();
                report.AppendLine($"Collision pieces: {root.GetComponentsInChildren<CapsuleCollider>().Length}");
                report.AppendLine($"Runtime asset memory estimate: {allMeshes.Sum(Profiler.GetRuntimeMemorySizeLong) / 1048576.0:F2} MiB meshes, {textures.Sum(Profiler.GetRuntimeMemorySizeLong) / 1048576.0:F2} MiB textures");
                MangroveLaboratoryBuilder.CheckStations(root, placement, axes, report);
                string path = Argument("-mangrove-audit");
                if (path != null)
                {
                    Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(path)));
                    File.WriteAllText(path, report.ToString());
                }
                Debug.Log(report.ToString());
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        internal static void EnsureFolder(string parent, string child)
        {
            if (!AssetDatabase.IsValidFolder(parent + "/" + child))
                AssetDatabase.CreateFolder(parent, child);
        }

        internal static Transform Child(Transform parent, string name)
        {
            var obj = new GameObject(name);
            SceneManager.MoveGameObjectToScene(obj, parent.gameObject.scene);
            obj.transform.SetParent(parent, false);
            return obj.transform;
        }

        internal static Transform Find(GameObject root, string name) =>
            root.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        internal static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException($"Cannot load {path}");

        private static string Argument(string key)
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int i = Array.IndexOf(args, key);
            return i >= 0 && i + 1 < args.Length ? args[i + 1] : null;
        }
    }
}
