using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum BlackAlderSeason { Summer, LeafFall, Dormant, Flowering }

    [DisallowMultipleComponent]
    public sealed class BlackAlderEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct Joint
        {
            public Transform axis;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly Vector4 AngularRange = new(0.39f, 1.65f, 3.1f, 4.3f);
        private static readonly Vector4 AngularRate = new(0.74f, 1.48f, 2.92f, 5.39f);

        [SerializeField] private Joint[] joints = Array.Empty<Joint>();
        [SerializeField] private Renderer[] wood = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] leaves = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] petioles = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] dormantBuds = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] flowers = Array.Empty<Renderer>();
        [SerializeField] private BlackAlderSeason season = BlackAlderSeason.Summer;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float wetnessTarget;

        private MaterialPropertyBlock properties;
        private float wetness;
        private float lastWetness;
        private float phase;
        private Vector3 smoothedWind;

        public BlackAlderSeason Season => season;
        public float SurfaceWetness => wetness;

        public void Configure(Joint[] windChain, Renderer[] bark, Renderer[] foliage, Renderer[] stalks,
            Renderer[] buds, Renderer[] inflorescences)
        {
            joints = windChain;
            wood = bark;
            leaves = foliage;
            petioles = stalks;
            dormantBuds = buds;
            flowers = inflorescences;
        }

        private void Awake()
        {
            Vector3 origin = transform.position;
            phase = origin.x * 0.369f + origin.z * 0.477f + transform.eulerAngles.y * 0.038f;
            wetness = wetnessTarget;
            lastWetness = wetnessTarget;
            SetSeason(season);
        }

        private void OnDisable()
        {
            if (smoothedWind.sqrMagnitude != 0)
                ResetWindPose();
        }

        private void ResetWindPose()
        {
            foreach (Joint joint in joints)
                joint.axis.localRotation = joint.rest;
            smoothedWind = Vector3.zero;
        }

        public void SetWind(Vector3 worldMetersPerSecond) => windMetersPerSecond = worldMetersPerSecond;

        public void SetSurfaceWetness(float value, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(value);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplySurface();
        }

        public void SetSeason(BlackAlderSeason value)
        {
            season = value;
            bool bare = value is BlackAlderSeason.Dormant or BlackAlderSeason.Flowering;
            foreach (Renderer leaf in leaves)
                leaf.forceRenderingOff = bare;
            foreach (Renderer petiole in petioles)
                petiole.forceRenderingOff = bare;
            foreach (Renderer bud in dormantBuds)
                bud.enabled = value == BlackAlderSeason.Dormant;
            foreach (Renderer flower in flowers)
                flower.enabled = value == BlackAlderSeason.Flowering;
            if (wetness != 0 || properties != null || value == BlackAlderSeason.LeafFall)
                ApplySurface();
        }

        private void Update()
        {
            if (wetness != wetnessTarget)
            {
                wetness = Mathf.MoveTowards(wetness, wetnessTarget, Time.deltaTime * (wetnessTarget > wetness ? 0.24f : 0.061f));
                if (Mathf.Abs(wetness - lastWetness) >= 0.02f || wetness == wetnessTarget)
                    ApplySurface();
            }

            Vector3 horizontal = Vector3.ProjectOnPlane(windMetersPerSecond, Vector3.up);
            if (horizontal.sqrMagnitude < 0.0025f && smoothedWind.sqrMagnitude == 0)
                return;
            smoothedWind = Vector3.Lerp(smoothedWind, horizontal, 1f - Mathf.Exp(-Time.deltaTime * 2.8f));
            if (smoothedWind.sqrMagnitude < 0.0025f && horizontal.sqrMagnitude < 0.0025f)
            {
                ResetWindPose();
                return;
            }

            Vector3 main = Vector3.Cross(Vector3.up, smoothedWind.normalized);
            Vector3 lateral = Vector3.Cross(main, Vector3.up);
            float speed = Mathf.Clamp01(smoothedWind.magnitude / 14f);
            float time = Time.time;
            foreach (Joint joint in joints)
            {
                float tick = time * AngularRate[joint.tier] + phase + joint.phase;
                float swing = joint.tier < 2 ? 0.48f + 0.46f * Mathf.Sin(tick) : 0.20f + 0.74f * Mathf.Sin(tick);
                Vector3 rotationAxis = main + lateral * ((0.16f + 0.08f * joint.tier) * Mathf.Cos(0.67f * tick - joint.phase));
                joint.axis.localRotation = Quaternion.AngleAxis(speed * AngularRange[joint.tier] * swing,
                    joint.axis.parent.InverseTransformDirection(rotationAxis)) * joint.rest;
            }
        }

        private void ApplySurface()
        {
            lastWetness = wetness;
            properties ??= new MaterialPropertyBlock();
            Apply(wood, Color.Lerp(Color.white, new Color(0.59f, 0.57f, 0.54f), wetness), wetness * 0.29f);
            Color leaf = season == BlackAlderSeason.LeafFall ? new Color(1.05f, 0.92f, 0.82f) : Color.white;
            leaf *= Mathf.Lerp(1, 0.81f, wetness);
            leaf.a = 1;
            Apply(leaves, leaf, wetness * 0.20f);
        }

        private void Apply(Renderer[] renderers, Color color, float minimumSmoothness)
        {
            foreach (Renderer renderer in renderers)
            {
                renderer.GetPropertyBlock(properties, 0);
                properties.SetColor(BaseColor, color);
                properties.SetFloat(SmoothnessMin, minimumSmoothness);
                renderer.SetPropertyBlock(properties, 0);
            }
        }
    }
}
