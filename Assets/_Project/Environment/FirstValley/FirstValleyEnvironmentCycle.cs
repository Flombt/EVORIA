using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace Evoria.Environment
{
    [DisallowMultipleComponent]
    public sealed class FirstValleyEnvironmentCycle : MonoBehaviour
    {
        [Header("Clock")]
        [SerializeField, Range(0f, 24f)] private float startingHour = 16f;
        [SerializeField, Min(.1f)] private float dayLengthMinutes = 24f;
        [SerializeField, Range(0f, 1f)] private float startingWeatherPhase = .12f;
        [SerializeField, Min(.1f)] private float weatherLengthMinutes = 8f;
        [SerializeField, Range(0f, 360f)] private float windAzimuth = 38f;

        [Header("Scene")]
        [SerializeField] private Light sun;
        [SerializeField] private Light moon;
        [SerializeField] private Volume atmosphere;
        [SerializeField] private ParticleSystem rain;
        [SerializeField] private AudioSource rainAudio;
        [SerializeField] private AudioSource windAudio;
        [SerializeField] private Texture2D cloudMap;
        [SerializeField] private FirstValleyWaterMotion[] water;
        [SerializeField] private Renderer[] wetRocks;

        private static readonly int Smoothness = Shader.PropertyToID("_Smoothness");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private const float LightingInterval = .12f;

        private readonly List<WetSurface> surfaces = new List<WetSurface>();
        private MaterialPropertyBlock materialProperties;
        private Quaternion sunRotation;
        private float sunIntensity;
        private float sunTemperature;
        private LightShadows sunShadows;
        private LensFlareComponentSRP flare;
        private float flareIntensity;
        private float windVolume;
        private float weatherPhase;
        private float timeToLighting;
        private float lastWetness;

        private VolumeProfile previousProfile;
        private VolumeProfile runtimeProfile;
        private VisualEnvironment visual;
        private Fog fog;
        private Exposure exposure;
        private CloudLayer clouds;

        public float Hour { get; private set; }
        public float RainIntensity { get; private set; }
        public float Wetness { get; private set; }
        public Vector2 WindVelocity { get; private set; }

        public void Bind(Light daylight, Light moonlight, Volume volume, ParticleSystem rainfall,
            AudioSource rainLoop, AudioSource windLoop, Texture2D cloudsTexture, FirstValleyWaterMotion[] surfacesOfWater,
            Renderer[] surfacesOfRock)
        {
            sun = daylight;
            moon = moonlight;
            atmosphere = volume;
            rain = rainfall;
            rainAudio = rainLoop;
            windAudio = windLoop;
            cloudMap = cloudsTexture;
            water = surfacesOfWater;
            wetRocks = surfacesOfRock;
        }

        private void OnEnable()
        {
            if (sun == null || moon == null || atmosphere == null || atmosphere.sharedProfile == null || rain == null)
            {
                Debug.LogWarning("First Valley weather needs the scene lights, HDRP volume and rain emitter.", this);
                return;
            }

            sunRotation = sun.transform.rotation;
            sunIntensity = sun.intensity;
            sunTemperature = sun.colorTemperature;
            sunShadows = sun.shadows;
            flare = sun.GetComponent<LensFlareComponentSRP>();
            flareIntensity = flare != null ? flare.intensity : 0f;
            windVolume = windAudio != null ? windAudio.volume : 0f;
            Hour = Mathf.Repeat(startingHour, 24f);
            weatherPhase = Mathf.Repeat(startingWeatherPhase, 1f);
            Wetness = RainAt(weatherPhase);
            RainIntensity = Wetness;
            timeToLighting = 0f;
            lastWetness = -1f;

            CreateRuntimeProfile();
            CacheWetSurfaces();
            ApplyWeather(0f);
            ApplyLighting();
            timeToLighting = LightingInterval;
        }

        private void Update()
        {
            if (runtimeProfile == null)
                return;

            float dt = Time.deltaTime;
            Hour = Mathf.Repeat(Hour + dt * 24f / (60f * Mathf.Max(.1f, dayLengthMinutes)), 24f);
            weatherPhase = Mathf.Repeat(weatherPhase + dt / (60f * Mathf.Max(.1f, weatherLengthMinutes)), 1f);

            ApplyWeather(dt);
            timeToLighting -= dt;
            if (timeToLighting <= 0f)
            {
                ApplyLighting();
                timeToLighting = LightingInterval;
            }
        }

        private void OnDisable()
        {
            if (runtimeProfile == null)
                return;

            if (sun != null)
            {
                sun.transform.rotation = sunRotation;
                sun.intensity = sunIntensity;
                sun.colorTemperature = sunTemperature;
                sun.shadows = sunShadows;
            }
            if (moon != null)
                moon.enabled = false;
            if (flare != null)
                flare.intensity = flareIntensity;
            if (windAudio != null)
                windAudio.volume = windVolume;
            if (rainAudio != null)
                rainAudio.Stop();
            if (rain != null)
                rain.Stop(true, ParticleSystemStopBehavior.StopEmittingAndClear);

            SetWaterRain(0f);
            ApplyWetness(0f);
            surfaces.Clear();
            if (atmosphere != null && atmosphere.HasInstantiatedProfile() && atmosphere.profile == runtimeProfile)
                atmosphere.profile = previousProfile;
            foreach (var component in runtimeProfile.components)
                Destroy(component);
            Destroy(runtimeProfile);
            runtimeProfile = null;
        }

        private void CreateRuntimeProfile()
        {
            previousProfile = atmosphere.HasInstantiatedProfile() ? atmosphere.profile : null;
            var source = previousProfile != null ? previousProfile : atmosphere.sharedProfile;
            runtimeProfile = ScriptableObject.CreateInstance<VolumeProfile>();
            runtimeProfile.name = "First Valley dynamic atmosphere";
            foreach (var component in source.components)
            {
                if (component != null)
                    runtimeProfile.components.Add(Instantiate(component));
            }

            visual = GetOverride<VisualEnvironment>();
            visual.skyType.Override(SkySettings.GetUniqueID<PhysicallyBasedSky>());
            visual.skyAmbientMode.Override(SkyAmbientMode.Dynamic);
            var sky = GetOverride<PhysicallyBasedSky>();
            sky.updateMode.Override(EnvironmentUpdateMode.Realtime);
            sky.updatePeriod.Override(4f);

            fog = GetOverride<Fog>();
            fog.enabled.Override(true);
            fog.enableVolumetricFog.Override(true);
            exposure = GetOverride<Exposure>();
            exposure.mode.Override(ExposureMode.Fixed);
            clouds = GetOverride<CloudLayer>();
            if (cloudMap != null)
                clouds.layerA.cloudMap.Override(cloudMap);

            if (clouds.layerA.cloudMap.value != null)
            {
                visual.cloudType.Override(CloudSettings.GetUniqueID<CloudLayer>());
                clouds.layers.Override(CloudMapMode.Single);
                clouds.layerA.distortionMode.Override(CloudDistortionMode.Procedural);
                clouds.layerA.lighting.Override(false);
                clouds.layerA.castShadows.Override(false);
                clouds.resolution.Override(CloudResolution.CloudResolution512);
            }
            else
            {
                visual.cloudType.Override(0);
            }

            atmosphere.profile = runtimeProfile;
        }

        private T GetOverride<T>() where T : VolumeComponent
        {
            if (!runtimeProfile.TryGet(out T component))
                component = runtimeProfile.Add<T>(false);
            component.active = true;
            return component;
        }

        private void ApplyLighting()
        {
            float angle = (Hour - 6f) * 15f * Mathf.Deg2Rad;
            Vector3 east = new Vector3(-.819152f, 0f, -.573576f);
            Vector3 noon = new Vector3(.32899f, .819152f, -.469846f);
            Vector3 sunDirection = (Mathf.Cos(angle) * east + Mathf.Sin(angle) * noon).normalized;
            float daylight = Ramp(-.035f, .32f, sunDirection.y);
            float moonlight = Ramp(.015f, .32f, -sunDirection.y);
            float cover = CloudCoverAt(weatherPhase);

            sun.transform.rotation = Quaternion.LookRotation(-sunDirection, Vector3.up);
            sun.intensity = sunIntensity * daylight * Mathf.Lerp(1f, .32f, cover);
            sun.colorTemperature = Mathf.Lerp(3650f, 5550f, daylight);
            sun.shadows = daylight > .015f ? sunShadows : LightShadows.None;
            moon.transform.rotation = Quaternion.LookRotation(sunDirection, Vector3.up);
            moon.enabled = moonlight > .001f;
            moon.intensity = .30f * moonlight * Mathf.Lerp(1f, .4f, cover);

            if (flare != null)
                flare.intensity = flareIntensity * daylight * Mathf.Lerp(1f, .06f, cover);

            exposure.fixedExposure.Override(Mathf.Lerp(1.4f, 11.6f, Ramp(-.16f, .30f, sunDirection.y)) -
                                            cover * .65f);
            fog.meanFreePath.Override(Mathf.Lerp(380f, 76f, .36f * cover + .64f * RainIntensity));
            clouds.opacity.Override(Mathf.Lerp(.14f, .95f, cover));
            clouds.layerA.tint.Override(Color.Lerp(new Color(.18f, .22f, .32f),
                Color.Lerp(new Color(1f, .90f, .78f), new Color(.66f, .70f, .77f), cover), daylight));
        }

        private void ApplyWeather(float dt)
        {
            RainIntensity = RainAt(weatherPhase);
            float cover = CloudCoverAt(weatherPhase);
            Wetness = Mathf.MoveTowards(Wetness, RainIntensity,
                dt * (RainIntensity > Wetness ? .11f : .014f));
            float wind = Mathf.Lerp(1.3f, 6.4f, Mathf.Max(.55f * cover, RainIntensity));
            float radians = windAzimuth * Mathf.Deg2Rad;
            WindVelocity = wind * new Vector2(Mathf.Cos(radians), Mathf.Sin(radians));
            visual.windOrientation.Override(windAzimuth);
            visual.windSpeed.Override(wind * 3.6f);

            var emitter = rain.emission;
            emitter.rateOverTime = 900f * RainIntensity;
            var velocity = rain.velocityOverLifetime;
            velocity.x = WindVelocity.x;
            velocity.z = WindVelocity.y;
            if (!rain.isPlaying && RainIntensity > .001f)
                rain.Play();

            if (rainAudio != null && rainAudio.clip != null)
            {
                rainAudio.volume = .36f * RainIntensity;
                if (RainIntensity > .003f && !rainAudio.isPlaying)
                    rainAudio.Play();
                else if (RainIntensity <= .003f && rainAudio.isPlaying)
                    rainAudio.Stop();
            }
            if (windAudio != null)
                windAudio.volume = Mathf.Clamp01(windVolume * Mathf.Lerp(.72f, 1.75f, wind / 6.4f));

            SetWaterRain(RainIntensity);
            if (Mathf.Abs(lastWetness - Wetness) > .012f || (Wetness == 0f && lastWetness != 0f))
                ApplyWetness(Wetness);
        }

        private static float CloudCoverAt(float phase) =>
            Ramp(.16f, .36f, phase) * (1f - Ramp(.75f, .98f, phase));

        private static float RainAt(float phase) =>
            Ramp(.36f, .51f, phase) * (1f - Ramp(.63f, .79f, phase));

        private static float Ramp(float start, float end, float value)
        {
            float t = Mathf.InverseLerp(start, end, value);
            return t * t * (3f - 2f * t);
        }

        private void SetWaterRain(float intensity)
        {
            if (water == null)
                return;
            foreach (var surface in water)
            {
                if (surface != null)
                    surface.SetRainIntensity(intensity);
            }
        }

        private void CacheWetSurfaces()
        {
            surfaces.Clear();
            materialProperties ??= new MaterialPropertyBlock();
            if (wetRocks == null)
                return;
            foreach (var renderer in wetRocks)
            {
                if (renderer == null)
                    continue;
                var materials = renderer.sharedMaterials;
                for (int index = 0; index < materials.Length; index++)
                {
                    var material = materials[index];
                    if (material == null || !material.HasProperty(Smoothness) ||
                        !material.HasProperty(SmoothnessMin) || !material.HasProperty(SmoothnessMax))
                        continue;
                    renderer.GetPropertyBlock(materialProperties, index);
                    surfaces.Add(new WetSurface(renderer, index,
                        ReadOriginal(material, Smoothness), ReadOriginal(material, SmoothnessMin),
                        ReadOriginal(material, SmoothnessMax)));
                }
            }
        }

        private float ReadOriginal(Material material, int property) => materialProperties.HasFloat(property)
            ? materialProperties.GetFloat(property)
            : material.GetFloat(property);

        private void ApplyWetness(float amount)
        {
            lastWetness = amount;
            foreach (var surface in surfaces)
            {
                if (surface.Renderer == null)
                    continue;
                surface.Renderer.GetPropertyBlock(materialProperties, surface.Slot);
                materialProperties.SetFloat(Smoothness,
                    Mathf.Lerp(surface.Smoothness, Mathf.Max(.69f, surface.Smoothness), amount));
                materialProperties.SetFloat(SmoothnessMin,
                    Mathf.Lerp(surface.Minimum, Mathf.Max(.34f, surface.Minimum), amount));
                materialProperties.SetFloat(SmoothnessMax,
                    Mathf.Lerp(surface.Maximum, Mathf.Max(.85f, surface.Maximum), amount));
                surface.Renderer.SetPropertyBlock(materialProperties, surface.Slot);
            }
        }

        private readonly struct WetSurface
        {
            public readonly Renderer Renderer;
            public readonly int Slot;
            public readonly float Smoothness;
            public readonly float Minimum;
            public readonly float Maximum;

            public WetSurface(Renderer renderer, int slot, float smoothness, float minimum, float maximum)
            {
                Renderer = renderer;
                Slot = slot;
                Smoothness = smoothness;
                Minimum = minimum;
                Maximum = maximum;
            }
        }
    }
}
