using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum ChestnutSeason { LateSummer, Flowering, Ripening, Winter, SnowCompatibility }

    [DisallowMultipleComponent]
    public sealed class ChestnutEnvironment : MonoBehaviour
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
        [SerializeField] private Renderer[] leaves;
        [SerializeField] private GameObject flowers;
        [SerializeField] private GameObject youngFruit;
        [SerializeField] private GameObject ripeFruit;
        [SerializeField] private Texture2D summerColor;
        [SerializeField] private Texture2D autumnColor;
        [SerializeField] private ChestnutSeason season;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float wetnessTarget;

        private static readonly int ColorMap = Shader.PropertyToID("_BaseColorMap");
        private static readonly int ColorTint = Shader.PropertyToID("_BaseColor");
        private static readonly int Coat = Shader.PropertyToID("_CoatMask");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly Vector4 Degrees = new(0.38f, 1.14f, 2.68f, 7.2f);
        private static readonly Vector4 Rates = new(0.84f, 1.49f, 3.27f, 8.8f);
        private MaterialPropertyBlock properties;
        private Vector3 filteredWind;
        private float wetness;
        private float appliedWetness;
        private float treePhase;
        private bool bending;

        public ChestnutSeason Season => season;
        public float SurfaceWetness => wetness;

        public void Configure(WindJoint[] rig, Renderer[] wood, Renderer[] foliage, GameObject flowerStage,
            GameObject developingStage, GameObject ripeStage, Texture2D greenLeaves, Texture2D ochreLeaves)
        {
            joints = rig;
            bark = wood;
            leaves = foliage;
            flowers = flowerStage;
            youngFruit = developingStage;
            ripeFruit = ripeStage;
            summerColor = greenLeaves;
            autumnColor = ochreLeaves;
        }

        private void Awake()
        {
            wetness = wetnessTarget;
            SetSeason(season);
        }

        private void OnEnable()
        {
            Vector3 anchor = transform.position;
            treePhase = anchor.x * 0.3587f + anchor.z * 0.2831f;
        }

        private void OnDisable()
        {
            ResetWind();
            filteredWind = Vector3.zero;
        }

        public void SetWind(Vector3 worldMetersPerSecond) =>
            windMetersPerSecond = Vector3.ClampMagnitude(new Vector3(worldMetersPerSecond.x, 0f, worldMetersPerSecond.z), 22f);

        public void SetSurfaceWetness(float target, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(target);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplySurfaces();
        }

        public void SetSeason(ChestnutSeason value)
        {
            season = value;
            bool dormant = season is ChestnutSeason.Winter or ChestnutSeason.SnowCompatibility;
            foreach (Renderer leaf in leaves)
                leaf.forceRenderingOff = dormant;
            flowers.SetActive(season == ChestnutSeason.Flowering);
            youngFruit.SetActive(season == ChestnutSeason.LateSummer);
            ripeFruit.SetActive(season == ChestnutSeason.Ripening);
            ApplySurfaces();
        }

        private void LateUpdate()
        {
            float delta = Time.deltaTime;
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, delta * (wetnessTarget > wetness ? 0.20f : 0.057f));
            if (Mathf.Abs(wetness - appliedWetness) >= 0.015f || wetness == wetnessTarget && wetness != appliedWetness)
                ApplySurfaces();

            filteredWind = Vector3.Lerp(filteredWind, windMetersPerSecond, 1f - Mathf.Exp(-2.05f * delta));
            if (filteredWind.sqrMagnitude < 0.0036f)
            {
                ResetWind();
                return;
            }

            bending = true;
            Vector3 lateral = Vector3.Cross(Vector3.up, filteredWind).normalized;
            Vector3 downwind = Vector3.Cross(lateral, Vector3.up);
            float load = Mathf.Clamp01(filteredWind.magnitude / 15f);
            float time = Time.time;
            foreach (WindJoint joint in joints)
            {
                float swing = Mathf.Sin(time * Rates[joint.tier] + joint.phase + treePhase);
                float crosswind = Mathf.Cos(time * Rates[joint.tier] * 0.67f - joint.phase + treePhase);
                Vector3 axis = lateral + downwind * (0.13f + 0.065f * joint.tier) * crosswind;
                float angle = load * Degrees[joint.tier] * Mathf.Lerp(0.53f + swing * 0.44f, swing, joint.tier / 3f);
                joint.axis.localRotation = Quaternion.AngleAxis(angle, joint.axis.parent.InverseTransformDirection(axis)) * joint.rest;
            }
        }

        private void ResetWind()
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
            properties ??= new MaterialPropertyBlock();
            Texture color = season == ChestnutSeason.Ripening ? autumnColor : summerColor;
            foreach (Renderer renderer in bark)
            {
                if (wetness == 0f)
                {
                    renderer.SetPropertyBlock(null, 0);
                    continue;
                }
                properties.Clear();
                properties.SetColor(ColorTint, Color.Lerp(Color.white, new Color(0.65f, 0.64f, 0.60f), wetness));
                properties.SetFloat(Coat, wetness * 0.42f);
                properties.SetFloat(SmoothnessMin, wetness * 0.19f);
                renderer.SetPropertyBlock(properties, 0);
            }

            foreach (Renderer leaf in leaves)
            {
                if (wetness == 0f && color == summerColor)
                {
                    leaf.SetPropertyBlock(null, 0);
                    continue;
                }
                properties.Clear();
                properties.SetTexture(ColorMap, color);
                properties.SetColor(ColorTint, Color.Lerp(Color.white, new Color(0.78f, 0.81f, 0.76f), wetness));
                properties.SetFloat(SmoothnessMin, wetness * 0.27f);
                leaf.SetPropertyBlock(properties, 0);
            }
        }
    }
}
