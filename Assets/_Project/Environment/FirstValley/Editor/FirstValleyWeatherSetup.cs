using System;
using System.Linq;
using Evoria.Exploration;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;

namespace Evoria.Environment.Editor
{
    internal static class FirstValleyWeatherSetup
    {
        private const string Menu = "EVORIA/First Valley/Add or refresh day-night and weather";
        private const string UndoLabel = "Set up First Valley weather";
        private const string RainClip = "Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/" +
                                        "07_Ambiances_et_Faune/ambiance_pluie_boucle.wav";
        private const string DefaultCloudMap = "Packages/com.unity.render-pipelines.high-definition/" +
                                               "Runtime/RenderPipelineResources/Texture/DefaultCloudMap.png";
        private const string Output = FirstValleySetup.Output;

        [MenuItem(Menu, true)]
        private static bool CanBind()
        {
            return !EditorApplication.isPlayingOrWillChangePlaymode &&
                   SceneManager.GetActiveScene().path == FirstValleySetup.ScenePath;
        }

        [MenuItem(Menu)]
        private static void BindExistingScene()
        {
            var scene = SceneManager.GetActiveScene();
            var roots = scene.GetRootGameObjects();
            var rig = roots.FirstOrDefault(root => root.GetComponent<ExplorationCamera>() != null);
            var sun = RenderSettings.sun;
            var volume = roots.FirstOrDefault(root => root.name == "First Valley HDRP volume")?.GetComponent<Volume>();
            var valley = roots.FirstOrDefault(root => root.name == "First Valley environment");
            if (rig == null || sun == null || volume == null || valley == null)
                throw new InvalidOperationException("Generate L_FirstValley before adding its weather cycle.");

            Undo.IncrementCurrentGroup();
            int group = Undo.GetCurrentGroup();
            Undo.SetCurrentGroupName(UndoLabel);
            try
            {
                Bind(scene, rig, sun, volume, valley, FirstValleySetup.FindRenderer(valley, "BasinSurface"));
                EditorSceneManager.MarkSceneDirty(scene);
            }
            finally
            {
                Undo.CollapseUndoOperations(group);
            }
        }

        internal static void Bind(Scene scene, GameObject rig, Light sun, Volume volume,
            GameObject valley, MeshRenderer basin)
        {
            var controller = FindOrCreate(scene, null, "First Valley environment cycle");
            var cycle = controller.GetComponent<FirstValleyEnvironmentCycle>() ??
                        Undo.AddComponent<FirstValleyEnvironmentCycle>(controller);
            var moon = ConfigureMoon(scene, controller.transform);
            var rain = ConfigureRain(scene, rig.transform);
            var rainAudio = ConfigureRainSound(scene, controller.transform);
            var ambience = scene.GetRootGameObjects().FirstOrDefault(item => item.name == "First Valley ambience");
            var wind = ambience?.transform.Find("CanopyWind")?.GetComponent<AudioSource>();
            var cloudMap = AssetDatabase.LoadAssetAtPath<Texture2D>(DefaultCloudMap);

            var wetRocks = valley.GetComponentsInChildren<MeshRenderer>()
                .Where(renderer => IsRock(renderer.name))
                .OrderBy(renderer => HorizontalDistanceSquared(renderer.bounds.center, basin.bounds.center))
                .Take(24)
                .Cast<Renderer>()
                .ToArray();

            Undo.RecordObject(cycle, UndoLabel);
            cycle.Bind(sun, moon, volume, rain, rainAudio, wind, cloudMap,
                valley.GetComponentsInChildren<FirstValleyWaterMotion>(), wetRocks);
            EditorUtility.SetDirty(cycle);
        }

        private static Light ConfigureMoon(Scene scene, Transform parent)
        {
            var body = FindOrCreate(scene, parent, "Moon");
            var light = body.GetComponent<Light>();
            if (light != null)
                return light;

            light = Undo.AddComponent<Light>(body);
            light.type = LightType.Directional;
            light.lightUnit = LightUnit.Lux;
            light.intensity = 0f;
            light.color = new Color(.58f, .70f, .92f);
            light.shadows = LightShadows.None;

            var hdr = body.GetComponent<HDAdditionalLightData>() ??
                      Undo.AddComponent<HDAdditionalLightData>(body);
            hdr.angularDiameter = .52f;
            hdr.interactsWithSky = true;
            light.enabled = false;
            return light;
        }

