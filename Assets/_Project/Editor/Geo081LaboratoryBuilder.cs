using System;
using System.Collections.Generic;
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

namespace Evoria.Geology.Editor
{
    internal static class Geo081LaboratoryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Geology/RiverStones/GEO081";
        private const string Assembly = Root + "/Models/SM_GEO081_QuartzVeinedPebbles.fbx";
        private const string Lab = Root + "/Validation/Geo081Laboratory.unity";
        private const string ExistingLab = "Assets/_Project/Environment/Geology/RiverStones/GEO077/Validation/Geo077Laboratory.unity";
        private static readonly string[] Variants = { "Oblique", "ShortBranch", "VariableWidth" };
        private static readonly float[] LodThresholds = { .075f, .028f, .004f };
        private static readonly Vector3[] Dimensions = { new(81, 36, 50), new(77, 33, 52), new(85, 34, 47) };

        [Serializable]
        private sealed class MeshAudit
        {
            public string name;
            public Vector3 size_mm;
            public Vector3 pivot_m;
            public int triangles;
            public int uv_vertices;
            public int tangent_vertices;
        }

        [Serializable]
        private sealed class Placement
        {
            public string variant;
            public Vector3 point_m;
            public Vector3 bed_normal;
            public float orientation_deg;
            public float foreground_horizontal_margin_m;
            public float deepest_burial_m;
            public int vertices_below_bed;
            public int displaced_simple_clasts;
            public Vector2[] support_bed_m;
            public Segment[] support_profile_m;
        }

        [Serializable]
        private sealed class Segment
        {
            public Vector2 start;
            public Vector2 end;
        }

        private sealed class ClastIsland
        {
            public Vector2 center;
            public float radius;
            public bool displaced;
        }

        private sealed class BankMesh
        {
            public MeshFilter filter;
            public int[] indices;
            public ClastIsland[] vertexIslands;
            public ClastIsland[] islands;
        }

        [Serializable]
        private sealed class Inventory
        {
            public string unity;
            public string hdrp;
            public string model_guid;
            public string[] prefab_paths;
            public string[] prefab_guids;
            public int[] lod0_1_2_triangles;
            public MeshAudit[] fbx;
            public MeshAudit scale_check;
            public bool contiguous_lod_bounds;
            public int colliders_per_pebble;
            public Placement[] laboratory_placements;
        }

