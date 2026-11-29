using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum SilverFirSeason { Summer, Autumn, Winter, Spring }

    [DisallowMultipleComponent]
    public sealed class SilverFirEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct Joint
        {
            public Transform axis;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        [Serializable]
        public struct SeasonGroup
        {
            public SilverFirSeason season;
            public GameObject[] meshes;
        }

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly float[] MaximumDegrees = { .37f, .78f, 1.68f, 2.60f, 4.15f };
        private static readonly float[] Frequencies = { .51f, .66f, .79f, 1.49f, 3.12f };

        [SerializeField] private Joint[] joints = Array.Empty<Joint>();
        [SerializeField] private SeasonGroup[] groups = Array.Empty<SeasonGroup>();
        [SerializeField] private Renderer[] wood = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] foliage = Array.Empty<Renderer>();
        [SerializeField] private SilverFirSeason season;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0, 1)] private float wetnessTarget;
        [SerializeField, Range(0, 1)] private float snowLoad;

        private MaterialPropertyBlock properties;
        private float wetness;
        private float appliedWetness = -1;
        private float fieldPhase;
        private bool bent;
        private SilverFirSeason appliedSeason;

        public SilverFirSeason Season => season;
        public float SurfaceWetness => wetness;

        public void Configure(Joint[] axes, SeasonGroup[] seasonal, Renderer[] bark, Renderer[] leaves)
        {
            joints = axes;
            groups = seasonal;
            wood = bark;
            foliage = leaves;
            SetSeason(season);
        }

        private void Awake()
        {
            fieldPhase = Mathf.Repeat(Vector3.Dot(transform.position, new Vector3(.207f, .047f, .181f)), 2 * Mathf.PI);
            SetSeason(season);
            SetSurfaceWetness(wetnessTarget, true);
        }

        public void SetWind(Vector3 worldMetersPerSecond) => windMetersPerSecond = worldMetersPerSecond;

        public void SetSnowLoad(float value) => snowLoad = Mathf.Clamp01(value);

        public void SetSurfaceWetness(float value, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(value);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplyWetness();
        }

        public void SetSeason(SilverFirSeason value)
        {
            season = value;
            appliedSeason = value;
            foreach (var group in groups)
                foreach (var mesh in group.meshes)
                    mesh.SetActive(group.season == value);
        }

        private void LateUpdate()
        {
            if (season != appliedSeason)
                SetSeason(season);
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, Time.deltaTime * (wetnessTarget > wetness ? .47f : .21f));
            if (Mathf.Abs(appliedWetness - wetness) > .015f || appliedWetness != wetness && wetness == wetnessTarget)
                ApplyWetness();

            Vector3 horizontal = Vector3.ProjectOnPlane(windMetersPerSecond, transform.up);
            float speed = horizontal.magnitude;
            float load = season == SilverFirSeason.Winter ? snowLoad : 0;
            if (speed < .04f && load <= 0)
            {
                if (bent)
                    ResetBend();
                return;
            }

            var direction = speed > .04f ? horizontal / speed : transform.forward;
            float gust = .77f + .17f * Mathf.Sin(Time.time * .47f + fieldPhase) + .06f * Mathf.Sin(Time.time * 1.2f + fieldPhase);
            float force = Mathf.Clamp01(speed * speed / 95f) * gust;
            Bend(direction, force, load, Time.time);
            bent = true;
        }

        private void Bend(Vector3 direction, float force, float load, float time)
        {
            Vector3 windAxis = Vector3.Cross(transform.up, direction);
            foreach (var joint in joints)
            {
                Vector3 localWind = joint.axis.parent.InverseTransformDirection(windAxis);
                int tier = joint.tier;
                float pulse = Mathf.Sin(time * Frequencies[tier] - .22f * tier + joint.phase + fieldPhase);
                float angle = MaximumDegrees[tier] * force * (.52f + .48f * pulse);
                Quaternion twist = Quaternion.AngleAxis(angle, localWind);
                Vector3 restForward = joint.rest * Vector3.up;
                if (tier >= 3 && load > 0)
                {
                    var localUp = joint.axis.parent.InverseTransformDirection(transform.up);
                    Vector3 flexAxis = Vector3.Cross(localUp, restForward).normalized;
                    twist *= Quaternion.AngleAxis(load * (tier == 3 ? 1.9f : 3.1f), flexAxis);
                }
                joint.axis.localRotation = twist * joint.rest;
            }
        }

        private void OnDisable()
        {
            if (bent)
                ResetBend();
        }

        private void ResetBend()
        {
            foreach (var joint in joints)
                joint.axis.localRotation = joint.rest;
            bent = false;
        }

        private void ApplyWetness()
        {
            properties ??= new MaterialPropertyBlock();
            appliedWetness = wetness;
            Apply(wood, .76f, .19f, .29f);
            Apply(foliage, .92f, .12f, .17f);
        }

        private void Apply(Renderer[] surfaces, float wetColor, float wetMin, float wetMaxIncrease)
        {
            foreach (var surface in surfaces)
            {
                surface.GetPropertyBlock(properties);
                float value = Mathf.Lerp(1, wetColor, wetness);
                properties.SetColor(BaseColor, new Color(value, value, value, 1));
                properties.SetFloat(SmoothnessMin, wetMin * wetness);
                properties.SetFloat(SmoothnessMax, 1 + wetMaxIncrease * wetness);
                surface.SetPropertyBlock(properties);
            }
        }
    }
}
