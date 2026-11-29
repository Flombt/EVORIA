using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum SycamoreSeason { Spring, Summer, Autumn, Winter, Snow }

    [DisallowMultipleComponent]
    public sealed class SycamoreEnvironment : MonoBehaviour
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
        [SerializeField] private Renderer[] bark = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] leaves = Array.Empty<Renderer>();
        [SerializeField] private GameObject flowers;
        [SerializeField] private GameObject greenSamaras;
        [SerializeField] private GameObject drySamaras;
        [SerializeField] private GameObject buds;
        [SerializeField] private SycamoreSeason season = SycamoreSeason.Summer;
        [SerializeField, Range(0, 1)] private float wetnessTarget;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField] private TreeLaboratoryLighting laboratoryLighting;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly Vector4 WindDegrees = new(0.37f, 0.98f, 1.72f, 2.48f);
        private static readonly Vector4 WindRates = new(0.53f, 0.94f, 1.82f, 4.60f);

        private Vector3 filteredWind;
        private float wetness;
        private float appliedWetness;
        private bool bending;
        private bool appearanceOverridden;
        private MaterialPropertyBlock block;

        public SycamoreSeason Season => season;
        public float SurfaceWetness => wetness;

        public void Configure(WindJoint[] skeleton, Renderer[] woodSurfaces, Renderer[] laminae, GameObject spring,
            GameObject summer, GameObject autumn, GameObject dormant)
        {
            joints = skeleton;
            bark = woodSurfaces;
            leaves = laminae;
            flowers = spring;
            greenSamaras = summer;
            drySamaras = autumn;
            buds = dormant;
            SetSeason(season);
        }

        public void ConnectLaboratory(TreeLaboratoryLighting lighting)
        {
            laboratoryLighting = lighting;
        }

        private void OnEnable()
        {
            if (laboratoryLighting != null)
                laboratoryLighting.ConditionChanged += ReadLaboratoryCondition;
            wetness = wetnessTarget;
            SetSeason(season);
        }

        private void OnDisable()
        {
            if (laboratoryLighting != null)
                laboratoryLighting.ConditionChanged -= ReadLaboratoryCondition;
            RestoreRestPose();
            filteredWind = Vector3.zero;
        }

        private void ReadLaboratoryCondition(TreeLabCondition condition) =>
            SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 1 : 0, immediate: true);

        /// <summary>Horizontal world wind in metres per second, including any weather-system gusts.</summary>
        public void SetWind(Vector3 worldMetersPerSecond)
        {
            windMetersPerSecond = Vector3.ProjectOnPlane(worldMetersPerSecond, Vector3.up);
        }

        /// <summary>Fraction of saturated surface appearance, supplied by weather or the laboratory.</summary>
        public void SetSurfaceWetness(float target, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(target);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplyAppearance();
        }

        public void SetSeason(SycamoreSeason value)
        {
            season = value;
            bool dormant = value is SycamoreSeason.Winter or SycamoreSeason.Snow;
            foreach (Renderer leaf in leaves)
                leaf.forceRenderingOff = dormant;
            if (flowers != null) flowers.SetActive(value == SycamoreSeason.Spring);
            if (greenSamaras != null) greenSamaras.SetActive(value == SycamoreSeason.Summer);
            if (drySamaras != null) drySamaras.SetActive(value == SycamoreSeason.Autumn);
            if (buds != null) buds.SetActive(dormant);
            ApplyAppearance();
        }

        private void Update()
        {
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, Time.deltaTime * (wetnessTarget > wetness ? 0.24f : 0.065f));
            if (Mathf.Abs(wetness - appliedWetness) >= 0.013f || (appliedWetness != wetness && wetness == wetnessTarget))
                ApplyAppearance();

            filteredWind = Vector3.MoveTowards(filteredWind, windMetersPerSecond, Time.deltaTime * 28f);
            if (filteredWind.sqrMagnitude <= 0.0016f)
            {
                RestoreRestPose();
                return;
            }

            Vector3 forward = filteredWind.normalized;
            Vector3 axis = Vector3.Cross(Vector3.up, forward);
            float strength = Mathf.Clamp01(filteredWind.magnitude / 15f);
            Vector3 origin = transform.position;
            float phase = 0.274f * origin.x + 0.393f * origin.z;
            foreach (WindJoint joint in joints)
            {
                float sample = Time.time * WindRates[joint.tier] + phase + joint.phase;
                float response = joint.tier < 2 ? 0.63f + 0.34f * Mathf.Sin(sample) : 0.31f + 0.62f * Mathf.Sin(sample);
                Vector3 worldAxis = axis + forward * (Mathf.Cos(sample * 0.72f + joint.phase) * (0.1f + joint.tier * 0.09f));
                Vector3 localAxis = joint.axis.parent.InverseTransformDirection(worldAxis);
                joint.axis.localRotation = Quaternion.AngleAxis(WindDegrees[joint.tier] * strength * response, localAxis) * joint.rest;
            }
            bending = true;
        }

        private void RestoreRestPose()
        {
            if (!bending)
                return;
            foreach (WindJoint joint in joints)
                joint.axis.localRotation = joint.rest;
            bending = false;
        }

        private void ApplyAppearance()
        {
            appliedWetness = wetness;
            bool overrideAppearance = wetness > 0f || season is SycamoreSeason.Spring or SycamoreSeason.Autumn;
            if (!overrideAppearance && !appearanceOverridden)
                return;

            Color tint = season switch
            {
                SycamoreSeason.Spring => new Color(1.25f, 1.12f, 0.86f, 1),
                SycamoreSeason.Autumn => new Color(2.82f, 1.07f, 0.50f, 1),
                _ => Color.white,
            };
            Color leafColor = tint * Mathf.Lerp(1f, 0.72f, wetness);
            leafColor.a = 1;
            foreach (Renderer renderer in leaves)
                ChangeSurface(renderer, leafColor, wetness * 0.32f, overrideAppearance);
            foreach (Renderer renderer in bark)
                ChangeSurface(renderer, Color.Lerp(Color.white, new Color(0.58f, 0.57f, 0.54f, 1), wetness),
                    wetness * 0.25f, wetness > 0f);
            appearanceOverridden = overrideAppearance;
        }

        private void ChangeSurface(Renderer renderer, Color color, float smoothness, bool active)
        {
            if (!active)
            {
                renderer.SetPropertyBlock(null, 0);
                return;
            }
            block ??= new MaterialPropertyBlock();
            renderer.GetPropertyBlock(block, 0);
            block.SetColor(BaseColor, color);
            block.SetFloat(SmoothnessMin, smoothness);
            renderer.SetPropertyBlock(block, 0);
        }
    }
}
