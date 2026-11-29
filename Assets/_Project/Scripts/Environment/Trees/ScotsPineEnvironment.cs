using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum ScotsPineSeason { Established, SpringGrowth, WinterDormancy, DryStress }

    [DisallowMultipleComponent]
    public sealed class ScotsPineEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform axis;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        [SerializeField] private WindJoint[] joints = Array.Empty<WindJoint>();
        [SerializeField] private Renderer[] bark = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] foliage = Array.Empty<Renderer>();
        [SerializeField] private GameObject springPollen;
        [SerializeField] private GameObject dormantBud;
        [SerializeField] private ScotsPineSeason season;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float wetnessTarget;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly Vector4 BendDegrees = new(0.31f, 0.97f, 2.05f, 3.65f);
        private static readonly Vector4 Frequency = new(0.68f, 1.16f, 2.35f, 5.46f);

        private MaterialPropertyBlock properties;
        private float phase;
        private float wetness;
        private float appliedWetness = -1;
        private bool bending;

        public float SurfaceWetness => wetness;
        public ScotsPineSeason Season => season;

        public void Configure(WindJoint[] windJoints, Renderer[] wood, Renderer[] needles, GameObject pollen, GameObject bud)
        {
            joints = windJoints;
            bark = wood;
            foliage = needles;
            springPollen = pollen;
            dormantBud = bud;
        }

        private void OnEnable()
        {
            Vector3 p = transform.position;
            phase = Vector3.Dot(p, new Vector3(0.361f, 0.113f, 0.473f));
            wetness = wetnessTarget;
            SetSeason(season);
        }

        private void OnDisable() => ResetBend();

        public void SetWind(Vector3 worldMetersPerSecond) => windMetersPerSecond = worldMetersPerSecond;

        public void SetSurfaceWetness(float target, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(target);
            if (immediate)
            {
                wetness = wetnessTarget;
                ApplySurfaces();
            }
        }

        public void SetSeason(ScotsPineSeason value)
        {
            season = value;
            if (springPollen != null)
                springPollen.SetActive(value == ScotsPineSeason.SpringGrowth);
            if (dormantBud != null)
                dormantBud.SetActive(value == ScotsPineSeason.WinterDormancy);
            ApplySurfaces();
        }

        private void Update()
        {
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, Time.deltaTime * (wetnessTarget > wetness ? 0.22f : 0.063f));
            if (Mathf.Abs(wetness - appliedWetness) >= 0.012f || wetness == wetnessTarget && wetness != appliedWetness)
                ApplySurfaces();

            Vector3 wind = Vector3.ProjectOnPlane(windMetersPerSecond, Vector3.up);
            if (wind.sqrMagnitude < 0.0064f)
            {
                ResetBend();
                return;
            }

            bending = true;
            Vector3 rollAxis = Vector3.Cross(Vector3.up, wind).normalized;
            Vector3 swayAxis = Vector3.Cross(rollAxis, Vector3.up);
            float speed = Mathf.Clamp01(wind.magnitude / 15f);
            float gust = 0.72f + 0.28f * Mathf.Sin(Time.time * 0.67f + phase * 0.31f);
            foreach (WindJoint joint in joints)
            {
                float t = Time.time * Frequency[joint.tier] + phase + joint.phase;
                float response = 0.50f + 0.50f * Mathf.Sin(t);
                Vector3 axis = joint.axis.parent.InverseTransformDirection(rollAxis + swayAxis * (0.24f * Mathf.Cos(t * 0.64f)));
                joint.axis.localRotation = Quaternion.AngleAxis(BendDegrees[joint.tier] * speed * gust * response, axis) * joint.rest;
            }
        }

        private void ResetBend()
        {
            if (!bending)
                return;
            foreach (WindJoint joint in joints)
                joint.axis.localRotation = joint.rest;
            bending = false;
        }

        private void ApplySurfaces()
        {
            appliedWetness = wetness;
            Color tint = season switch
            {
                ScotsPineSeason.SpringGrowth => new Color(1.04f, 1.08f, 0.93f),
                ScotsPineSeason.WinterDormancy => new Color(0.91f, 0.94f, 1.02f),
                _ => Color.white,
            };
            Paint(bark, Color.Lerp(Color.white, new Color(0.65f, 0.65f, 0.62f), wetness), 0.28f * wetness);
            Paint(foliage, Color.Lerp(tint, tint * 0.77f, wetness), 0.25f * wetness, season == ScotsPineSeason.DryStress);
        }

        private void Paint(Renderer[] targets, Color tint, float smoothness, bool stress = false)
        {
            tint.a = 1;
            properties ??= new MaterialPropertyBlock();
            foreach (Renderer renderer in targets)
            {
                Color color = stress && renderer.name.StartsWith("Pine_Foliage_3_", StringComparison.Ordinal)
                    ? new Color(tint.r * 1.03f, tint.g * 0.95f, tint.b * 0.89f, 1) : tint;
                var materials = renderer.sharedMaterials;
                for (int slot = 0; slot < materials.Length; slot++)
                {
                    if (color == Color.white && smoothness == 0)
                    {
                        renderer.SetPropertyBlock(null, slot);
                        continue;
                    }
                    renderer.GetPropertyBlock(properties, slot);
                    properties.SetColor(BaseColor, color);
                    properties.SetFloat(SmoothnessMin, smoothness);
                    properties.SetFloat(SmoothnessMax, 1);
                    renderer.SetPropertyBlock(properties, slot);
                }
            }
        }
    }
}
