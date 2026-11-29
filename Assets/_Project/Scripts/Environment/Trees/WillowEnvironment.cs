using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum WillowSeason { SpringOpening, SpringFlowering, Summer, Autumn, Winter }

    [DisallowMultipleComponent]
    public sealed class WillowEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform axis;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        [Serializable]
        public struct Surface
        {
            public Renderer renderer;
            public int materialSlot;
            public bool leaf;
        }

        [SerializeField] private WindJoint[] joints;
        [SerializeField] private Surface[] surfaces;
        [SerializeField] private Renderer[] foliage;
        [SerializeField] private GameObject openingCatkins;
        [SerializeField] private GameObject floweringCatkins;
        [SerializeField] private GameObject winterBuds;
        [SerializeField] private WillowSeason season = WillowSeason.Summer;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0, 1)] private float wetnessTarget;
        [SerializeField] private float phaseOffset;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly Vector4 Amplitudes = new(0.34f, 0.94f, 1.93f, 3.4f);
        private static readonly Vector4 Rates = new(0.58f, 1.22f, 2.4f, 6.3f);
        private MaterialPropertyBlock block;
        private Vector3 currentWind;
        private float wetness;
        private float appliedWetness;
        private float instancePhase;
        private bool wasMoving;

        public WillowSeason Season => season;
        public float Wetness => wetness;

        public void Configure(WindJoint[] skeleton, Surface[] materialSurfaces, Renderer[] leafRenderers,
            GameObject immature, GameObject flowering, GameObject dormant)
        {
            joints = skeleton;
            surfaces = materialSurfaces;
            foliage = leafRenderers;
            openingCatkins = immature;
            floweringCatkins = flowering;
            winterBuds = dormant;
        }

        private void Awake()
        {
            var p = transform.position;
            instancePhase = 0.317f * p.x + 0.493f * p.z + phaseOffset;
            wetness = wetnessTarget;
            SetSeason(season);
        }

        public void SetWind(Vector3 worldMetersPerSecond) => windMetersPerSecond = worldMetersPerSecond;

        public void SetWetness(float value, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(value);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplySurfaces();
        }

        public void SetSeason(WillowSeason value)
        {
            season = value;
            foreach (var renderer in foliage)
                renderer.forceRenderingOff = season == WillowSeason.Winter;
            openingCatkins.SetActive(season == WillowSeason.SpringOpening);
            floweringCatkins.SetActive(season == WillowSeason.SpringFlowering);
            winterBuds.SetActive(season == WillowSeason.Winter);
            ApplySurfaces();
        }

        private void Update()
        {
            float dt = Time.deltaTime;
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, dt * (wetness < wetnessTarget ? 0.19f : 0.056f));
            if (Mathf.Abs(wetness - appliedWetness) >= 0.014f || wetness == wetnessTarget && wetness != appliedWetness)
                ApplySurfaces();

            currentWind = Vector3.Lerp(currentWind, Vector3.ProjectOnPlane(windMetersPerSecond, Vector3.up),
                1f - Mathf.Exp(-dt * 2.9f));
            float speed = currentWind.magnitude;
            bool moving = speed > 0.045f;
            if (moving)
                Bend(speed, Time.time);
            else if (wasMoving)
                ResetBend();
            wasMoving = moving;
        }

        private void OnDisable()
        {
            if (wasMoving)
                ResetBend();
            wasMoving = false;
            currentWind = Vector3.zero;
        }

        private void Bend(float speed, float time)
        {
            float strength = Mathf.Clamp01(speed / 14f);
            Vector3 bendingAxis = Vector3.Cross(Vector3.up, currentWind) / speed;
            Vector3 across = currentWind / speed;
            foreach (var joint in joints)
            {
                int tier = joint.tier;
                float pulse = Mathf.Sin(time * Rates[tier] + joint.phase + instancePhase);
                float drift = Mathf.Cos(time * Rates[tier] * 0.55f - joint.phase + instancePhase);
                Vector3 worldAxis = bendingAxis + across * (drift * (0.12f + 0.08f * tier));
                Vector3 localAxis = joint.axis.parent.InverseTransformDirection(worldAxis);
                float load = tier < 2 ? 0.69f + 0.26f * pulse : 0.40f + 0.58f * pulse;
                joint.axis.localRotation = Quaternion.AngleAxis(strength * Amplitudes[tier] * load, localAxis) * joint.rest;
            }
        }

        private void ResetBend()
        {
            foreach (var joint in joints)
                joint.axis.localRotation = joint.rest;
        }

        private void ApplySurfaces()
        {
            appliedWetness = wetness;
            block ??= new MaterialPropertyBlock();
            Color leafTint = season switch
            {
                WillowSeason.SpringOpening => new Color(1.11f, 1.18f, 0.91f),
                WillowSeason.SpringFlowering => new Color(1.03f, 1.11f, 0.96f),
                WillowSeason.Autumn => new Color(2.35f, 1.28f, 0.36f),
                _ => Color.white,
            };
            foreach (var surface in surfaces)
            {
                Color tint = surface.leaf ? leafTint : Color.white;
                if (wetness == 0 && tint == Color.white)
                {
                    surface.renderer.SetPropertyBlock(null, surface.materialSlot);
                    continue;
                }

                block.Clear();
                tint *= Mathf.Lerp(1f, surface.leaf ? 0.82f : 0.61f, wetness);
                tint.a = 1;
                block.SetColor(BaseColor, tint);
                block.SetFloat(SmoothnessMin, wetness * (surface.leaf ? 0.31f : 0.24f));
                surface.renderer.SetPropertyBlock(block, surface.materialSlot);
            }
        }
    }
}
