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
    internal static class Geo077LaboratoryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Geology/RiverStones/GEO077";
        private const string Source = "ArtSource/Geology/GEO-077";
        private const string Clasts = Root + "/Models/SM_GEO077_Clasts.fbx";
        private const string Bank = Root + "/Models/SM_GEO077_BankPatch.fbx";
        private const string Prefab = Root + "/P_GEO077_BankPatch.prefab";
        private const string Lab = Root + "/Validation";
        private const string LabScene = Lab + "/Geo077Laboratory.unity";
        private const string Bed = "GEO077_Patch_Bed";
        private const string Hero = "GEO077_SubroundedFacet_LOD0";

        [Serializable] private sealed class Placement { public float max_intermediate_axis_m; }
        [Serializable] private sealed class Part
        {
            public string name;
            public Vector3 size_mm;
            public Vector3 pivot_m;
            public int triangles;
            public int uv_vertices;
            public int tangent_vertices;
        }
        [Serializable] private sealed class Inventory
        {
            public string unity;
            public string hdrp;
            public string prefabGuid;
            public Part[] clasts;
            public Part[] patchFbx;
            public Part[] prefab;
            public Part scaleCheck;
            public int colliders;
            public int nearRenderers;
            public int reliefRenderers;
            public string[] dependencies;
            public string[] importGuids;
        }

        [MenuItem("Evoria/Geology/GEO-077/Import and create laboratory")]
        public static void Create()
        {
            string placementFile = Source + "/PatchPlacement.json";
            if (!File.Exists(placementFile))
                throw new FileNotFoundException("Missing GEO-077 source placement inventory.", placementFile);
            float maxB = JsonUtility.FromJson<Placement>(File.ReadAllText(placementFile)).max_intermediate_axis_m;
            if (maxB < .016f || maxB >= .032f)
                throw new InvalidDataException("GEO-077 placement must use the 16–32 mm b-axis class.");

            foreach (string directory in new[] { Root + "/Materials", Lab })
                Directory.CreateDirectory(directory);
            AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
            string[] importPaths = new[] { Clasts, Bank }.Concat(Directory.GetFiles(Root + "/Textures", "*.png")
                .Select(x => x.Replace('\\', '/')).OrderBy(x => x, StringComparer.Ordinal)).ToArray();
            string[] guids = importPaths.Select(AssetDatabase.AssetPathToGUID).ToArray();
            ConfigureModel(Clasts);
            ConfigureModel(Bank);
            foreach (string path in importPaths.Skip(2))
                ConfigureTexture(path);

            var materials = new Dictionary<string, Material>
            {
                ["ClastsDry"] = Surface("M_GEO077_QuartzDry", "Clasts", 0f, .82f),
                ["ClastsDamp"] = Surface("M_GEO077_QuartzDamp", "Clasts", .5f, .82f),
                ["ClastsWet"] = Surface("M_GEO077_QuartzWet", "Clasts", 1f, .82f),
                ["Matrix"] = Surface("M_GEO077_BankMatrix", "Matrix", 0f, .74f),
                ["Relief"] = Surface("M_GEO077_BankRelief", "Relief", 0f, .83f),
            };
            var prefab = BuildPrefab(Load<GameObject>(Bank), materials, maxB);
            if (!File.Exists(LabScene) || Argument("-geo077-refresh-scene") == "yes")
                BuildScene(prefab, Load<GameObject>(Clasts), materials);
            AssetDatabase.SaveAssets();

            string prefabGuid = AssetDatabase.AssetPathToGUID(Prefab);
            AssetDatabase.ImportAsset(Clasts, ImportAssetOptions.ForceUpdate | ImportAssetOptions.ForceSynchronousImport);
            AssetDatabase.ImportAsset(Bank, ImportAssetOptions.ForceUpdate | ImportAssetOptions.ForceSynchronousImport);
            AssetDatabase.ImportAsset(Prefab, ImportAssetOptions.ForceUpdate | ImportAssetOptions.ForceSynchronousImport);
            if (!importPaths.Select(AssetDatabase.AssetPathToGUID).SequenceEqual(guids) ||
                AssetDatabase.AssetPathToGUID(Prefab) != prefabGuid)
                throw new InvalidOperationException("GEO-077 GUID changed on reimport.");

            prefab = Load<GameObject>(Prefab);
            var inventory = new Inventory
            {
                unity = Application.unityVersion,
                hdrp = UnityEditor.PackageManager.PackageInfo.FindForAssembly(typeof(HDRenderPipeline).Assembly).version,
                prefabGuid = prefabGuid,
                clasts = Measure(Load<GameObject>(Clasts)),
                patchFbx = Measure(Load<GameObject>(Bank)),
                prefab = Measure(prefab),
                scaleCheck = VerifyScale(),
                colliders = prefab.GetComponentsInChildren<Collider>(true).Length,
                nearRenderers = prefab.GetComponent<LODGroup>().GetLODs()[0].renderers.Length,
                reliefRenderers = prefab.GetComponent<LODGroup>().GetLODs()[1].renderers.Length,
                dependencies = AssetDatabase.GetDependencies(Prefab, true),
                importGuids = importPaths.Select(AssetDatabase.AssetPathToGUID).ToArray(),
            };
            Audit(inventory);
            string logPath = Argument("-geo077-inventory");
            if (logPath != null)
                File.WriteAllText(logPath, JsonUtility.ToJson(inventory, true));
            Debug.Log($"GEO-077 reimport verified under HDRP {inventory.hdrp}. Prefab {prefabGuid}.");
        }

        private static T Load<T>(string path) where T : Object =>
            AssetDatabase.LoadAssetAtPath<T>(path) ?? throw new FileNotFoundException(path);

        private static void ConfigureModel(string path)
        {
            var importer = (ModelImporter)AssetImporter.GetAtPath(path);
            importer.globalScale = 1f;
            importer.useFileScale = true;
            importer.bakeAxisConversion = true;
            importer.preserveHierarchy = true;
            importer.importNormals = ModelImporterNormals.Import;
            importer.importTangents = ModelImporterTangents.CalculateMikk;
            importer.meshCompression = ModelImporterMeshCompression.Off;
            importer.importAnimation = false;
            importer.importLights = false;
            importer.importCameras = false;
            importer.importVisibility = false;
            importer.materialImportMode = ModelImporterMaterialImportMode.None;
            importer.SaveAndReimport();
        }

        private static void ConfigureTexture(string path)
        {
            var importer = (TextureImporter)AssetImporter.GetAtPath(path);
            bool normal = path.EndsWith("_Normal.png", StringComparison.Ordinal);
            bool mask = path.EndsWith("_Mask.png", StringComparison.Ordinal);
            importer.textureType = normal ? TextureImporterType.NormalMap : TextureImporterType.Default;
            importer.sRGBTexture = !normal && !mask;
            importer.alphaSource = mask ? TextureImporterAlphaSource.FromInput : TextureImporterAlphaSource.None;
            importer.alphaIsTransparency = false;
            importer.mipmapEnabled = true;
            importer.streamingMipmaps = false;
            importer.wrapMode = TextureWrapMode.Clamp;
            importer.filterMode = FilterMode.Trilinear;
            importer.anisoLevel = 8;
            importer.maxTextureSize = 512;
            importer.textureCompression = TextureImporterCompression.CompressedHQ;
            importer.SetPlatformTextureSettings(new TextureImporterPlatformSettings
            {
                name = "Standalone",
                overridden = true,
                maxTextureSize = 512,
                format = normal ? TextureImporterFormat.BC5 : TextureImporterFormat.BC7,
                compressionQuality = 100,
            });
            importer.SaveAndReimport();
        }

        private static Material Surface(string name, string maps, float wetness, float normalStrength)
        {
            var material = MaterialAt(Root + "/Materials/" + name + ".mat");
            float tint = Mathf.LinearToGammaSpace(1f - .236f * wetness);
            material.SetColor("_BaseColor", new Color(tint, tint, tint, 1));
            foreach (var (property, key) in new[]
                     { ("_BaseColorMap", "BaseColor"), ("_NormalMap", "Normal"), ("_MaskMap", "Mask") })
                material.SetTexture(property, Load<Texture2D>($"{Root}/Textures/T_GEO077_{maps}_{key}.png"));
            material.SetFloat("_NormalScale", normalStrength);
            material.SetFloat("_Metallic", 0f);
            material.SetFloat("_CoatMask", 0f);
            material.SetFloat("_SmoothnessRemapMin", .236f * wetness);
            material.SetFloat("_SmoothnessRemapMax", 1f);
            material.SetFloat("_EnableGeometricSpecularAA", 1f);
            material.enableInstancing = true;
            HDMaterial.ValidateMaterial(material);
            EditorUtility.SetDirty(material);
            return material;
        }

        private static Material MaterialAt(string path)
        {
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material == null)
            {
                var shader = Shader.Find("HDRP/Lit") ?? throw new InvalidOperationException("HDRP/Lit unavailable.");
                material = new Material(shader);
                AssetDatabase.CreateAsset(material, path);
            }
            return material;
        }

        private static GameObject BuildPrefab(GameObject model, Dictionary<string, Material> materials, float maxB)
        {
            var preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var root = new GameObject("P_GEO077_BankPatch");
                SceneManager.MoveGameObjectToScene(root, preview);
                var lod0 = new GameObject("LOD0_Geometry").transform;
                lod0.SetParent(root.transform, false);
                var parts = model.GetComponentsInChildren<MeshFilter>(true).ToDictionary(x => x.name);
                var renderers = new List<Renderer> { AddMesh(lod0, parts[Bed], materials["Matrix"], "BankMatrix", false) };
                foreach (string state in new[] { "ClastsDry", "ClastsDamp", "ClastsWet" })
                    renderers.Add(AddMesh(lod0, parts["GEO077_Patch_" + state], materials[state], state, true));
                var relief = AddMesh(root.transform, parts[Bed], materials["Relief"], "LOD1_SurfaceRelief", false);
                float editorThreshold = 6f / 1080f * .62f / maxB;
                var group = root.AddComponent<LODGroup>();
                group.SetLODs(new[] { new LOD(editorThreshold, renderers.ToArray()), new LOD(.002f, new Renderer[] { relief }) });
                group.RecalculateBounds();

                var selector = new SerializedObject(root.AddComponent<Geo077PatchLod>());
                selector.FindProperty("maxIntermediateAxis").floatValue = maxB;
                selector.FindProperty("transitionPixels").floatValue = 6;
                Bounds bounds = relief.bounds;
                foreach (Renderer entry in renderers)
                    bounds.Encapsulate(entry.bounds);
                selector.FindProperty("patchBounds").boundsValue = bounds;
                selector.ApplyModifiedPropertiesWithoutUndo();
                return PrefabUtility.SaveAsPrefabAsset(root, Prefab) ?? throw new IOException("Saving GEO-077 prefab failed.");
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static MeshRenderer AddMesh(Transform parent, MeshFilter source, Material material, string name, bool castShadows)
        {
            var obj = new GameObject(name);
            if (parent != null)
                obj.transform.SetParent(parent, false);
            obj.transform.SetLocalPositionAndRotation(source.transform.position, source.transform.rotation);
            obj.transform.localScale = source.transform.lossyScale;
            obj.AddComponent<MeshFilter>().sharedMesh = source.sharedMesh;
            var renderer = obj.AddComponent<MeshRenderer>();
            renderer.sharedMaterial = material;
            renderer.shadowCastingMode = castShadows ? ShadowCastingMode.On : ShadowCastingMode.Off;
            return renderer;
        }

        private static void BuildScene(GameObject prefab, GameObject clasts, Dictionary<string, Material> materials)
        {
            var previous = SceneManager.GetActiveScene();
            bool additive = !Application.isBatchMode;
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, additive ? NewSceneMode.Additive : NewSceneMode.Single);
            SceneManager.SetActiveScene(scene);
            try
            {
                var patch = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                var ground = Box("Laboratory Substrate 30m", new Vector3(0, -.076f, 0), new Vector3(30, .12f, 30),
                    TestMaterial("M_GEO077_LaboratoryGround", new Color(.40f, .365f, .317f)));
                ground.GetComponent<MeshRenderer>().shadowCastingMode = ShadowCastingMode.Off;
                var nearBed = patch.transform.Find("LOD0_Geometry/BankMatrix").GetComponent<MeshFilter>();
                var baseline = AddMesh(null, nearBed, materials["Matrix"], "Unpopulated Patch Matrix", false).gameObject;
                baseline.SetActive(false);

                var land = new GameObject("Bank Surface Collider");
                land.transform.SetPositionAndRotation(nearBed.transform.position, nearBed.transform.rotation);
                land.transform.localScale = nearBed.transform.lossyScale;
                land.AddComponent<MeshCollider>().sharedMesh = nearBed.sharedMesh;

                var ruler = new GameObject("RG-11 Scale Fixtures");
                var plateMat = TestMaterial("M_GEO077_LaboratoryScale", new Color(.78f, .78f, .76f));
                var ink = TestMaterial("M_GEO077_LaboratoryMarkings", new Color(.12f, .11f, .10f));
                var coupon = Box("Isolated material coupon", new Vector3(0, -.008f, 0), new Vector3(.26f, .016f, .18f), plateMat);
                Object.DestroyImmediate(coupon.GetComponent<BoxCollider>());
                coupon.SetActive(false);
                Box("One metre beam", new Vector3(.50f, .008f, .075f), new Vector3(1f, .016f, .026f), plateMat, ruler.transform);
                for (int i = 0; i <= 10; i++)
                    Box($"Meter tick {i}", new Vector3(i * .1f, .0165f, .071f), new Vector3(.003f, .001f, .015f), ink, ruler.transform);
                Box("50 mm ruler", new Vector3(0, .0005f, -.024f), new Vector3(.051f, .001f, .005f), plateMat, ruler.transform);
                for (int i = 0; i <= 50; i++)
                {
                    float tick = i % 10 == 0 ? .0032f : i % 5 == 0 ? .0024f : .0015f;
                    Box($"Millimetre tick {i}", new Vector3((i - 25) * .001f, .0011f, -.023f),
                        new Vector3(.00016f, .00015f, tick), ink, ruler.transform);
                }
                ruler.SetActive(false);
                var hero = AddMesh(null, clasts.GetComponentsInChildren<MeshFilter>().Single(x => x.name == Hero),
                    materials["ClastsDry"], "RG-08 / RG-11 Reference", true).gameObject;
                hero.SetActive(false);

                var camera = new GameObject("GEO-077 Inspection Camera", typeof(Camera), typeof(HDAdditionalCameraData)).GetComponent<Camera>();
                camera.tag = "MainCamera";
                camera.nearClipPlane = .004f;
                camera.farClipPlane = 70;
                camera.fieldOfView = 51;
                camera.transform.SetPositionAndRotation(new Vector3(.07f, .42f, -.52f),
                    Quaternion.LookRotation(new Vector3(-.07f, -.415f, .52f)));
                var hdCamera = camera.GetComponent<HDAdditionalCameraData>();
                hdCamera.clearColorMode = HDAdditionalCameraData.ClearColorMode.Color;
                hdCamera.backgroundColorHDR = new Color(.138f, .155f, .173f, 1f);
                hdCamera.antialiasing = HDAdditionalCameraData.AntialiasingMode.SubpixelMorphologicalAntiAliasing;
                hdCamera.customRenderingSettings = true;
                hdCamera.allowDynamicResolution = false;
                foreach (FrameSettingsField field in new[] { FrameSettingsField.Water, FrameSettingsField.Refraction,
                                                              FrameSettingsField.TransparentObjects })
                {
                    hdCamera.renderingPathCustomFrameSettings.SetEnabled(field, true);
                    hdCamera.renderingPathCustomFrameSettingsOverrideMask.mask[(uint)field] = true;
                }

                var profile = LaboratoryVolume();
                var volume = new GameObject("GEO-077 Fixed Exposure", typeof(Volume)).GetComponent<Volume>();
                volume.isGlobal = true;
                volume.priority = 50;
                volume.sharedProfile = profile;
                Light key = Directional("Neutral key", 51, -43, 29000, true);
                Directional("Broad fill", 54, 126, 6800, false);

                var water = new GameObject("HDRP Water / injected level", typeof(WaterSurface)).GetComponent<WaterSurface>();
                water.surfaceType = WaterSurfaceType.Pool;
                water.geometryType = WaterGeometryType.Quad;
                water.transform.localScale = new Vector3(1.48f, 1, 1.20f);
                water.transform.position = new Vector3(0, .011f, -.04f);
                water.absorptionDistance = 13f;
                water.maxRefractionDistance = .20f;
                water.refractionColor = new Color(.70f, .84f, .89f);
                water.scatteringColor = new Color(.06f, .13f, .13f);
                water.startSmoothness = .89f;
                water.endSmoothness = .85f;
                water.ripplesWindSpeed = 1.6f;
                water.ripplesChaos = .24f;
                water.caustics = false;
                water.tessellation = false;
                water.gameObject.SetActive(false);

                var run = new GameObject("GEO-077 Laboratory Runner").AddComponent<Geo077LaboratoryRun>();
                run.inspectionCamera = camera;
                run.patch = patch;
                run.baselineMatrix = baseline;
                run.scaleRig = ruler;
                run.heroSupport = coupon;
                run.hero = hero;
                run.dry = materials["ClastsDry"];
                run.wet = materials["ClastsWet"];
                run.key = key;
                run.water = water;
                EditorSceneManager.SaveScene(scene, LabScene);
            }
            finally
            {
                if (previous.IsValid() && previous.isLoaded)
                    SceneManager.SetActiveScene(previous);
                if (additive)
                    EditorSceneManager.CloseScene(scene, true);
            }
        }

        private static VolumeProfile LaboratoryVolume()
        {
            const string path = Lab + "/VP_GEO077_Laboratory.asset";
            var profile = AssetDatabase.LoadAssetAtPath<VolumeProfile>(path);
            if (profile == null)
            {
                profile = ScriptableObject.CreateInstance<VolumeProfile>();
                AssetDatabase.CreateAsset(profile, path);
            }
            var exposure = Setting<Exposure>(profile);
            exposure.mode.Override(ExposureMode.Fixed);
            exposure.fixedExposure.Override(12.5f);
            var tonemap = Setting<Tonemapping>(profile);
            tonemap.mode.Override(TonemappingMode.Neutral);
            var visual = Setting<VisualEnvironment>(profile);
            visual.skyType.Override((int)SkyType.Gradient);
            visual.skyAmbientMode.Override(SkyAmbientMode.Dynamic);
            var sky = Setting<GradientSky>(profile);
            sky.top.Override(new Color(.37f, .48f, .55f));
            sky.middle.Override(new Color(.54f, .59f, .62f));
            sky.bottom.Override(new Color(.39f, .38f, .36f));
            sky.exposure.Override(1.4f);
            EditorUtility.SetDirty(profile);
            return profile;
        }

        private static T Setting<T>(VolumeProfile profile) where T : VolumeComponent
        {
            if (profile.TryGet(out T setting))
                return setting;
            setting = profile.Add<T>(true);
            AssetDatabase.AddObjectToAsset(setting, profile);
            return setting;
        }

        private static Light Directional(string name, float altitude, float yaw, float lux, bool shadows)
        {
            var light = new GameObject(name, typeof(Light), typeof(HDAdditionalLightData)).GetComponent<Light>();
            light.type = LightType.Directional;
            light.lightUnit = LightUnit.Lux;
            light.intensity = lux;
            light.shadows = shadows ? LightShadows.Soft : LightShadows.None;
            light.transform.rotation = Quaternion.Euler(altitude, yaw, 0);
            return light;
        }

        private static Material TestMaterial(string name, Color color)
        {
            var material = MaterialAt(Lab + "/" + name + ".mat");
            material.SetColor("_BaseColor", color);
            material.SetFloat("_Smoothness", .15f);
            HDMaterial.ValidateMaterial(material);
            EditorUtility.SetDirty(material);
            return material;
        }

        private static GameObject Box(string name, Vector3 position, Vector3 scale, Material material, Transform parent = null)
        {
            var box = GameObject.CreatePrimitive(PrimitiveType.Cube);
            box.name = name;
            box.transform.SetParent(parent, false);
            box.transform.localPosition = position;
            box.transform.localScale = scale;
            box.GetComponent<MeshRenderer>().sharedMaterial = material;
            if (parent != null)
                Object.DestroyImmediate(box.GetComponent<BoxCollider>());
            return box;
        }

        private static Part[] Measure(GameObject asset)
        {
            var preview = EditorSceneManager.NewPreviewScene();
            try
            {
                var instance = (GameObject)PrefabUtility.InstantiatePrefab(asset, preview);
                if (instance.GetComponentInChildren<Camera>(true) || instance.GetComponentInChildren<Light>(true))
                    throw new InvalidDataException($"Studio camera or light in {asset.name}");
                return instance.GetComponentsInChildren<MeshFilter>(true).Select(x =>
                {
                    var mesh = x.sharedMesh;
                    int triangles = Enumerable.Range(0, mesh.subMeshCount).Sum(i => (int)mesh.GetIndexCount(i)) / 3;
                    var size = x.GetComponent<MeshRenderer>().bounds.size * 1000;
                    return new Part { name = x.name, size_mm = size, pivot_m = x.transform.position,
                        triangles = triangles, uv_vertices = mesh.uv.Length, tangent_vertices = mesh.tangents.Length };
                }).OrderBy(x => x.name, StringComparer.Ordinal).ToArray();
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(preview);
            }
        }

        private static Part VerifyScale()
        {
            const string check = "Assets/__Geo077MetricWitness.fbx";
            if (File.Exists(check))
                throw new IOException("Temporary scale witness path is already occupied.");
            File.Copy(Source + "/ScaleCheck_1m.fbx", check);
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

        private static void Audit(Inventory inventory)
        {
            var names = new[] { Hero, "GEO077_WornStout_LOD0", "GEO077_QuartzRich_LOD0" };
            var sizes = new[] { new Vector3(38, 17, 25), new Vector3(34, 21, 28), new Vector3(41, 17, 26) };
            if (inventory.clasts.Length != 3 || inventory.patchFbx.Length != 4 || inventory.prefab.Length != 5)
                throw new InvalidDataException("Export whitelist or prefab renderer count changed.");
            for (int i = 0; i < names.Length; ++i)
            {
                var item = inventory.clasts.Single(x => x.name == names[i]);
                if (Vector3.Distance(item.size_mm, sizes[i]) > .12f || item.pivot_m.sqrMagnitude > .00000001f)
                    throw new InvalidDataException($"{item.name}: Unity size {item.size_mm} mm or pivot {item.pivot_m} out of tolerance.");
            }
            if (Vector3.Distance(inventory.scaleCheck.size_mm, new Vector3(1000, 170, 310)) > .2f)
                throw new InvalidDataException("The 1 m asymmetric witness changed scale or orientation.");
            if (inventory.clasts.Concat(inventory.patchFbx).Any(x => x.uv_vertices == 0 || x.uv_vertices != x.tangent_vertices) ||
                inventory.colliders != 0 || inventory.nearRenderers != 4 || inventory.reliefRenderers != 1)
                throw new InvalidDataException("GEO-077 UV/tangents, collision or LOD validation failed.");
        }

        public static void Build()
        {
            string player = Argument("-geo077-player") ?? throw new ArgumentException("Supply -geo077-player.");
            var oldApis = PlayerSettings.GetGraphicsAPIs(BuildTarget.StandaloneWindows64);
            bool oldDefault = PlayerSettings.GetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64);
            bool oldTiming = PlayerSettings.enableFrameTimingStats;
            try
            {
                PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64, false);
                PlayerSettings.SetGraphicsAPIs(BuildTarget.StandaloneWindows64, new[] { GraphicsDeviceType.Direct3D12 });
                PlayerSettings.enableFrameTimingStats = true;
                Directory.CreateDirectory(Path.GetDirectoryName(player));
                var result = BuildPipeline.BuildPlayer(new BuildPlayerOptions
                {
                    scenes = new[] { LabScene },
                    locationPathName = player,
                    target = BuildTarget.StandaloneWindows64,
                    options = BuildOptions.Development,
                });
                if (result.summary.result != BuildResult.Succeeded)
                    throw new InvalidOperationException($"GEO-077 player build {result.summary.result}");
            }
            finally
            {
                PlayerSettings.enableFrameTimingStats = oldTiming;
                PlayerSettings.SetGraphicsAPIs(BuildTarget.StandaloneWindows64, oldApis);
                PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64, oldDefault);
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
