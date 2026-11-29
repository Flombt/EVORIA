using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text.RegularExpressions;
using Evoria.Exploration;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;

namespace Evoria.Environment.Editor
{
    public static class FirstValleySetup
    {
        internal const string Art = "Assets/_Project/Environment/FirstValley";
        internal const string Output = Art + "/Unity";
        private const string Audio = "Assets/_Project/Audio/FirstValley";
        internal const string ScenePath = "Assets/_Project/Scenes/L_FirstValley.unity";
        private const string ExplorationRigPrefab = "Assets/_Project/Resources/ExplorationRig.prefab";
        private const string SunPrefab = "Assets/_Project/Settings/ValleySun.prefab";
        private const string FoundationProfile = "Assets/_Project/Settings/PrototypeValleyVolume.asset";
        private const string Panorama = Art + "/Sky/FirstValleyLateAfternoon.hdr";
        private const string Menu = "EVORIA/First Valley/Create or open HDRP scene";
        private static readonly Regex InstanceSuffix = new Regex("(?:[._][0-9]+)+$");

        [Serializable]
        private sealed class Palette
        {
            public Surface[] entries;
        }

        [Serializable]
        private sealed class Surface
        {
            public string name;
            public float[] srgb;
            public float roughness;
            public string textures;
            public bool doubleSided;
        }

        [MenuItem(Menu, true)]
        private static bool CanCreateScene() => !EditorApplication.isPlayingOrWillChangePlaymode;

        [MenuItem(Menu)]
        public static void CreateScene() => PrepareScene();

        internal static Scene PrepareScene()
        {
            if (!(GraphicsSettings.currentRenderPipeline is HDRenderPipelineAsset))
                throw new InvalidOperationException("Open EVORIA with its HDRP render pipeline active.");

            if (AssetDatabase.LoadAssetAtPath<SceneAsset>(ScenePath) != null)
            {
                if (!OpenValleyForPlay())
                    return default;

                var existing = SceneManager.GetSceneByPath(ScenePath);
                UpdateExistingValley(existing);
                return existing;
            }

            var untitled = Enumerable.Range(0, SceneManager.sceneCount).Select(SceneManager.GetSceneAt)
                .Where(scene => scene.isLoaded && string.IsNullOrEmpty(scene.path)).ToArray();
            var modified = untitled.Where(scene => scene.isDirty).ToArray();
            if (modified.Length > 0)
            {
                if (Application.isBatchMode)
                    throw new InvalidOperationException("Save the modified untitled scenes before generating First Valley.");
                if (!EditorSceneManager.SaveModifiedScenesIfUserWantsTo(modified))
                    return default;
            }

            var assembly = Load<GameObject>(Art + "/FirstValleyAssembly.fbx");
            var palette = JsonUtility.FromJson<Palette>(Load<TextAsset>(Art + "/Editor/FirstValleyPalette.json").text);
            var sky = ImportSky();
            var shader = Require(Shader.Find("HDRP/Lit"), "HDRP/Lit");
            if (!AssetDatabase.IsValidFolder(Output))
                AssetDatabase.CreateFolder(Art, "Unity");

            var previousScene = SceneManager.GetActiveScene();
            bool replaceUntitled = SceneManager.sceneCount == 1 && string.IsNullOrEmpty(previousScene.path);
            var untitledSetup = previousScene.rootCount == 0 ? NewSceneSetup.EmptyScene : NewSceneSetup.DefaultGameObjects;
            if (!replaceUntitled)
            {
                foreach (var pending in untitled)
                    if (pending.isLoaded && string.IsNullOrEmpty(pending.path))
                        EditorSceneManager.CloseScene(pending, true);
                previousScene = SceneManager.GetActiveScene();
            }

            Scene scene = default;
            bool saved = false;
            try
            {
                var mode = replaceUntitled ? NewSceneMode.Single : NewSceneMode.Additive;
                scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, mode);
                SceneManager.SetActiveScene(scene);
                var rigObject = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(ExplorationRigPrefab), scene);
                var rig = Require(rigObject.GetComponent<ExplorationCamera>(), "Exploration Rig camera controller");
                var sunObject = (GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(SunPrefab), scene);
                var sun = Require(sunObject.GetComponent<Light>(), "Valley sun");
                sun.transform.rotation = Quaternion.Euler(22f, 235f, 0f);
                RenderSettings.sun = sun;