        [MenuItem("Evoria/Geology/GEO-081/Import and create laboratory")]
        public static void Create()
        {
            Directory.CreateDirectory(Root + "/Materials");
            Directory.CreateDirectory(Root + "/Prefabs");
            Directory.CreateDirectory(Root + "/Validation");
            AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
            string modelGuid = AssetDatabase.AssetPathToGUID(Assembly);
            string[] prefabPaths = Variants.Select(variant => $"{Root}/Prefabs/P_GEO081_{variant}.prefab").ToArray();
            string[] originals = prefabPaths.Select(AssetDatabase.AssetPathToGUID).ToArray();
            ConfigureModel(Assembly);

            var textures = new Dictionary<string, Texture2D>();
            foreach (string key in new[] { "BaseColor", "Normal", "Mask" })
                textures.Add(key, ConfigureTexture($"{Root}/Textures/T_GEO081_VeinedClasts_{key}.png", key));
            var dry = Surface("Dry", textures, 0);
            var wet = Surface("Wet", textures, 1);
            var model = Load<GameObject>(Assembly);
            var meshParts = model.GetComponentsInChildren<MeshFilter>(true).ToDictionary(f => f.name);
            if (meshParts.Count != 9 || model.GetComponentInChildren<Camera>(true) || model.GetComponentInChildren<Light>(true))
                throw new InvalidDataException("GEO-081 expected nine LOD meshes from the whitelist.");
            var prefabs = Variants.Select((key, index) => MakePrefab(key, prefabPaths[index], meshParts, dry)).ToArray();
            AssetDatabase.SaveAssets();

            AssetDatabase.ImportAsset(Assembly, ImportAssetOptions.ForceSynchronousImport | ImportAssetOptions.ForceUpdate);
            foreach (string path in prefabPaths)
                AssetDatabase.ImportAsset(path, ImportAssetOptions.ForceSynchronousImport | ImportAssetOptions.ForceUpdate);
            if (modelGuid != AssetDatabase.AssetPathToGUID(Assembly) ||
                originals.Where((id, i) => !string.IsNullOrEmpty(id) && id != AssetDatabase.AssetPathToGUID(prefabPaths[i])).Any())
                throw new InvalidDataException("GUID changed on GEO-081 reimport.");

            MeshAudit[] audit = Measure(Load<GameObject>(Assembly));
            for (int i = 0; i < Variants.Length; ++i)
            {
                var parts = audit.Where(entry => entry.name.StartsWith($"GEO081_{Variants[i]}_", StringComparison.Ordinal)).ToArray();
                if (parts.Length != 3 || parts.Any(x => Vector3.Distance(x.size_mm, Dimensions[i]) > .12f ||
                    x.pivot_m.sqrMagnitude > .00000001f || x.uv_vertices == 0 || x.uv_vertices != x.tangent_vertices))
                    throw new InvalidDataException($"Invalid scale, UV or tangents on {Variants[i]}.");
                foreach (var renderer in prefabs[i].GetComponentsInChildren<MeshRenderer>())
                {
                    if (renderer.sharedMaterial != dry)
                        throw new InvalidDataException("Each GEO-081 pebble uses one shared material.");
                }
            }

            MeshAudit metricReference = MeasureScaleWitness();
            if (Vector3.Distance(metricReference.size_mm, new Vector3(1000, 170, 310)) > .2f)
                throw new InvalidDataException("Asymmetric metre witness failed.");
            bool contiguous = prefabs.All(p =>
            {
                var lods = p.GetComponent<LODGroup>().GetLODs();
                Bounds first = lods[0].renderers[0].localBounds;
                return lods.Length == 3 && lods.All(lod => lod.renderers.Length == 1
                    && Vector3.Distance(lod.renderers[0].localBounds.size, first.size) < .00015f
                    && Vector3.Distance(lod.renderers[0].localBounds.center, first.center) < .00015f);
            });
            int colliders = prefabs.Sum(p => p.GetComponentsInChildren<Collider>(true).Length);
            if (!contiguous || colliders != 0)
                throw new InvalidDataException("GEO-081 LOD bounds or collider audit failed.");

            string logPath = Argument("-geo081-inventory");
            bool regenerateLab = !File.Exists(Lab) || Argument("-geo081-refresh-lab") == "yes";
            var placements = regenerateLab ? CreateLab(prefabs, dry, wet) : Array.Empty<Placement>();
            if (logPath != null)
            {
                var payload = new Inventory
                {
                    unity = Application.unityVersion,
                    hdrp = UnityEditor.PackageManager.PackageInfo.FindForAssembly(typeof(HDRenderPipeline).Assembly).version,
                    model_guid = modelGuid,
                    prefab_paths = prefabPaths,
                    prefab_guids = prefabPaths.Select(AssetDatabase.AssetPathToGUID).ToArray(),
                    lod0_1_2_triangles = Enumerable.Range(0, 3).Select(i => audit.Single(x => x.name == $"GEO081_Oblique_LOD{i}").triangles).ToArray(),
                    fbx = audit, scale_check = metricReference,
                    contiguous_lod_bounds = contiguous, colliders_per_pebble = colliders,
                    laboratory_placements = placements,
                };
                File.WriteAllText(logPath, JsonUtility.ToJson(payload, true));
                Debug.Log($"GEO-081 imported in HDRP {payload.hdrp}: {audit.Length} meshes, {placements.Length} tested placements.");
            }
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void ConfigureModel(string path)
        {
            var importer = (ModelImporter) AssetImporter.GetAtPath(path);
            importer.globalScale = 1;
            importer.useFileScale = true;
            importer.bakeAxisConversion = true;
            importer.preserveHierarchy = true;
            importer.importNormals = ModelImporterNormals.Import;
            importer.importTangents = ModelImporterTangents.CalculateMikk;
            importer.meshCompression = ModelImporterMeshCompression.Off;
            importer.materialImportMode = ModelImporterMaterialImportMode.None;
            importer.importCameras = false;
            importer.importLights = false;
            importer.importAnimation = false;
            importer.SaveAndReimport();
        }

        private static Texture2D ConfigureTexture(string path, string key)
        {
            var importer = (TextureImporter) AssetImporter.GetAtPath(path);
            bool normal = key == "Normal";
            importer.textureType = normal ? TextureImporterType.NormalMap : TextureImporterType.Default;
            importer.sRGBTexture = key == "BaseColor";
            importer.alphaSource = key == "Mask" ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
            importer.alphaIsTransparency = false;
            importer.mipmapEnabled = true;
            importer.mipmapFilter = TextureImporterMipFilter.BoxFilter;
            importer.streamingMipmaps = false;
            importer.wrapMode = TextureWrapMode.Clamp;
            importer.filterMode = FilterMode.Trilinear;
            importer.anisoLevel = 8;
            importer.maxTextureSize = 1024;
            importer.SetPlatformTextureSettings(new TextureImporterPlatformSettings
            {
                name = "Standalone", overridden = true, maxTextureSize = 1024,
                format = normal ? TextureImporterFormat.BC5 : TextureImporterFormat.BC7,
                compressionQuality = 100,
            });
            importer.SaveAndReimport();
            return Load<Texture2D>(path);
        }

        private static Material Surface(string state, Dictionary<string, Texture2D> maps, float wetness)
        {
            string path = $"{Root}/Materials/M_GEO081_GraniteQuartz_{state}.mat";
            var mat = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (!mat)
            {
                mat = new Material(Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit unavailable."));
                AssetDatabase.CreateAsset(mat, path);
            }

            mat.SetTexture("_BaseColorMap", maps["BaseColor"]);
            mat.SetTexture("_NormalMap", maps["Normal"]);
            mat.SetTexture("_MaskMap", maps["Mask"]);
            float tint = Mathf.LinearToGammaSpace(1 - .236f * wetness);
            mat.SetColor("_BaseColor", new Color(tint, tint, tint, 1));
            mat.SetFloat("_NormalScale", .78f);
            mat.SetFloat("_Metallic", 0);
            mat.SetFloat("_CoatMask", 0);
            mat.SetFloat("_SmoothnessRemapMin", .22f * wetness);
            mat.SetFloat("_SmoothnessRemapMax", 1f);
            mat.SetFloat("_EnableGeometricSpecularAA", 1);
            mat.enableInstancing = true;
            HDMaterial.ValidateMaterial(mat);
            EditorUtility.SetDirty(mat);
            return mat;
        }

        private static GameObject MakePrefab(string variant, string path, Dictionary<string, MeshFilter> parts, Material mat)
        {
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject("P_GEO081_" + variant);
                SceneManager.MoveGameObjectToScene(root, scene);
                var lods = new LOD[3];
                for (int i = 0; i < lods.Length; ++i)
                {
                    string name = $"GEO081_{variant}_LOD{i}";
                    var node = new GameObject(name);
                    node.transform.SetParent(root.transform, false);
                    var part = parts[name];
                    node.transform.SetLocalPositionAndRotation(part.transform.position, part.transform.rotation);
                    node.transform.localScale = part.transform.lossyScale;
                    node.AddComponent<MeshFilter>().sharedMesh = part.sharedMesh;
                    var renderer = node.AddComponent<MeshRenderer>();
                    renderer.sharedMaterial = mat;
                    lods[i] = new LOD(LodThresholds[i], new Renderer[] { renderer }) { fadeTransitionWidth = .16f };
                }

                var group = root.AddComponent<LODGroup>();
                group.fadeMode = LODFadeMode.CrossFade;
                group.animateCrossFading = false;
                group.SetLODs(lods);
                group.RecalculateBounds();
                return PrefabUtility.SaveAsPrefabAsset(root, path) ?? throw new IOException(path);
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static MeshAudit[] Measure(GameObject asset)
        {
            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var subject = (GameObject) PrefabUtility.InstantiatePrefab(asset, scene);
                return subject.GetComponentsInChildren<MeshFilter>(true).Select(f =>
                {
                    var mesh = f.sharedMesh;
                    return new MeshAudit
                    {
                        name = f.name,
                        size_mm = f.GetComponent<MeshRenderer>().bounds.size * 1000,
                        pivot_m = f.transform.position,
                        triangles = Enumerable.Range(0, mesh.subMeshCount).Sum(i => (int) mesh.GetIndexCount(i)) / 3,
                        uv_vertices = mesh.uv.Length,
                        tangent_vertices = mesh.tangents.Length,
                    };
                }).OrderBy(f => f.name, StringComparer.Ordinal).ToArray();
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }

        private static MeshAudit MeasureScaleWitness()
        {
            const string check = "Assets/__Geo081MetreWitness.fbx";
            if (File.Exists(check))
                throw new IOException("Scale witness path occupied.");
            File.Copy("ArtSource/Geology/GEO-077/ScaleCheck_1m.fbx", check);
            try
            {
                AssetDatabase.ImportAsset(check, ImportAssetOptions.ForceSynchronousImport);
                ConfigureModel(check);
                return Measure(Load<GameObject>(check)).Single();
            }
            finally
            {
                AssetDatabase.DeleteAsset(check);
            }
        }

        private static Placement[] CreateLab(GameObject[] prefabs, Material dry, Material wet)
        {
            if (!Application.isBatchMode && !EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
                return Array.Empty<Placement>();

            var scene = EditorSceneManager.OpenScene(ExistingLab, OpenSceneMode.Single);
            var baseSetup = Object.FindFirstObjectByType<Geo077LaboratoryRun>();
            var support = GameObject.Find("Bank Surface Collider").GetComponent<MeshCollider>();
            var context = new GameObject("GEO-081 — Three rare veined clasts");
            Physics.SyncTransforms();
            var placement = Place(context.transform, baseSetup.patch, support, prefabs, scene);
            var hero = (GameObject) PrefabUtility.InstantiatePrefab(prefabs[0], scene);
            hero.name = "GEO-081 Immersion and LOD Witness";
            hero.SetActive(false);

            var setup = baseSetup.gameObject.AddComponent<Geo081LaboratoryRun>();
            setup.inspectionCamera = baseSetup.inspectionCamera;
            setup.baseBank = baseSetup.patch;
            setup.rareClasts = context;
            setup.hero = hero;
            setup.heroSupport = baseSetup.heroSupport;
            setup.key = baseSetup.key;
            setup.water = baseSetup.water;
            setup.variants = prefabs;
            setup.dry = dry;
            setup.wet = wet;
            Object.DestroyImmediate(baseSetup.hero);
            Object.DestroyImmediate(baseSetup.scaleRig);
            Object.DestroyImmediate(baseSetup.baselineMatrix);
            Object.DestroyImmediate(baseSetup);
            if (!EditorSceneManager.SaveScene(scene, Lab))
                throw new IOException("Saving GEO-081 laboratory failed.");
            return placement;
        }

        private static Placement[] Place(Transform parent, GameObject bank, MeshCollider bed, GameObject[] prefabs, Scene scene)
        {
            var meshes = bank.GetComponentsInChildren<MeshFilter>()
                .Where(f => f.name.StartsWith("Clasts", StringComparison.Ordinal))
                .Select(ReadBankMesh).ToArray();
            var gravel = meshes.SelectMany(m => m.islands).ToArray();
            if (gravel.Length != 144)
                throw new InvalidDataException($"GEO-077 fixture expected 144 closed clasts, found {gravel.Length}.");

            var results = new List<Placement>();
            var occupied = new List<(Vector2 point, float reach)>();
            float[] orientations = { 24f, -39f, 142f };
            Vector2[] bankPockets = { new(-.21f,-.135f), new(.19f,.048f), new(-.04f,.131f) };
            // Use interstices with the fewest transplants. Each large clast displaces only
            // complete small clasts in its own laboratory seat. The source bank prefab is reused.
            for (int k = 0; k < prefabs.Length; k++)
            {
                var reference = prefabs[k].GetComponentInChildren<MeshFilter>();
                var local = reference.sharedMesh.vertices.Select(reference.transform.TransformPoint).ToArray();
                float reach = local.Max(v => new Vector2(v.x, v.z).magnitude) + .002f;
                Vector2 point = default;
                float bestScore = float.MaxValue;
                for (int row = -15; row <= 15; row++)
                for (int col = -23; col <= 23; col++)
                {
                    var candidate = new Vector2(col * .011f, row * .0105f);
                    if (Mathf.Abs(candidate.x) + reach > .305f || Mathf.Abs(candidate.y) + reach > .205f ||
                        occupied.Any(entry => Vector2.Distance(candidate, entry.point) < reach + entry.reach + .057f))
                        continue;
                    int displaced = 0;
                    float nearest = .17f;
                    foreach (var small in gravel)
                    {
                        if (small.displaced) continue;
                        float margin = Vector2.Distance(small.center, candidate) - small.radius - reach;
                        if (margin < .0032f)
                            displaced++;
                        else
                            nearest = Mathf.Min(nearest, margin);
                    }
                    // Keep the seat legible from the bank and retain visible near neighbours.
                    var offset = candidate - bankPockets[k];
                    float score = displaced + Mathf.Abs(nearest - .008f) * 18f
                        + 38f * Mathf.Abs(offset.x) + 152f * Mathf.Abs(offset.y);
                    if (score < bestScore)
                    {
                        bestScore = score;
                        point = candidate;
                    }
                }
                if (bestScore == float.MaxValue)
                    throw new InvalidDataException($"No open bed location for {Variants[k]}.");
                if (!bed.Raycast(new Ray(new Vector3(point.x,.2f,point.y), Vector3.down), out var hit, .5f))
                    throw new InvalidDataException($"Could not sample bed at ({point.x}, {point.y}) for {Variants[k]}.");

                var instance = (GameObject) PrefabUtility.InstantiatePrefab(prefabs[k], scene);
                instance.transform.SetParent(parent, true);
                var rotation = Quaternion.FromToRotation(Vector3.up, hit.normal) * Quaternion.Euler(0, orientations[k], 0);
                instance.transform.SetPositionAndRotation(hit.point - Vector3.up * (.0037f + .0007f * k), rotation);
                var lod0 = instance.GetComponentInChildren<MeshFilter>();
                Vector3[] posed = lod0.sharedMesh.vertices.Select(lod0.transform.TransformPoint).ToArray();
                int buried = 0;
                float deepest = 0;
                foreach (Vector3 vertex in posed)
                {
                    if (bed.Raycast(new Ray(vertex + Vector3.up * .20f, Vector3.down), out var floor, .38f))
                    {
                        float depth = floor.point.y - vertex.y;
                        if (depth > 0) buried++;
                        deepest = Mathf.Max(deepest, depth);
                    }
                }
                if (buried < 8)
                    throw new InvalidDataException($"{instance.name} has an unsupported foot.");

                int cleared = 0;
                float remainingGap = .17f;
                foreach (var small in gravel)
                {
                    if (small.displaced) continue;
                    float gap = Vector2.Distance(small.center, point) - small.radius - reach;
                    if (gap < .0032f)
                    {
                        cleared++;
                        small.displaced = true;
                    }
                    else
                    {
                        remainingGap = Mathf.Min(remainingGap, gap);
                    }
                }
                var section = SupportSection(instance.transform, posed, lod0.sharedMesh.triangles, bed);
                results.Add(new Placement
                {
                    variant = Variants[k], point_m = instance.transform.position, bed_normal = hit.normal,
                    orientation_deg = orientations[k], foreground_horizontal_margin_m = remainingGap,
                    deepest_burial_m = deepest, vertices_below_bed = buried, displaced_simple_clasts = cleared,
                    support_bed_m = section.bed_m, support_profile_m = section.profile_m,
                });
                occupied.Add((point, reach));
            }
            foreach (var group in meshes)
                SaveTrimmedBankMesh(group);
            return results.ToArray();
        }

        private static BankMesh ReadBankMesh(MeshFilter filter)
        {
            Mesh mesh = filter.sharedMesh;
            Vector3[] vertices = mesh.vertices.Select(filter.transform.TransformPoint).ToArray();
            int[] indices = mesh.triangles;
            var connected = Enumerable.Range(0, vertices.Length).ToArray();
            int RootOf(int index)
            {
                while (connected[index] != index)
                {
                    connected[index] = connected[connected[index]];
                    index = connected[index];
                }
                return index;
            }
            void Join(int a, int b) => connected[RootOf(a)] = RootOf(b);

            // FBX duplicates the lower chart seam. Weld only coincident positions for the
            // island analysis, leaving the original vertex data and UVs intact.
            var seen = new Dictionary<Vector3Int, int>();
            for (int i = 0; i < vertices.Length; i++)
            {
                Vector3Int key = Vector3Int.RoundToInt(vertices[i] * 1000000);
                if (seen.TryGetValue(key, out int shared))
                    Join(shared, i);
                else
                    seen.Add(key, i);
            }
            for (int i = 0; i < indices.Length; i += 3)
            {
                Join(indices[i], indices[i + 1]);
                Join(indices[i], indices[i + 2]);
            }
            var byVertex = new ClastIsland[vertices.Length];
            foreach (var group in Enumerable.Range(0, vertices.Length).GroupBy(RootOf))
            {
                Vector3 min = vertices[group.First()], max = min;
                foreach (int i in group)
                {
                    min = Vector3.Min(min, vertices[i]);
                    max = Vector3.Max(max, vertices[i]);
                }
                Vector3 center = .5f * (min + max);
                var island = new ClastIsland { center = new Vector2(center.x, center.z) };
                foreach (int i in group)
                {
                    var offset = vertices[i] - center;
                    island.radius = Mathf.Max(island.radius, new Vector2(offset.x, offset.z).magnitude);
                    byVertex[i] = island;
                }
            }
            return new BankMesh { filter = filter, indices = indices, vertexIslands = byVertex,
                islands = byVertex.Distinct().ToArray() };
        }

        private static void SaveTrimmedBankMesh(BankMesh group)
        {
            var triangles = new List<int>();
            for (int i = 0; i < group.indices.Length; i += 3)
            {
                if (group.vertexIslands[group.indices[i]].displaced)
                    continue;
                triangles.Add(group.indices[i]);
                triangles.Add(group.indices[i + 1]);
                triangles.Add(group.indices[i + 2]);
            }
            string path = $"{Root}/Validation/Geo081Bank_{group.filter.name}.asset";
            Mesh mesh = Object.Instantiate(group.filter.sharedMesh);
            mesh.name = Path.GetFileNameWithoutExtension(path);
            mesh.SetTriangles(triangles, 0, true);
            var existing = AssetDatabase.LoadAssetAtPath<Mesh>(path);
            if (existing)
            {
                EditorUtility.CopySerialized(mesh, existing);
                EditorUtility.SetDirty(existing);
                Object.DestroyImmediate(mesh);
                mesh = existing;
            }
            else
                AssetDatabase.CreateAsset(mesh, path);
            group.filter.sharedMesh = mesh;
        }

        private static (Vector2[] bed_m, Segment[] profile_m) SupportSection(
            Transform pebble, Vector3[] vertices, int[] indices, MeshCollider bed)
        {
            Vector3 center = pebble.position;
            Vector3 axis = Vector3.ProjectOnPlane(pebble.right, Vector3.up).normalized;
            Vector3 normal = Vector3.Cross(axis, Vector3.up).normalized;
            Vector2 ToSection(Vector3 v) => new(Vector3.Dot(axis, v - center), v.y - center.y);
            var section = new List<Segment>();
            var intersection = new Vector3[3];
            for (int i = 0; i < indices.Length; i += 3)
            {
                int count = 0;
                for (int edge = 0; edge < 3; edge++)
                {
                    Vector3 a = vertices[indices[i + edge]], b = vertices[indices[i + (edge + 1) % 3]];
                    float da = Vector3.Dot(normal, a - center), db = Vector3.Dot(normal, b - center);
                    if ((da > 0) != (db > 0))
                        intersection[count++] = Vector3.LerpUnclamped(a, b, da / (da - db));
                }
                if (count == 2)
                    section.Add(new Segment { start = ToSection(intersection[0]), end = ToSection(intersection[1]) });
            }
            var floor = new List<Vector2>();
            for (int i = -54; i <= 54; i++)
            {
                Vector3 point = center + axis * (i * .001f) + Vector3.up * .18f;
                if (bed.Raycast(new Ray(point, Vector3.down), out var hit, .38f))
                    floor.Add(ToSection(hit.point));
            }
            if (floor.Count < 20 || section.Count < 20)
                throw new InvalidDataException($"No reliable section across {pebble.name}.");
            return (floor.ToArray(), section.ToArray());
        }

        public static void Build()
        {
            string player = Argument("-geo081-player") ?? throw new ArgumentException("Supply -geo081-player.");
            var previousApi = PlayerSettings.GetGraphicsAPIs(BuildTarget.StandaloneWindows64);
            bool previousDefault = PlayerSettings.GetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64);
            bool previousTiming = PlayerSettings.enableFrameTimingStats;
            try
            {
                PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64, false);
                PlayerSettings.SetGraphicsAPIs(BuildTarget.StandaloneWindows64, new[] { GraphicsDeviceType.Direct3D12 });
                PlayerSettings.enableFrameTimingStats = true;
                Directory.CreateDirectory(Path.GetDirectoryName(player));
                var build = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { Lab }, locationPathName = player,
                    target = BuildTarget.StandaloneWindows64, options = BuildOptions.Development,
                });
                if (build.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException($"GEO-081 Player build {build.summary.result}.");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = previousTiming;
                PlayerSettings.SetGraphicsAPIs(BuildTarget.StandaloneWindows64, previousApi);
                PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64, previousDefault);
            }
        }

        private static string Argument(string name)
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int found = Array.IndexOf(args, name);
            return found >= 0 && found + 1 < args.Length ? args[found + 1] : null;
        }
    }
}
