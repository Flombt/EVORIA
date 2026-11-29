using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum BeechSeason { Spring, Summer, EarlyAutumn, LateAutumn, Winter, Snow }

    [DisallowMultipleComponent]
    public sealed class BeechEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform axis;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        [SerializeField] private WindJoint[] joints;
        [SerializeField] private Renderer[] bark;
        [SerializeField] private Renderer[] foliage;
        [SerializeField] private GameObject[] springFlowers;
        [SerializeField] private GameObject[] autumnFruit;
        [SerializeField] private GameObject[] winterBuds;
        [SerializeField] private GameObject marcescentShoots;
        [SerializeField] private BeechSeason season = BeechSeason.Summer;
        [SerializeField] private bool retainDeadLeaves;
        [SerializeField] private float phaseOffset;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float wetnessTarget;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int CoatMask = Shader.PropertyToID("_CoatMask");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly Vector4 WindDegrees = new(0.42f, 1.24f, 2.33f, 3.9f);
        private static readonly Vector4 WindRates = new(0.64f, 1.17f, 2.25f, 5.8f);

        private MaterialPropertyBlock properties;
        private float wetness;
        private float appliedWetness = -1f;
        private float positionPhase;
        private bool windWasActive;

        public BeechSeason Season => season;
        public float SurfaceWetness => wetness;

        public void Configure(WindJoint[] windJoints, Renderer[] wood, Renderer[] leaves, GameObject[] flowers,
            GameObject[] fruit, GameObject[] buds, GameObject retainedShoots)
        {
            joints = windJoints;
            bark = wood;
            foliage = leaves;
            springFlowers = flowers;
            autumnFruit = fruit;
            winterBuds = buds;
            marcescentShoots = retainedShoots;
        }

        private void Awake()
        {
            Vector3 position = transform.position;
            positionPhase = position.x * 0.369f + position.z * 0.477f + phaseOffset;
            wetness = wetnessTarget;
            SetSeason(season);
        }

        public void SetWind(Vector3 worldMetersPerSecond) => windMetersPerSecond = worldMetersPerSecond;

        public void SetMarcescence(bool retain)
        {
            retainDeadLeaves = retain;
            marcescentShoots.SetActive(retain && (season is BeechSeason.Winter or BeechSeason.Snow));
        }

        public void SetSurfaceWetness(float target, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(target);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplyWeather();
        }

        public void SetSeason(BeechSeason value)
        {
            season = value;
            bool dormant = value is BeechSeason.Winter or BeechSeason.Snow;
            foreach (Renderer renderer in foliage)
                renderer.forceRenderingOff = dormant;
            foreach (var part in springFlowers)
                part.SetActive(value == BeechSeason.Spring);
            foreach (var part in autumnFruit)
                part.SetActive(value is BeechSeason.EarlyAutumn or BeechSeason.LateAutumn);
            foreach (var part in winterBuds)
                part.SetActive(dormant);
            marcescentShoots.SetActive(dormant && retainDeadLeaves);
            ApplyWeather();
        }

        private void Update()
        {
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, Time.deltaTime * (wetnessTarget > wetness ? 0.21f : 0.058f));
            if (Mathf.Abs(wetness - appliedWetness) >= 0.015f ||
                appliedWetness != wetness && wetness == wetnessTarget)
                ApplyWeather();

            Vector3 horizontal = Vector3.ProjectOnPlane(windMetersPerSecond, Vector3.up);
            bool active = horizontal.sqrMagnitude >= 0.0064f;
            if (active)
                Bend(horizontal, Time.time);
            else if (windWasActive)
                ResetBend();
            windWasActive = active;
        }

        private void Bend(Vector3 horizontal, float time)
        {
            float scale = Mathf.Clamp01(horizontal.magnitude / 14f);
            Vector3 mainDirection = Vector3.Cross(Vector3.up, horizontal).normalized;
            Vector3 sideDirection = Vector3.Cross(mainDirection, Vector3.up);
            foreach (WindJoint joint in joints)
            {
                float wave = Mathf.Sin(positionPhase + joint.phase + time * WindRates[joint.tier]);
                float roll = Mathf.Cos(positionPhase - joint.phase * 1.91f + time * WindRates[joint.tier] * 0.61f);
                Vector3 worldAxis = mainDirection + sideDirection * (roll * (0.1f + joint.tier * 0.1f));
                Vector3 axis = joint.axis.parent.InverseTransformDirection(worldAxis);
                float amplitude = scale * WindDegrees[joint.tier];
                float response = joint.tier < 2 ? 0.60f + wave * 0.39f : 0.27f + wave * 0.69f;
                joint.axis.localRotation = Quaternion.AngleAxis(amplitude * response, axis) * joint.rest;
            }
        }

        private void ResetBend()
        {
            foreach (WindJoint joint in joints)
                joint.axis.localRotation = joint.rest;
        }

        private void ApplyWeather()
        {
            appliedWetness = wetness;
            properties ??= new MaterialPropertyBlock();
            foreach (Renderer renderer in bark)
            {
                renderer.GetPropertyBlock(properties, 0);
                properties.SetColor(BaseColor, Color.Lerp(Color.white, new Color(0.64f, 0.64f, 0.606f), wetness));
                properties.SetFloat(CoatMask, wetness * 0.74f);
                properties.SetFloat(SmoothnessMin, wetness * 0.22f);
                properties.SetFloat(SmoothnessMax, 1f);
                renderer.SetPropertyBlock(properties, 0);
            }

            Color autumn = season switch
            {
                BeechSeason.Spring => new Color(1.12f, 1.05f, 0.83f),
                BeechSeason.EarlyAutumn => new Color(1.52f, 0.96f, 0.71f),
                BeechSeason.LateAutumn => new Color(2.23f, 0.72f, 0.47f),
                _ => Color.white,
            };
            Color leafColor = autumn * Mathf.Lerp(1f, 0.78f, wetness);
            leafColor.a = 1f;
            foreach (Renderer renderer in foliage)
            {
                renderer.GetPropertyBlock(properties, 0);
                properties.SetColor(BaseColor, leafColor);
                properties.SetFloat(SmoothnessMin, wetness * 0.36f);
                properties.SetFloat(SmoothnessMax, 1f);
                renderer.SetPropertyBlock(properties, 0);
            }
        }
    }
}
