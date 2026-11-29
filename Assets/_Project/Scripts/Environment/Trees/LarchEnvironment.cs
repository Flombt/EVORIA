using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum LarchSeason { Summer, Spring, Autumn, Winter }

    [DisallowMultipleComponent]
    public sealed class LarchEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform joint;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        [SerializeField] private WindJoint[] joints;
        [SerializeField] private Renderer[] bark;
        [SerializeField] private Renderer[] needles;
        [SerializeField] private GameObject springCone;
        [SerializeField] private LarchSeason season;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float wetnessTarget;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly Vector3 WindRates = new(0.73f, 1.53f, 4.4f);
        private static readonly Vector3 WindDegrees = new(0.54f, 1.62f, 3.34f);

        private MaterialPropertyBlock block;
        private float wetness;
        private float appliedWetness = -1f;
        private float instancePhase;
        private bool wasBending;

        public LarchSeason Season => season;
        public float SurfaceWetness => wetness;

        public void Configure(WindJoint[] windJoints, Renderer[] wood, Renderer[] leaves, GameObject cone)
        {
            joints = windJoints;
            bark = wood;
            needles = leaves;
            springCone = cone;
        }

        private void Awake()
        {
            Vector3 position = transform.position;
            instancePhase = position.x * 0.369f + position.z * 0.477f;
            wetness = wetnessTarget;
            SetSeason(season);
        }

        public void SetWind(Vector3 worldMetersPerSecond) => windMetersPerSecond = worldMetersPerSecond;

        public void SetSurfaceWetness(float target, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(target);
            if (immediate)
            {
                wetness = wetnessTarget;
                ApplySurface();
            }
        }

        public void SetSeason(LarchSeason value)
        {
            season = value;
            foreach (Renderer renderer in needles)
                renderer.forceRenderingOff = value == LarchSeason.Winter;
            springCone.SetActive(value == LarchSeason.Spring);
            ApplySurface();
        }

        private void LateUpdate()
        {
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, Time.deltaTime * (wetnessTarget > wetness ? 0.26f : 0.065f));
            if (Mathf.Abs(wetness - appliedWetness) >= 0.012f || wetness == wetnessTarget && wetness != appliedWetness)
                ApplySurface();
            EvaluateWind(Time.time);
        }

        // Also used by the laboratory to hold the same phase during paired captures.
        public void EvaluateWind(float seconds)
        {
            var along = Vector3.ProjectOnPlane(windMetersPerSecond, Vector3.up);
            if (along.sqrMagnitude < 0.0064f)
            {
                if (wasBending)
                    foreach (WindJoint entry in joints)
                        entry.joint.localRotation = entry.rest;
                wasBending = false;
                return;
            }

            wasBending = true;
            float strength = Mathf.Clamp01(along.magnitude / 14f);
            Vector3 cross = Vector3.Cross(Vector3.up, along).normalized;
            Vector3 drag = along.normalized;
            float gust = 0.83f + 0.17f * Mathf.Sin(seconds * 0.53f + instancePhase);
            foreach (WindJoint entry in joints)
            {
                float phase = seconds * WindRates[entry.tier] + entry.phase + instancePhase;
                float wave = Mathf.Sin(phase);
                float displacement = entry.tier == 0 ? 0.62f + 0.34f * wave : 0.30f + 0.67f * wave;
                Vector3 axis = entry.joint.parent.InverseTransformDirection(cross + drag * (0.21f * Mathf.Cos(phase * 0.79f)));
                entry.joint.localRotation = Quaternion.AngleAxis(WindDegrees[entry.tier] * displacement * gust * strength, axis) * entry.rest;
            }
        }

        private void ApplySurface()
        {
            appliedWetness = wetness;
            // The serialized dry summer pose uses the shared material directly.
            if (block == null && wetness == 0f && season == LarchSeason.Summer)
                return;
            block ??= new MaterialPropertyBlock();
            Color wood = Color.Lerp(Color.white, new Color(0.58f, 0.55f, 0.52f), wetness);
            foreach (Renderer surface in bark)
                SetSurface(surface, wood, wetness * 0.25f);
            Color leaves = season switch
            {
                LarchSeason.Spring => new Color(1.09f, 1.14f, 0.82f),
                LarchSeason.Autumn => new Color(2.36f, 1.03f, 0.52f),
                _ => Color.white,
            };
            leaves *= Mathf.Lerp(1f, 0.83f, wetness);
            leaves.a = 1f;
            foreach (Renderer surface in needles)
                SetSurface(surface, leaves, wetness * 0.27f);
        }

        private void SetSurface(Renderer surface, Color color, float gloss)
        {
            surface.GetPropertyBlock(block, 0);
            block.SetColor(BaseColor, color);
            block.SetFloat(SmoothnessMin, gloss);
            block.SetFloat(SmoothnessMax, 1f);
            surface.SetPropertyBlock(block, 0);
        }
    }
}
