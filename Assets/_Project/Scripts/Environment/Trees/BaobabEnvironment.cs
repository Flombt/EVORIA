using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum BaobabSeason { LeafOn, Flowering, FruitDeveloping, DrySeason }

    [DisallowMultipleComponent]
    public sealed class BaobabEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform axis;
            public Quaternion rest;
            public float phase;
            public int tier;
        }

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessLow = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessHigh = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly Vector4 BendDegrees = new(0.16f, 0.48f, 1.08f, 1.54f);
        private static readonly Vector4 Frequency = new(0.51f, 0.84f, 1.51f, 2.83f);

        [SerializeField] private BaobabSeason season;
        [SerializeField, Range(0f, 1f)] private float wetnessTarget;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField] private WindJoint[] joints = Array.Empty<WindJoint>();
        [SerializeField] private Renderer[] bark = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] leavesAndPetioles = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] leafBlades = Array.Empty<Renderer>();
        [SerializeField] private GameObject flowers;
        [SerializeField] private GameObject growingFruit;
        [SerializeField] private GameObject dryFruit;

        private MaterialPropertyBlock properties;
        private float wetness;
        private float appliedWetness = -1f;
        private float phase;
        private Vector3 currentWind;
        private bool bent;

        public BaobabSeason Season => season;
        public float Wetness => wetness;

        public void Configure(WindJoint[] skeleton, Renderer[] wood, Renderer[] canopy, Renderer[] blades,
            GameObject flowering, GameObject immature, GameObject mature)
        {
            joints = skeleton;
            bark = wood;
            leavesAndPetioles = canopy;
            leafBlades = blades;
            flowers = flowering;
            growingFruit = immature;
            dryFruit = mature;
        }

        private void OnEnable()
        {
            phase = Vector3.Dot(transform.position, new Vector3(0.43f, 0.09f, 0.21f));
            wetness = wetnessTarget;
            SetSeason(season);
            ApplyWetness();
        }

        private void OnDisable()
        {
            RestoreRestPose();
            currentWind = Vector3.zero;
        }

        public void SetSeason(BaobabSeason state)
        {
            season = state;
            foreach (Renderer renderer in leavesAndPetioles)
                renderer.enabled = state != BaobabSeason.DrySeason;
            if (flowers != null)
                flowers.SetActive(state == BaobabSeason.Flowering);
            if (growingFruit != null)
                growingFruit.SetActive(state == BaobabSeason.FruitDeveloping);
            if (dryFruit != null)
                dryFruit.SetActive(state == BaobabSeason.DrySeason);
        }

        public void SetWind(Vector3 worldMetersPerSecond) =>
            windMetersPerSecond = Vector3.ProjectOnPlane(worldMetersPerSecond, Vector3.up);

        public void SetSurfaceWetness(float target, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(target);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplyWetness();
        }

        private void LateUpdate()
        {
            float rate = wetnessTarget > wetness ? 0.27f : 0.052f;
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, rate * Time.deltaTime);
            if (Mathf.Abs(wetness - appliedWetness) > 0.01f || wetness == wetnessTarget && wetness != appliedWetness)
                ApplyWetness();

            if (!bent && windMetersPerSecond.sqrMagnitude < 0.0025f)
                return;
            float smoothing = 1f - Mathf.Exp(-3.2f * Time.deltaTime);
            currentWind = Vector3.Lerp(currentWind, windMetersPerSecond, smoothing);
            if (currentWind.sqrMagnitude < 0.0025f && windMetersPerSecond.sqrMagnitude < 0.0025f)
            {
                RestoreRestPose();
                return;
            }

            bent = true;
            Vector3 roll = Vector3.Cross(Vector3.up, currentWind.normalized);
            Vector3 crossWind = Vector3.Cross(roll, Vector3.up);
            float seconds = Time.time;
            float strength = Mathf.Clamp01(currentWind.magnitude / 14f);
            float gust = 0.78f + 0.22f * Mathf.Sin(seconds * 0.68f + phase * 0.61f);
            foreach (WindJoint joint in joints)
            {
                float t = seconds * Frequency[joint.tier] + phase + joint.phase;
                float degrees = BendDegrees[joint.tier] * strength * gust * (0.62f + 0.38f * Mathf.Sin(t));
                Vector3 local = joint.axis.parent.InverseTransformDirection(roll + crossWind * (0.28f * Mathf.Sin(t * 1.37f)));
                joint.axis.localRotation = Quaternion.AngleAxis(degrees, local) * joint.rest;
            }
        }

        private void RestoreRestPose()
        {
            if (!bent)
                return;
            foreach (WindJoint joint in joints)
                joint.axis.localRotation = joint.rest;
            bent = false;
        }

        private void ApplyWetness()
        {
            appliedWetness = wetness;
            properties ??= new MaterialPropertyBlock();
            Paint(bark, new Color(0.62f, 0.60f, 0.58f), 0.30f);
            Paint(leafBlades, new Color(0.84f, 0.88f, 0.87f), 0.19f);
        }

        private void Paint(Renderer[] renderers, Color soaked, float gloss)
        {
            Color tint = Color.Lerp(Color.white, soaked, wetness);
            foreach (Renderer renderer in renderers)
            {
                if (wetness == 0)
                {
                    renderer.SetPropertyBlock(null, 0);
                    continue;
                }
                renderer.GetPropertyBlock(properties, 0);
                properties.SetColor(BaseColor, tint);
                properties.SetFloat(SmoothnessLow, gloss * wetness);
                properties.SetFloat(SmoothnessHigh, 1f);
                renderer.SetPropertyBlock(properties, 0);
            }
        }
    }
}