                var camera = Require(rig.GetComponentInChildren<Camera>(true), "Foundation camera");
                camera.farClipPlane = 650f;
                var volume = new GameObject("First Valley HDRP volume").AddComponent<Volume>();
                volume.isGlobal = true;
                volume.sharedProfile = CreateSkyProfile(sky);

                var valley = (GameObject)PrefabUtility.InstantiatePrefab(assembly, scene);
                valley.name = "First Valley environment";
                PrefabUtility.UnpackPrefabInstance(valley, PrefabUnpackMode.Completely, InteractionMode.AutomatedAction);
                var terrain = AdaptEnvironment(valley, shader, palette.entries);
                var basinRenderer = FindRenderer(valley, "BasinSurface");
                FirstValleyUltraRendering.Apply(scene, camera, sun, volume, valley, basinRenderer);
                FirstValleyWaterSetup.Bind(valley, rig.GetComponent<CharacterController>(), camera, volume);
                var basin = basinRenderer.bounds;
                SetSpawn(rig.transform, terrain, basin, valley.GetComponentsInChildren<Collider>());
                AddAmbience(basin, terrain.bounds);
                FirstValleyWeatherSetup.Bind(scene, rig.gameObject, sun, volume, valley, basinRenderer);
                ValleyAssetPack.Populate(scene, terrain, basin, FindRenderer(valley, "RiverSurface").bounds);
                FirstValleyLocomotionSetup.Bind(scene, rig, valley, terrain);
                FirstValleyGrassSetup.Bind(scene, valley, rig, terrain);

                AssetDatabase.SaveAssets();
                if (!EditorSceneManager.SaveScene(scene, ScenePath))
                    throw new IOException($"Could not save {ScenePath}.");
                saved = true;
                Debug.Log($"First Valley HDRP scene created at {ScenePath}.");
            }
            finally
            {
                if (!saved && scene.IsValid() && scene.isLoaded)
                {
                    if (replaceUntitled)
                        EditorSceneManager.NewScene(untitledSetup, NewSceneMode.Single);
                    else
                        EditorSceneManager.CloseScene(scene, true);
                }
                if (!saved && previousScene.IsValid() && previousScene.isLoaded)
                    SceneManager.SetActiveScene(previousScene);
            }

