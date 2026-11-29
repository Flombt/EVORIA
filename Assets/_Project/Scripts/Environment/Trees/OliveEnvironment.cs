using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum OliveSeason { Evergreen, Flowering, Fruiting, DryStress }

    [DisallowMultipleComponent]
    public sealed class OliveEnvironment : MonoBehaviour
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
        [SerializeField] private Renderer[] wood = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] leaves = Array.Empty<Renderer>();
        [SerializeField] private GameObject flowers;
        [SerializeField] private GameObject fruits;
        [SerializeField] private OliveSeason season = OliveSeason.Fruiting;
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float wetnessTarget;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly Vector4 WindDegrees = new(0.24f, 0.65f, 1.39f, 2.45f);
        private static readonly Vector4 WindRates = new(0.66f, 1.28f, 2.34f, 6.23f);
        private MaterialPropertyBlock surface;
        private float wetness;
        private float appliedWetness;
        private bool windWasActive;
        private float instancePhase;

        public OliveSeason Season => season;
        public float SurfaceWetness => wetness;

        public void Configure(WindJoint[] windJoints, Renderer[] bark, Renderer[] foliage,
            GameObject bloom, GameObject fruit)
        {
            joints = windJoints;
            wood = bark;
            leaves = foliage;
            flowers = bloom;
            fruits = fruit;
        }

        private void Awake()
        {
            Vector3 position = transform.position;
            instancePhase = position.x * 0.39f + position.z * 0.51f + transform.eulerAngles.y * Mathf.Deg2Rad;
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

        public void SetSeason(OliveSeason value)
        {
            season = value;
            if (flowers != null)
                flowers.SetActive(value == OliveSeason.Flowering);
            if (fruits != null)
                fruits.SetActive(value == OliveSeason.Fruiting);
            ApplySurface();
        }

        private void Update()
        {
            float rate = wetnessTarget > wetness ? 0.30f : 0.071f;
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, Time.deltaTime * rate);
            if (Mathf.Abs(wetness - appliedWetness) >= 0.012f || appliedWetness != wetness && wetness == wetnessTarget)
                ApplySurface();

            Vector3 wind = Vector3.ProjectOnPlane(windMetersPerSecond, Vector3.up);
            bool active = wind.sqrMagnitude >= 0.0049f;
            if (active)
                AnimateWind(wind, Time.time);
            else if (windWasActive)
                RestorePose();
            windWasActive = active;
        }

        private void OnDisable()
        {
            if (windWasActive)
                RestorePose();
            windWasActive = false;
        }

        private void AnimateWind(Vector3 wind, float time)
        {
            float speed = Mathf.Clamp01(wind.magnitude / 16f);
            float load = speed * Mathf.Lerp(0.39f, 1f, speed);
            Vector3 bendDirection = Vector3.Cross(Vector3.up, wind).normalized;
            Vector3 torsion = Vector3.Cross(bendDirection, Vector3.up);
            foreach (WindJoint joint in joints)
            {
                float phase = instancePhase + joint.phase;
                float sway = Mathf.Sin(phase + time * WindRates[joint.tier]);
                float roll = Mathf.Cos(phase * 0.73f + time * WindRates[joint.tier] * 0.61f);
                Vector3 axis = joint.axis.parent.InverseTransformDirection(bendDirection + torsion * (roll * 0.22f));
                float displacement = WindDegrees[joint.tier] * load * (0.58f + sway * 0.40f);
                joint.axis.localRotation = Quaternion.AngleAxis(displacement, axis) * joint.rest;
            }
        }

        private void RestorePose()
        {
            foreach (WindJoint joint in joints)
                joint.axis.localRotation = joint.rest;
        }

        private void ApplySurface()
        {
            appliedWetness = wetness;
            surface ??= new MaterialPropertyBlock();
            Color barkColor = Color.Lerp(Color.white, new Color(0.57f, 0.54f, 0.51f), wetness);
            Apply(wood, barkColor, wetness * 0.28f, wetness > 0f);
            Color foliage = season == OliveSeason.DryStress ? new Color(1.05f, 0.96f, 0.88f) : Color.white;
            foliage *= Mathf.Lerp(1f, 0.82f, wetness);
            foliage.a = 1f;
            Apply(leaves, foliage, wetness * 0.36f, wetness > 0f || season == OliveSeason.DryStress);
        }

        private void Apply(Renderer[] renderers, Color color, float smoothness, bool enabled)
        {
            surface.Clear();
            surface.SetColor(BaseColor, color);
            surface.SetFloat(SmoothnessMin, smoothness);
            foreach (Renderer renderer in renderers)
                renderer.SetPropertyBlock(enabled ? surface : null);
        }
    }
}
