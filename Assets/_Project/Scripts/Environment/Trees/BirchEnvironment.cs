using System;
using System.Collections.Generic;
using UnityEngine;

namespace Evoria.Trees
{
    public enum BirchSeason { Summer, Spring, Autumn, Winter }

    [DisallowMultipleComponent]
    public sealed class BirchEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform axis;
            public Quaternion rest;
            [Range(0, 3)] public int tier;
            public float phase;
        }

        [SerializeField] private WindJoint[] joints = Array.Empty<WindJoint>();
        [SerializeField] private Renderer[] wood = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] blades = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] sprays = Array.Empty<Renderer>();
        [SerializeField] private Texture2D autumnBlade, autumnSpray;
        [SerializeField] private GameObject springCatkins, seedCatkins, winterBuds;
        [SerializeField] private TreeLaboratoryLighting laboratoryLighting;
        [SerializeField] private BirchSeason season;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0, 1)] private float wetnessTarget;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int BaseColorMap = Shader.PropertyToID("_BaseColorMap");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly Vector4 BendDegrees = new(0.46f, 1.40f, 3.16f, 5.00f);
        private static readonly Vector4 Rates = new(0.89f, 1.71f, 3.05f, 6.72f);

        private readonly List<(Renderer renderer, int index)> woodSlots = new();
        private MaterialPropertyBlock properties;
        private float phase;
        private float wetness;
        private float displayedWetness = -1f;
        private Vector3 filteredWind;
        private bool moving;

        public BirchSeason Season => season;
        public float SurfaceWetness => wetness;

        public void Configure(WindJoint[] windJoints, Renderer[] bark, Renderer[] leafBlades, Renderer[] leafSprays,
            Texture2D goldBlade, Texture2D goldSpray, GameObject flowers, GameObject fruit, GameObject buds)
        {
            joints = windJoints;
            wood = bark;
            blades = leafBlades;
            sprays = leafSprays;
            autumnBlade = goldBlade;
            autumnSpray = goldSpray;
            springCatkins = flowers;
            seedCatkins = fruit;
            winterBuds = buds;
        }

        private void Awake()
        {
            Vector3 position = transform.position;
            phase = position.x * 0.379f + position.z * 0.437f;
            foreach (Renderer renderer in wood)
            {
                Material[] materials = renderer.sharedMaterials;
                for (int i = 0; i < materials.Length; i++)
                {
                    if (materials[i].GetTexture(BaseColorMap) != null)
                        woodSlots.Add((renderer, i));
                }
            }
            properties = new MaterialPropertyBlock();
            wetness = wetnessTarget;
            SetSeason(season);
        }

        public void SetWind(Vector3 worldMetersPerSecond)
        {
            windMetersPerSecond = Vector3.ProjectOnPlane(worldMetersPerSecond, Vector3.up);
        }

        public void SetSurfaceWetness(float target, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(target);
            if (immediate)
            {
                wetness = wetnessTarget;
                ApplyAppearance();
            }
        }

        public void SetSeason(BirchSeason value)
        {
            season = value;
            bool winter = value == BirchSeason.Winter;
            foreach (Renderer renderer in blades)
                renderer.forceRenderingOff = winter;
            foreach (Renderer renderer in sprays)
                renderer.forceRenderingOff = winter;
            if (springCatkins != null)
                springCatkins.SetActive(value == BirchSeason.Spring);
            if (seedCatkins != null)
                seedCatkins.SetActive(value is BirchSeason.Summer or BirchSeason.Autumn);
            if (winterBuds != null)
                winterBuds.SetActive(winter);
            ApplyAppearance();
        }

        private void Update()
        {
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, Time.deltaTime * (wetnessTarget > wetness ? 0.20f : 0.062f));
            if (Mathf.Abs(wetness - displayedWetness) >= 0.018f || wetness == wetnessTarget && wetness != displayedWetness)
                ApplyAppearance();

            Vector3 horizontal = Vector3.ProjectOnPlane(windMetersPerSecond, Vector3.up);
            float response = horizontal.sqrMagnitude > filteredWind.sqrMagnitude ? 2.8f : 1.95f;
            filteredWind = Vector3.Lerp(filteredWind, horizontal, 1 - Mathf.Exp(-Time.deltaTime * response));
            if (filteredWind.sqrMagnitude >= 0.0025f)
            {
                Bend(Time.time);
                moving = true;
            }
            else if (moving)
            {
                RestoreRestPose();
            }
        }

        private void Bend(float time)
        {
            float speed = Mathf.Clamp01(filteredWind.magnitude / 14f);
            var deflection = Vector3.Cross(Vector3.up, filteredWind).normalized;
            var turbulence = Vector3.Cross(deflection, Vector3.up);
            foreach (WindJoint joint in joints)
            {
                float t = phase + joint.phase + time * Rates[joint.tier];
                float oscillation = Mathf.Sin(t);
                float drift = Mathf.Cos(t * 0.46f + joint.phase * 1.43f);
                var rotationAxis = joint.axis.parent.InverseTransformDirection(
                    deflection + turbulence * (drift * (0.10f + joint.tier * 0.105f)));
                float strength = joint.tier < 2 ? 0.63f + 0.34f * oscillation : 0.35f + 0.61f * oscillation;
                joint.axis.localRotation = Quaternion.AngleAxis(BendDegrees[joint.tier] * speed * strength, rotationAxis) * joint.rest;
            }
        }

        private void RestoreRestPose()
        {
            foreach (WindJoint joint in joints)
                joint.axis.localRotation = joint.rest;
            moving = false;
        }

        private void OnDisable()
        {
            if (laboratoryLighting != null)
                laboratoryLighting.ConditionChanged -= OnLightingChanged;
            if (moving)
                RestoreRestPose();
            filteredWind = Vector3.zero;
        }

        private void OnEnable()
        {
            if (laboratoryLighting != null)
                laboratoryLighting.ConditionChanged += OnLightingChanged;
        }

        public void UseLaboratoryLighting(TreeLaboratoryLighting source)
        {
            if (laboratoryLighting != null)
                laboratoryLighting.ConditionChanged -= OnLightingChanged;
            laboratoryLighting = source;
            if (Application.isPlaying && isActiveAndEnabled && laboratoryLighting != null)
                laboratoryLighting.ConditionChanged += OnLightingChanged;
        }

        private void OnLightingChanged(TreeLabCondition light) =>
            SetSurfaceWetness(light == TreeLabCondition.WetSurfaces ? 1 : 0);

        private void ApplyAppearance()
        {
            if (properties == null)
                return;
            displayedWetness = wetness;
            foreach (var (renderer, index) in woodSlots)
            {
                renderer.GetPropertyBlock(properties, index);
                properties.SetColor(BaseColor, Color.Lerp(Color.white, new Color(0.69f, 0.68f, 0.65f), wetness));
                properties.SetFloat(SmoothnessMin, 0.19f * wetness);
                properties.SetFloat(SmoothnessMax, Mathf.Lerp(1f, 0.79f, wetness));
                renderer.SetPropertyBlock(properties, index);
            }
            ApplyLeaves(blades, autumnBlade);
            ApplyLeaves(sprays, autumnSpray);
        }

        private void ApplyLeaves(Renderer[] renderers, Texture2D autumn)
        {
            Color tint = season == BirchSeason.Spring ? new Color(1.17f, 1.16f, 0.79f) : Color.white;
            tint *= Mathf.Lerp(1f, 0.87f, wetness);
            tint.a = 1f;
            foreach (Renderer renderer in renderers)
            {
                renderer.GetPropertyBlock(properties, 0);
                properties.SetColor(BaseColor, tint);
                properties.SetTexture(BaseColorMap, season == BirchSeason.Autumn ? autumn : renderer.sharedMaterial.GetTexture(BaseColorMap));
                properties.SetFloat(SmoothnessMin, 0.28f * wetness);
                properties.SetFloat(SmoothnessMax, Mathf.Lerp(1f, 0.86f, wetness));
                renderer.SetPropertyBlock(properties, 0);
            }
        }
    }
}