            if (!Application.isBatchMode && !OpenValleyForPlay() && scene.isLoaded)
            {
                EditorSceneManager.CloseScene(scene, true);
                if (previousScene.IsValid() && previousScene.isLoaded)
                    SceneManager.SetActiveScene(previousScene);
                return default;
            }
            return SceneManager.GetSceneByPath(ScenePath);
        }

        private static bool OpenValleyForPlay()
        {
            if (Application.isBatchMode)
            {
                var valley = SceneManager.GetSceneByPath(ScenePath);
                if (!valley.isLoaded)
                    EditorSceneManager.OpenScene(ScenePath, OpenSceneMode.Additive);
                return true;
            }
            if (SceneManager.sceneCount == 1 && SceneManager.GetActiveScene().path == ScenePath)
                return true;
            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
                return false;
            EditorSceneManager.OpenScene(ScenePath, OpenSceneMode.Single);
            return true;
        }

        private static void UpdateExistingValley(Scene scene)
        {
            var roots = scene.GetRootGameObjects();
            var valley = Require(roots.FirstOrDefault(root => root.name == "First Valley environment"), "First Valley environment");
            var rig = Require(roots.Select(root => root.GetComponent<ExplorationCamera>()).FirstOrDefault(component => component != null),
                "exploration rig");
            var camera = Require(rig.GetComponentInChildren<Camera>(true), "exploration camera");
            var sun = Require(roots.Select(root => root.GetComponent<Light>())
                .FirstOrDefault(light => light != null && light.type == LightType.Directional), "valley sun");
            var sky = Require(roots.FirstOrDefault(root => root.name == "First Valley HDRP volume")?.GetComponent<Volume>(), "valley sky");
            var basin = FindRenderer(valley, "BasinSurface");
            var stream = FindRenderer(valley, "RiverSurface");
            var terrain = Require(FindRenderer(valley, "ValleyTerrain").GetComponent<MeshCollider>(), "valley ground collider");
            bool changed = ValleyAssetPack.Populate(scene, terrain, basin.bounds, stream.bounds);

            if (!roots.Any(root => root.GetComponent<PlanarReflectionProbe>() != null))
            {
                FirstValleyUltraRendering.Apply(scene, camera, sun, sky, valley, basin);
                changed = true;
            }
            var cycle = roots.Select(root => root.GetComponent<FirstValleyEnvironmentCycle>())
                .FirstOrDefault(component => component != null);
            var basinMotion = basin.GetComponent<FirstValleyWaterMotion>();
            var streamMotion = stream.GetComponent<FirstValleyWaterMotion>();
            bool addWater = basinMotion?.IsConfigured != true || streamMotion?.IsConfigured != true;
            if (addWater)
            {
                FirstValleyWaterSetup.Bind(valley, rig.GetComponent<CharacterController>(), camera, sky);
                changed = true;
            }
            else if (!basinMotion.HasEntryAudio || !streamMotion.HasEntryAudio)
            {
                changed |= FirstValleyWaterSetup.BindEntryAudio(rig.transform, valley);
            }
            if (cycle == null || addWater)
            {
                FirstValleyWeatherSetup.Bind(scene, rig.gameObject, sun, sky, valley, basin);
                changed = true;
            }
            changed |= FirstValleyLocomotionSetup.Bind(scene, rig, valley, terrain);
            changed |= FirstValleyGrassSetup.Bind(scene, valley, rig, terrain);
            if (!changed)
                return;

            AssetDatabase.SaveAssets();
            EditorSceneManager.MarkSceneDirty(scene);
            if (Application.isBatchMode && !EditorSceneManager.SaveScene(scene))
                throw new IOException($"Could not save {ScenePath}.");
        }

        private static Cubemap ImportSky()
        {
            var importer = Require(AssetImporter.GetAtPath(Panorama) as TextureImporter, Panorama);
            var settings = new TextureImporterSettings();
            importer.ReadTextureSettings(settings);
            if (settings.textureShape != TextureImporterShape.TextureCube ||
                settings.generateCubemap != TextureImporterGenerateCubemap.AutoCubemap ||
                settings.sRGBTexture || !settings.mipmapEnabled ||
                importer.textureCompression != TextureImporterCompression.Uncompressed)
            {
                settings.textureShape = TextureImporterShape.TextureCube;
                settings.generateCubemap = TextureImporterGenerateCubemap.AutoCubemap;
                settings.sRGBTexture = false;
                settings.mipmapEnabled = true;
                importer.SetTextureSettings(settings);
                importer.textureCompression = TextureImporterCompression.Uncompressed;
                importer.maxTextureSize = 2048;
                importer.SaveAndReimport();
            }
            return Load<Cubemap>(Panorama);
        }

        private static VolumeProfile CreateSkyProfile(Cubemap cube)
        {
            string path = Output + "/FirstValleyHDRP.asset";
            var profile = AssetDatabase.LoadAssetAtPath<VolumeProfile>(path);
            if (profile != null && profile.TryGet(out HDRISky current) && current.hdriSky.value == cube)
                return profile;
            if (profile == null)
            {
                if (!AssetDatabase.CopyAsset(FoundationProfile, path))
                    throw new IOException($"Could not copy {FoundationProfile}.");
                profile = Load<VolumeProfile>(path);
            }

            var visual = GetVolumeOverride<VisualEnvironment>(profile);
            visual.skyType.Override(SkySettings.GetUniqueID<HDRISky>());
            visual.skyAmbientMode.Override(SkyAmbientMode.Dynamic);

            var hdr = GetVolumeOverride<HDRISky>(profile);
            hdr.hdriSky.Override(cube);
            hdr.skyIntensityMode.Override(SkyIntensityMode.Multiplier);
            hdr.multiplier.Override(1f);
            hdr.updateMode.Override(EnvironmentUpdateMode.OnChanged);
            hdr.includeSunInBaking.Override(false);
            EditorUtility.SetDirty(visual);
            EditorUtility.SetDirty(hdr);
            EditorUtility.SetDirty(profile);
            return profile;
        }

        internal static T GetVolumeOverride<T>(VolumeProfile profile) where T : VolumeComponent
        {
            if (profile.TryGet(out T component))
                return component;
            component = profile.Add<T>(false);
            AssetDatabase.AddObjectToAsset(component, profile);
            return component;
        }

        private static MeshCollider AdaptEnvironment(GameObject valley, Shader shader, IEnumerable<Surface> palette)
        {
            var surfaces = palette.ToDictionary(surface => surface.name, StringComparer.Ordinal);
            var materials = new Dictionary<string, Material>(StringComparer.Ordinal);
            var treeMeshes = new Dictionary<Mesh, Mesh[]>();
            foreach (var renderer in valley.GetComponentsInChildren<MeshRenderer>(true))
            {
                var slots = renderer.sharedMaterials;
                int foliageSlots = 0;
                for (int i = 0; i < slots.Length; i++)
                {
                    var source = Require(slots[i], $"material slot {i} on {renderer.name}");
                    string key = OriginalAssetName(source.name);
                    if (!surfaces.TryGetValue(key, out var surface))
                        throw new InvalidDataException($"Unknown surface '{key}' on {renderer.name}.");
                    if (!materials.TryGetValue(key, out var material))
                    {
                        material = CreateMaterial(shader, surface);
                        materials.Add(key, material);
                    }
                    slots[i] = material;
                    if (key == "Needle" || key == "Leaf" || key == "LeafDark")
                        foliageSlots |= 1 << i;
                }
                renderer.sharedMaterials = slots;

                var filter = renderer.GetComponent<MeshFilter>();
                if (filter == null || filter.sharedMesh == null)
                    continue;

                string model = OriginalAssetName(renderer.name);
                switch (model)
                {
                    case "ValleyTerrain":
                        var meshCollider = renderer.gameObject.AddComponent<MeshCollider>();
                        meshCollider.sharedMesh = filter.sharedMesh;
                        break;
                    case "Pine":
                    case "Birch":
                    case "Oak":
                        AddTrunkCollider(renderer.gameObject, filter.sharedMesh.bounds);
                        FirstValleyTreeLods.Add(renderer, filter.sharedMesh, model, Output, foliageSlots, treeMeshes);
                        break;
                    case "GraniteBoulder":
                    case "MossyBoulder":
                    case "ShaleOutcrop":
                    case "FallenLog":
                    case "WeatheredStump":
                        var box = renderer.gameObject.AddComponent<BoxCollider>();
                        box.center = filter.sharedMesh.bounds.center;
                        box.size = filter.sharedMesh.bounds.size * .80f;
                        break;
                    case "BasinSurface":
                    case "RiverSurface":
                    case "StreamFoam":
                        renderer.shadowCastingMode = ShadowCastingMode.Off;
                        break;
                }
            }

            return Require(FindRenderer(valley, "ValleyTerrain").GetComponent<MeshCollider>(), "valley ground collider");
        }

        private static Material CreateMaterial(Shader shader, Surface surface)
        {
            string path = Output + "/M_" + surface.name + ".mat";
            var existing = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (existing != null)
                return existing;

            var material = new Material(shader) { enableInstancing = true };
            var color = new Color(surface.srgb[0], surface.srgb[1], surface.srgb[2]);
            if (!string.IsNullOrEmpty(surface.textures))
            {
                string prefix = Art + "/Materials/" + surface.textures;
                var baseMap = AssetDatabase.LoadAssetAtPath<Texture2D>(prefix + "_BaseColor.png");
                var normal = AssetDatabase.LoadAssetAtPath<Texture2D>(prefix + "_Normal.png");
                var mask = AssetDatabase.LoadAssetAtPath<Texture2D>(prefix + "_Mask.png");
                if (baseMap != null)
                {
                    material.SetTexture("_BaseColorMap", baseMap);
                    color = Color.white;
                }
                if (normal != null)
                    material.SetTexture("_NormalMap", normal);
                if (mask != null)
                {
                    material.SetTexture("_MaskMap", mask);
                    material.SetFloat("_SmoothnessRemapMin", 0f);
                    material.SetFloat("_SmoothnessRemapMax", 1f);
                }
            }

            if (surface.name == "Water")
            {
                color.a = .72f;
                material.SetFloat("_SurfaceType", 1f);
                material.SetFloat("_TransparentZWrite", 0f);
                material.SetFloat("_NormalScale", .24f);
                material.SetTextureScale("_BaseColorMap", new Vector2(8, 8));
                material.SetFloat("_DoubleSidedEnable", 1f);
            }
            else if (surface.doubleSided)
            {
                material.SetFloat("_DoubleSidedEnable", 1f);
            }
            material.SetColor("_BaseColor", color);
            material.SetFloat("_Smoothness", 1f - surface.roughness);
            HDMaterial.ValidateMaterial(material);
            AssetDatabase.CreateAsset(material, path);
            return material;
        }

        private static void AddTrunkCollider(GameObject tree, Bounds bounds)
        {
            var size = bounds.size;
            int axis = size.y >= size.x && size.y >= size.z ? 1 : size.x >= size.z ? 0 : 2;
            var collider = tree.AddComponent<CapsuleCollider>();
            collider.direction = axis;
            collider.radius = Mathf.Min(size[(axis + 1) % 3], size[(axis + 2) % 3]) * .042f;
            collider.height = Mathf.Max(collider.radius * 2f, size[axis] * .36f);
            var center = bounds.center;
            center[axis] = bounds.min[axis] + collider.height * .5f;
            collider.center = center;
        }

        internal static string OriginalAssetName(string name) => InstanceSuffix.Replace(name, "");

        internal static MeshRenderer FindRenderer(GameObject root, string model)
        {
            return Require(root.GetComponentsInChildren<MeshRenderer>(true)
                .FirstOrDefault(renderer => OriginalAssetName(renderer.name) == model), model);
        }

        private static void SetSpawn(Transform rig, MeshCollider ground, Bounds basin, Collider[] obstacles)
        {
            Physics.SyncTransforms();
            Vector3 inward = Vector3.ProjectOnPlane(ground.bounds.center - basin.center, Vector3.up).normalized;
            if (inward.sqrMagnitude < .1f)
                inward = Vector3.forward;
            Vector3 right = Vector3.Cross(Vector3.up, inward);
            for (int distance = 24; distance <= 62; distance += 5)
            {
                foreach (int side in new[] { 25, -25, 17, -17, 34, -34, 0 })
                {
                    var start = basin.center - inward * distance + right * side;
                    start.y = ground.bounds.max.y + 5f;
                    if (!ground.Raycast(new Ray(start, Vector3.down), out var hit, ground.bounds.size.y + 10f))
                        continue;
                    if (hit.normal.y < .85f || hit.point.y < basin.max.y + .4f)
                        continue;

                    var safe = new Bounds(hit.point + Vector3.up * .98f, new Vector3(1.25f,1.8f,1.25f));
                    if (obstacles.Any(other => other != ground && other.bounds.Intersects(safe)))
                        continue;

                    rig.position = hit.point + Vector3.up * .08f;
                    rig.rotation = Quaternion.LookRotation(Vector3.ProjectOnPlane(basin.center - hit.point, Vector3.up));
                    return;
                }
            }
            throw new InvalidOperationException("No clear, walkable spawn point was found near the basin.");
        }

        private static void AddAmbience(Bounds basin, Bounds ground)
        {
            var group = new GameObject("First Valley ambience");
            var inward = Vector3.ProjectOnPlane(ground.center - basin.center, Vector3.up).normalized;
            var side = Vector3.Cross(Vector3.up, inward);
            AddLoop(group.transform, "CanopyWind", basin.center, .14f, .15f, 8f, 95f);
            AddLoop(group.transform, "ShallowStream",
                basin.center + inward * 20f + Vector3.up, .32f, 1f, 6f, 60f);
            AddLoop(group.transform, "WoodlandBirds",
                basin.center + inward * 14f + side * 23f + Vector3.up * 6f, .20f, 1f, 6f, 80f);
        }

        private static void AddLoop(Transform root, string clip, Vector3 position, float volume,
            float spatialBlend, float near, float far)
        {
            var source = new GameObject(clip).AddComponent<AudioSource>();
            source.transform.SetParent(root);
            source.transform.position = position;
            source.clip = Load<AudioClip>(Audio + "/" + clip + ".wav");
            source.loop = true;
            source.playOnAwake = true;
            source.volume = volume;
            source.spatialBlend = spatialBlend;
            source.dopplerLevel = 0f;
            source.minDistance = near;
            source.maxDistance = far;
            source.rolloffMode = AudioRolloffMode.Linear;
        }

        internal static T GetOrAddComponent<T>(GameObject target) where T : Component =>
            target.TryGetComponent<T>(out var existing) ? existing : Undo.AddComponent<T>(target);

        private static T Load<T>(string path) where T : UnityEngine.Object
        {
            return Require(AssetDatabase.LoadAssetAtPath<T>(path), path);
        }

        private static T Require<T>(T asset, string label) where T : UnityEngine.Object
        {
            if (asset == null)
                throw new InvalidOperationException($"Missing {label}. Check the EVORIA assets and run git lfs pull.");
            return asset;
        }
    }
}
