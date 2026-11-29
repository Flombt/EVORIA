using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum WildCherrySeason { Blossom, Summer, UnripeFruit, RipeFruit, Autumn, Winter }

    [DisallowMultipleComponent]
    public sealed class WildCherryEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct Joint
        {
            public Transform axis;
            public Quaternion restRotation;
            public int tier;
            public float phase;
        }

        [SerializeField] private Joint[] joints = Array.Empty<Joint>();
        [SerializeField] private Renderer[] leaves = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] petioles = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] bark = Array.Empty<Renderer>();
        [SerializeField] private GameObject[] seasonalParts = Array.Empty<GameObject>();
        [SerializeField] private Material greenLeaves;
        [SerializeField] private Material autumnLeaves;
        [SerializeField] private WildCherrySeason season = WildCherrySeason.Summer;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float targetWetness;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int CoatMask = Shader.PropertyToID("_CoatMask");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly Vector3 WindDegrees = new(0.32f, 1.18f, 2.55f);
        private static readonly Vector3 WindRate = new(0.78f, 1.42f, 3.20f);

        private MaterialPropertyBlock properties;
        private Vector3 wind;
        private float wetness;
        private float appliedWetness = -1f;
        private bool windActive;

        public WildCherrySeason Season => season;
        public float Wetness => wetness;

        public void Configure(Joint[] windJoints, Renderer[] leafRenderers, Renderer[] petioleRenderers,
            Renderer[] woodRenderers, GameObject[] springFruitAndBuds, Material green, Material autumn)
        {
            joints = windJoints;
            leaves = leafRenderers;
            petioles = petioleRenderers;
            bark = woodRenderers;
            seasonalParts = springFruitAndBuds;
            greenLeaves = green;
            autumnLeaves = autumn;
        }

        private void OnEnable()
        {
            wetness = targetWetness;
            SetSeason(season);
            ApplyWetness();
        }

        private void OnDisable()
        {
            if (windActive)
                RestoreJoints();
            wind = Vector3.zero;
            windActive = false;
        }

        public void SetConditions(Vector3 localWindWorldSpace, float surfaceWetness)
        {
            windMetersPerSecond = Vector3.ProjectOnPlane(localWindWorldSpace, Vector3.up);
            targetWetness = Mathf.Clamp01(surfaceWetness);
        }

        public void SetSeason(WildCherrySeason value)
        {
            season = value;
            bool bare = value is WildCherrySeason.Winter or WildCherrySeason.Blossom;
            foreach (Renderer blade in leaves)
            {
                blade.forceRenderingOff = bare;
                blade.sharedMaterial = value == WildCherrySeason.Autumn ? autumnLeaves : greenLeaves;
            }
            foreach (Renderer stems in petioles)
                stems.forceRenderingOff = bare;
            if (seasonalParts.Length == 4)
            {
                seasonalParts[0].SetActive(value == WildCherrySeason.Blossom);
                seasonalParts[1].SetActive(value == WildCherrySeason.UnripeFruit);
                seasonalParts[2].SetActive(value == WildCherrySeason.RipeFruit);
                seasonalParts[3].SetActive(value == WildCherrySeason.Winter);
            }
        }

        private void LateUpdate()
        {
            float rate = targetWetness >= wetness ? 0.37f : 0.085f;
            wetness = Mathf.MoveTowards(wetness, targetWetness, Time.deltaTime * rate);
            if (Mathf.Abs(wetness - appliedWetness) >= 0.014f || wetness == targetWetness && wetness != appliedWetness)
                ApplyWetness();

            wind = Vector3.Lerp(wind, windMetersPerSecond, 1f - Mathf.Exp(-Time.deltaTime * 4.8f));
            if (wind.sqrMagnitude < 0.0025f)
            {
                if (windActive)
                    RestoreJoints();
                windActive = false;
                return;
            }

            windActive = true;
            Vector3 bendAxis = Vector3.Cross(Vector3.up, wind.normalized);
            Vector3 swayAxis = Vector3.Cross(bendAxis, Vector3.up);
            Vector3 center = transform.position;
            float phase = center.x * 0.311f + center.z * 0.207f;
            float speed = Mathf.Clamp01(wind.magnitude / 14f);
            foreach (Joint joint in joints)
            {
                float time = Time.time * WindRate[joint.tier];
                float wave = Mathf.Sin(phase + joint.phase + time);
                float gust = Mathf.Sin(joint.phase * 0.21f - phase * 0.38f + Time.time * 0.68f);
                float sway = Mathf.Cos(phase - joint.phase + time * 0.79f);
                Vector3 worldAxis = bendAxis + swayAxis * (0.10f + joint.tier * 0.075f) * sway;
                Vector3 localAxis = joint.axis.parent.InverseTransformDirection(worldAxis).normalized;
                float angle = WindDegrees[joint.tier] * speed * (0.37f + 0.43f * wave + 0.18f * gust);
                joint.axis.localRotation = Quaternion.AngleAxis(angle, localAxis) * joint.restRotation;
            }
        }

        private void RestoreJoints()
        {
            foreach (Joint joint in joints)
                joint.axis.localRotation = joint.restRotation;
        }

        private void ApplyWetness()
        {
            appliedWetness = wetness;
            properties ??= new MaterialPropertyBlock();
            foreach (Renderer wood in bark)
            {
                wood.GetPropertyBlock(properties, 0);
                properties.SetColor(BaseColor, Color.Lerp(Color.white, new Color(0.63f, 0.58f, 0.54f), wetness));
                properties.SetFloat(CoatMask, wetness * 0.29f);
                properties.SetFloat(SmoothnessMin, wetness * 0.21f);
                wood.SetPropertyBlock(properties, 0);
            }
            foreach (Renderer blade in leaves)
            {
                blade.GetPropertyBlock(properties, 0);
                properties.SetColor(BaseColor, Color.Lerp(Color.white, new Color(0.73f, 0.78f, 0.71f), wetness));
                properties.SetFloat(SmoothnessMin, wetness * 0.31f);
                blade.SetPropertyBlock(properties, 0);
            }
        }
    }
}
