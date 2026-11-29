using System;
using UnityEngine;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class SequoiaEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform axis;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int CoatMask = Shader.PropertyToID("_CoatMask");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly Vector4 MaximumBend = new(0.19f, 0.89f, 2.30f, 3.25f);
        private static readonly Vector4 Rate = new(0.41f, 0.87f, 2.14f, 4.62f);

        [SerializeField] private WindJoint[] joints = Array.Empty<WindJoint>();
        [SerializeField] private Renderer[] bark = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] foliage = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] snow = Array.Empty<Renderer>();
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float gust;
        [SerializeField, Range(0f, 1f)] private float targetWetness;
        [SerializeField] private bool winterCover;

        private MaterialPropertyBlock wetProperties;
        private Vector3 smoothedWind;
        private float wetness;
        private float appliedWetness;
        private float phaseOffset;
        private bool wasBending;

        public float SurfaceWetness => wetness;
        public bool WinterCover => winterCover;

        public void Configure(WindJoint[] axes, Renderer[] wood, Renderer[] sprays, Renderer[] winter)
        {
            joints = axes;
            bark = wood;
            foliage = sprays;
            snow = winter;
        }

        private void Awake()
        {
            Vector3 position = transform.position;
            phaseOffset = position.x * 0.131f + position.z * 0.173f;
            SetWinterCover(winterCover);
            if (targetWetness > 0f)
                SetSurfaceWetness(targetWetness, true);
        }

        public void SetWind(Vector3 worldMetersPerSecond, float gustFraction = 0f)
        {
            windMetersPerSecond = Vector3.ProjectOnPlane(worldMetersPerSecond, Vector3.up);
            gust = Mathf.Clamp01(gustFraction);
        }

        public void SetSurfaceWetness(float fraction, bool immediate = false)
        {
            targetWetness = Mathf.Clamp01(fraction);
            if (immediate)
            {
                wetness = targetWetness;
                ApplyWetness();
            }
        }

        public void SetWinterCover(bool enabled)
        {
            winterCover = enabled;
            foreach (Renderer renderer in snow)
                renderer.forceRenderingOff = !enabled;
        }

        private void LateUpdate()
        {
            float delta = Time.deltaTime;
            if (!Mathf.Approximately(wetness, targetWetness))
                wetness = Mathf.MoveTowards(wetness, targetWetness, delta * (targetWetness > wetness ? 0.20f : 0.051f));
            if (Mathf.Abs(wetness - appliedWetness) >= 0.02f || wetness == targetWetness && wetness != appliedWetness)
                ApplyWetness();

            if (windMetersPerSecond.sqrMagnitude < 0.0025f && !wasBending)
                return;

            float proportion = 1f - Mathf.Exp(-delta * 3f);
            smoothedWind = Vector3.Lerp(smoothedWind, windMetersPerSecond, proportion);
            if (smoothedWind.sqrMagnitude < 0.0025f)
            {
                RestoreWindPose();
                return;
            }

            Vector3 lean = Vector3.Cross(Vector3.up, smoothedWind.normalized);
            float strength = Mathf.Clamp01(smoothedWind.magnitude / 14f) * Mathf.Lerp(0.75f, 1.20f, gust);
            foreach (WindJoint joint in joints)
            {
                int tier = joint.tier;
                float theta = phaseOffset + joint.phase + Time.time * Rate[tier];
                float pulse = Mathf.Sin(theta);
                float bias = tier == 0 ? 0.70f : 0.44f;
                Vector3 lateral = Vector3.Cross(lean, Vector3.up) * (0.16f * Mathf.Cos(theta * 0.63f + joint.phase));
                Vector3 parentTorque = joint.axis.parent.InverseTransformDirection(lean + lateral);
                joint.axis.localRotation = Quaternion.AngleAxis(MaximumBend[tier] * strength * (bias + (1f - bias) * pulse),
                    parentTorque) * joint.rest;
            }
            wasBending = true;
        }

        private void RestoreWindPose()
        {
            if (wasBending)
                foreach (WindJoint joint in joints)
                    joint.axis.localRotation = joint.rest;
            wasBending = false;
        }

        private void OnDisable()
        {
            RestoreWindPose();
            smoothedWind = Vector3.zero;
        }

        private void ApplyWetness()
        {
            if (wetness == 0f && appliedWetness == 0f)
                return;
            appliedWetness = wetness;
            wetProperties ??= new MaterialPropertyBlock();
            foreach (Renderer renderer in bark)
            {
                renderer.GetPropertyBlock(wetProperties, 0);
                wetProperties.SetColor(BaseColor, Color.Lerp(Color.white, new Color(0.60f, 0.58f, 0.53f), wetness));
                wetProperties.SetFloat(SmoothnessMin, wetness * 0.21f);
                wetProperties.SetFloat(CoatMask, wetness * 0.69f);
                renderer.SetPropertyBlock(wetProperties, 0);
            }
            foreach (Renderer renderer in foliage)
            {
                renderer.GetPropertyBlock(wetProperties, 0);
                wetProperties.SetColor(BaseColor, Color.Lerp(Color.white, new Color(0.82f, 0.85f, 0.81f), wetness));
                wetProperties.SetFloat(SmoothnessMin, wetness * 0.14f);
                renderer.SetPropertyBlock(wetProperties, 0);
            }
        }
    }
}
