using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum MangrovePhenology { Vegetative, Flowering, Propagules }

    [DisallowMultipleComponent]
    public sealed class MangroveEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform bone;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        [Serializable]
        public struct Surface
        {
            public Renderer renderer;
            public int slot;
            public Color dryColor;
            public float tidalHeight;
            public float tidalBlend;
        }

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly Vector4 WindDegrees = new(0.49f, 1.36f, 2.85f, 4.1f);
        private static readonly Vector4 WindRates = new(0.72f, 1.33f, 2.14f, 4.73f);

        [SerializeField] private WindJoint[] joints = Array.Empty<WindJoint>();
        [SerializeField] private Surface[] wood = Array.Empty<Surface>();
        [SerializeField] private Surface[] foliage = Array.Empty<Surface>();
        [SerializeField] private GameObject cymes;
        [SerializeField] private GameObject propagules;
        [SerializeField] private MangrovePhenology phenology = MangrovePhenology.Propagules;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0, 1)] private float wetnessTarget;
        [SerializeField, Range(0, 1)] private float salinityStress;

        private Vector3 wind;
        private float wetness;
        private float tideTarget = -2f;
        private float tide = -2f;
        private float appliedWetness = -1f;
        private float appliedTide = -2f;
        private float phase;
        private bool windActive;
        private MaterialPropertyBlock properties;

        public MangrovePhenology Phenology => phenology;
        public float SurfaceWetness => wetness;
        public float LocalTideMetres => tide;

        public void Configure(WindJoint[] windJoints, Surface[] barkSurfaces, Surface[] leafSurfaces,
            GameObject flowering, GameObject fruiting)
        {
            joints = windJoints;
            wood = barkSurfaces;
            foliage = leafSurfaces;
            cymes = flowering;
            propagules = fruiting;
        }

        private void Awake()
        {
            Vector3 p = transform.position;
            phase = p.x * 0.367f + p.z * 0.489f;
            wetness = wetnessTarget;
            SetPhenology(phenology);
            if (wetness > 0f || salinityStress > 0f)
                ApplySurfaces();
            else
                appliedWetness = wetness;
        }

        public void SetWind(Vector3 worldMetersPerSecond, bool immediate = false)
        {
            windMetersPerSecond = Vector3.ProjectOnPlane(worldMetersPerSecond, Vector3.up);
            if (!immediate)
                return;
            wind = windMetersPerSecond;
            ApplyWind(Time.time);
        }

        public void SetSurfaceWetness(float amount, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(amount);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplySurfaces();
        }

        public void SetTideLevel(float waterWorldY, bool immediate = false)
        {
            Vector3 p = transform.position;
            tideTarget = Mathf.Clamp(transform.InverseTransformPoint(new Vector3(p.x, waterWorldY, p.z)).y, -2f, 5f);
            if (!immediate)
                return;
            tide = tideTarget;
            ApplySurfaces();
        }

        public void SetSalinityStress(float amount)
        {
            salinityStress = Mathf.Clamp01(amount);
            ApplySurfaces();
        }

        public void SetPhenology(MangrovePhenology value)
        {
            phenology = value;
            if (cymes != null)
                cymes.SetActive(value == MangrovePhenology.Flowering);
            if (propagules != null)
                propagules.SetActive(value == MangrovePhenology.Propagules);
        }

        private void Update()
        {
            float dt = Time.deltaTime;
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, dt * (wetnessTarget > wetness ? 0.23f : 0.067f));
            tide = Mathf.MoveTowards(tide, tideTarget, dt * 0.54f);
            if (Mathf.Abs(wetness - appliedWetness) >= 0.018f || Mathf.Abs(tide - appliedTide) >= 0.018f ||
                (wetness == wetnessTarget && tide == tideTarget && (wetness != appliedWetness || tide != appliedTide)))
                ApplySurfaces();

            if (wind.sqrMagnitude > 0f || windMetersPerSecond.sqrMagnitude > 0f)
            {
                wind = Vector3.Lerp(wind, windMetersPerSecond, 1f - Mathf.Exp(-3.1f * dt));
                if (wind.sqrMagnitude < 0.0009f && windMetersPerSecond.sqrMagnitude < 0.0009f)
                    wind = Vector3.zero;
                ApplyWind(Time.time);
            }
        }

        private void OnDisable()
        {
            if (windActive)
                RestoreRest();
        }

        private void ApplyWind(float time)
        {
            float speed = wind.magnitude;
            if (speed < 0.03f)
            {
                if (windActive)
                    RestoreRest();
                return;
            }
            windActive = true;
            float scale = Mathf.Clamp01(speed / 16f);
            Vector3 twist = Vector3.Cross(Vector3.up, wind / speed);
            Vector3 side = Vector3.Cross(twist, Vector3.up);
            foreach (WindJoint joint in joints)
            {
                float oscillation = phase + joint.phase + time * WindRates[joint.tier];
                float amount = joint.tier < 2 ? 0.59f + 0.38f * Mathf.Sin(oscillation) : 0.40f + 0.56f * Mathf.Sin(oscillation);
                Vector3 axis = twist + side * (Mathf.Cos(oscillation * 0.64f - joint.phase) * (0.12f + 0.10f * joint.tier));
                Vector3 parentAxis = joint.bone.parent.InverseTransformDirection(axis);
                joint.bone.localRotation = Quaternion.AngleAxis(scale * amount * WindDegrees[joint.tier], parentAxis) * joint.rest;
            }
        }

        private void RestoreRest()
        {
            foreach (WindJoint joint in joints)
                joint.bone.localRotation = joint.rest;
            windActive = false;
        }

        private void ApplySurfaces()
        {
            appliedWetness = wetness;
            appliedTide = tide;
            foreach (Surface surface in wood)
            {
                float submerged = surface.tidalBlend <= 0f ? 0f :
                    Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(surface.tidalHeight - surface.tidalBlend,
                        surface.tidalHeight + surface.tidalBlend, tide));
                float moisture = Mathf.Max(wetness * 0.72f, submerged * 0.92f);
                Apply(surface, Color.Lerp(Color.white, new Color(0.45f, 0.49f, 0.43f), moisture), 0.43f * moisture);
            }
            Color salt = Color.Lerp(Color.white, new Color(1.27f, 0.80f, 0.47f), salinityStress);
            foreach (Surface surface in foliage)
                Apply(surface, salt * Mathf.Lerp(1f, 0.83f, wetness), wetness * 0.19f);
        }

        private void Apply(Surface surface, Color tint, float smoothnessFloor)
        {
            properties ??= new MaterialPropertyBlock();
            surface.renderer.GetPropertyBlock(properties, surface.slot);
            Color color = surface.dryColor * tint;
            color.a = surface.dryColor.a;
            properties.SetColor(BaseColor, color);
            properties.SetFloat(SmoothnessMin, smoothnessFloor);
            surface.renderer.SetPropertyBlock(properties, surface.slot);
        }
    }
}
