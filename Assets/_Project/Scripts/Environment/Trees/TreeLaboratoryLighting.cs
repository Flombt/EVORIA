using System;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace Evoria.Trees
{
    public enum TreeLabCondition { Daylight, Dawn, Backlight, Overcast, WetSurfaces, Night, Dusk }

    [DisallowMultipleComponent]
    public sealed class TreeLaboratoryLighting : MonoBehaviour
    {
        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");

        [SerializeField] private Light keyLight;
        [SerializeField] private Volume skyVolume;
        [SerializeField] private Renderer[] barkRenderers;
        [SerializeField] private float frontAzimuth;
        [SerializeField] private TreeLabCondition startingCondition;

        private MaterialPropertyBlock wetSurface;
        public TreeLabCondition CurrentCondition { get; private set; }
        public event Action<TreeLabCondition> ConditionChanged;

        public void Configure(Light directionalLight, Volume volume, Renderer[] bark, float azimuth)
        {
            keyLight = directionalLight;
            skyVolume = volume;
            barkRenderers = bark;
            frontAzimuth = azimuth;
        }

        private void Awake() => SetCondition(startingCondition);

        internal void SetDirectionalShadows(bool enabled) => keyLight.shadows = enabled ? LightShadows.Soft : LightShadows.None;

        internal void SetInspectionExposure(float ev100)
        {
            if (skyVolume.profile.TryGet(out Exposure exposure))
                exposure.fixedExposure.Override(ev100);
        }

        private void Update()
        {
            var keyboard = Keyboard.current;
            if (keyboard == null)
                return;

            for (int i = 0; i <= (int)TreeLabCondition.Dusk; i++)
            {
                if (!keyboard[(Key)((int)Key.F1 + i)].wasPressedThisFrame)
                    continue;

                SetCondition((TreeLabCondition)i);
                break;
            }
        }

        public void SetCondition(TreeLabCondition condition)
        {
            var preset = condition switch
            {
                TreeLabCondition.Dawn => (8f, 65f, 14500f, 4100f, 10.0f, -0.45f),
                TreeLabCondition.Backlight => (28f, 166f, 59000f, 5650f, 12.25f, 0f),
                TreeLabCondition.Overcast => (51f, 10f, 4000f, 6750f, 10.1f, 0.8f),
                TreeLabCondition.WetSurfaces => (32f, -54f, 6500f, 6500f, 10.9f, 0.32f),
                TreeLabCondition.Night => (35f, -25f, 0.32f, 8000f, -1.0f, -16f),
                TreeLabCondition.Dusk => (4.8f, -62f, 8100f, 3450f, 9.75f, -0.75f),
                _ => (33f, -32f, 48000f, 5650f, 12.25f, 0f),
            };
            keyLight.transform.rotation = Quaternion.Euler(preset.Item1, frontAzimuth + 180f + preset.Item2, 0f);
            keyLight.intensity = preset.Item3;
            keyLight.useColorTemperature = true;
            keyLight.colorTemperature = preset.Item4;

            VolumeProfile profile = Application.isPlaying ? skyVolume.profile : skyVolume.sharedProfile;
            if (profile.TryGet(out Exposure exposure))
                exposure.fixedExposure.Override(preset.Item5);
            if (profile.TryGet(out PhysicallyBasedSky sky))
                sky.exposure.Override(preset.Item6);

            bool wet = condition == TreeLabCondition.WetSurfaces;
            wetSurface ??= new MaterialPropertyBlock();
            wetSurface.SetColor(BaseColor, new Color(0.63f, 0.61f, 0.58f, 1f));
            wetSurface.SetFloat(SmoothnessMin, 0.18f);
            wetSurface.SetFloat(SmoothnessMax, 0.79f);
            foreach (var renderer in barkRenderers)
                renderer.SetPropertyBlock(wet ? wetSurface : null, 0);
            CurrentCondition = condition;
            ConditionChanged?.Invoke(condition);
        }
    }
}