        private static ParticleSystem ConfigureRain(Scene scene, Transform rig)
        {
            var go = FindOrCreate(scene, rig, "First Valley rainfall");
            var particles = go.GetComponent<ParticleSystem>();
            if (particles != null)
                return particles;

            go.transform.localPosition = new Vector3(0f, 11f, 0f);
            particles = Undo.AddComponent<ParticleSystem>(go);
            particles.Stop(true, ParticleSystemStopBehavior.StopEmittingAndClear);

            var main = particles.main;
            main.playOnAwake = false;
            main.loop = true;
            main.simulationSpace = ParticleSystemSimulationSpace.World;
            main.startLifetime = new ParticleSystem.MinMaxCurve(.72f, .98f);
            main.startSize = new ParticleSystem.MinMaxCurve(.019f, .036f);
            main.startSpeed = 0f;
            main.maxParticles = 1200;

            var emission = particles.emission;
            emission.enabled = true;
            emission.rateOverTime = 0f;

            var shape = particles.shape;
            shape.enabled = true;
            shape.shapeType = ParticleSystemShapeType.Box;
            shape.scale = new Vector3(22f, .5f, 22f);

            var velocity = particles.velocityOverLifetime;
            velocity.enabled = true;
            velocity.space = ParticleSystemSimulationSpace.World;
            velocity.x = 0f;
            velocity.y = -12f;
            velocity.z = 0f;

            var renderer = go.GetComponent<ParticleSystemRenderer>();
            renderer.sharedMaterial = LoadOrCreateRainMaterial();
            renderer.renderMode = ParticleSystemRenderMode.Stretch;
            renderer.lengthScale = 2.8f;
            renderer.velocityScale = .055f;
            renderer.cameraVelocityScale = 0f;
            renderer.shadowCastingMode = ShadowCastingMode.Off;
            renderer.receiveShadows = false;
            var waterLayer = LayerMask.NameToLayer("Water");
            if (waterLayer >= 0)
                go.layer = waterLayer;
            return particles;
        }

        private static Material LoadOrCreateRainMaterial()
        {
            string path = Output + "/M_ValleyRain.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material != null)
                return material;

            var shader = Shader.Find("HDRP/Unlit");
            if (shader == null)
                throw new InvalidOperationException("The First Valley rain requires HDRP/Unlit.");
            material = new Material(shader) { name = "M_ValleyRain" };
            material.SetFloat("_SurfaceType", 1f);
            material.SetFloat("_TransparentZWrite", 0f);
            material.SetColor("_UnlitColor", new Color(.62f, .74f, .86f, .34f));
            material.SetTexture("_UnlitColorMap", LoadOrCreateRainMask());
            HDMaterial.ValidateMaterial(material);
            AssetDatabase.CreateAsset(material, path);
            return material;
        }

        private static Texture2D LoadOrCreateRainMask()
        {
            string path = Output + "/ValleyRainMask.asset";
            var texture = AssetDatabase.LoadAssetAtPath<Texture2D>(path);
            if (texture != null)
                return texture;
            const int width = 8;
            const int height = 32;
            texture = new Texture2D(width, height, TextureFormat.RGBA32, true, true)
            {
                name = "ValleyRainMask",
                wrapMode = TextureWrapMode.Clamp,
                filterMode = FilterMode.Trilinear
            };
            var pixels = new Color32[width * height];
            for (int y = 0; y < height; y++)
            {
                float along = (y + .5f) / height;
                float tip = Mathf.SmoothStep(0f, 1f, Mathf.Min(along * 4f, (1f - along) * 4f));
                for (int x = 0; x < width; x++)
                {
                    float across = 1f - Mathf.Abs(2f * (x + .5f) / width - 1f);
                    byte opacity = (byte)Mathf.RoundToInt(255f * across * across * tip);
                    pixels[y * width + x] = new Color32(255, 255, 255, opacity);
                }
            }
            texture.SetPixels32(pixels);
            texture.Apply(true, true);
            AssetDatabase.CreateAsset(texture, path);
            return texture;
        }

        private static AudioSource ConfigureRainSound(Scene scene, Transform parent)
        {
            var go = FindOrCreate(scene, parent, "Rain ambience");
            var source = go.GetComponent<AudioSource>() ?? Undo.AddComponent<AudioSource>(go);
            Undo.RecordObject(source, UndoLabel);
            source.clip = AssetDatabase.LoadAssetAtPath<AudioClip>(RainClip);
            source.loop = true;
            source.playOnAwake = false;
            source.spatialBlend = 0f;
            return source;
        }

        private static bool IsRock(string renderer)
        {
            string source = FirstValleySetup.OriginalAssetName(renderer);
            return source == "GraniteBoulder" || source == "MossyBoulder" || source == "ShaleOutcrop" ||
                   source == "RiverPebbles";
        }

        private static float HorizontalDistanceSquared(Vector3 a, Vector3 b)
        {
            var difference = a - b;
            return difference.x * difference.x + difference.z * difference.z;
        }

        private static GameObject FindOrCreate(Scene scene, Transform parent, string name)
        {
            var found = parent == null
                ? scene.GetRootGameObjects().FirstOrDefault(root => root.name == name)
                : parent.Find(name)?.gameObject;
            if (found != null)
                return found;

            var go = new GameObject(name);
            if (go.scene != scene)
                SceneManager.MoveGameObjectToScene(go, scene);
            Undo.RegisterCreatedObjectUndo(go, UndoLabel);
            if (parent != null)
            {
                Undo.SetTransformParent(go.transform, parent, UndoLabel);
                go.transform.localPosition = Vector3.zero;
                go.transform.localRotation = Quaternion.identity;
            }
            return go;
        }
    }
}
