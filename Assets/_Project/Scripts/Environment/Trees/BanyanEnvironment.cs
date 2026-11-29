using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum BanyanSeason { Mature, DrySeasonStress }

    [DisallowMultipleComponent]
    public sealed class BanyanEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform axis;
            public Quaternion rest;
            public float phase;
            public float degrees;
            public float rate;
        }

        [SerializeField] private WindJoint[] joints = Array.Empty<WindJoint>();
        [SerializeField] private Renderer[] woody = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] leaves = Array.Empty<Renderer>();
        [SerializeField] private Vector3 windMetersPerSecond;
        [SerializeField, Range(0f, 1f)] private float wetnessTarget;
        [SerializeField] private BanyanSeason season;

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int Coat = Shader.PropertyToID("_CoatMask");
        private static readonly int SmoothMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly Color StressTint = new(1.06f, .84f, .61f);
        private static readonly Color WetBarkTint = new(.60f, .58f, .53f);
        private static readonly Color WetLeafTint = new(.79f, .82f, .73f);

        private MaterialPropertyBlock properties;
        private float wetness;
        private float appliedWetness;
        private float strength;
        private Vector3 lastDirection;

        public float SurfaceWetness => wetness;

        public void Configure(WindJoint[] skeleton, Renderer[] woodSurfaces, Renderer[] leafSurfaces)
        {
            joints = skeleton;
            woody = woodSurfaces;
            leaves = leafSurfaces;
        }

        private void OnEnable()
        {
            wetness = wetnessTarget;
            if (wetness > 0f || season == BanyanSeason.DrySeasonStress || properties != null)
                ApplySurfaces();
        }

        public void SetWind(Vector3 worldMetersPerSecond) => windMetersPerSecond = worldMetersPerSecond;

        public void SetSurfaceWetness(float target, bool immediate = false)
        {
            wetnessTarget = Mathf.Clamp01(target);
            if (!immediate)
                return;
            wetness = wetnessTarget;
            ApplySurfaces();
        }

        public void SetSeason(BanyanSeason value)
        {
            if (season == value)
                return;
            season = value;
            ApplySurfaces();
        }

        private void LateUpdate()
        {
            float elapsed = Time.deltaTime;
            wetness = Mathf.MoveTowards(wetness, wetnessTarget, elapsed * (wetnessTarget > wetness ? .22f : .061f));
            if (Mathf.Abs(wetness - appliedWetness) >= .018f || wetness == wetnessTarget && wetness != appliedWetness)
                ApplySurfaces();

            Vector3 wind = Vector3.ProjectOnPlane(windMetersPerSecond, Vector3.up);
            float speed = wind.magnitude;
            if (speed > .015f)
                lastDirection = wind / speed;
            float oldStrength = strength;
            strength = Mathf.MoveTowards(strength, Mathf.Clamp01(speed / 15f), elapsed * 1.9f);
            if (strength > .0001f)
                Bend(Time.time);
            else if (oldStrength > 0f)
                ResetJoints();
        }

        private void Bend(float time)
        {
            Vector3 position = transform.position;
            float phase = position.x * .243f + position.z * .387f;
            Vector3 downwind = Vector3.Cross(Vector3.up, lastDirection);
            foreach (WindJoint joint in joints)
            {
                float angle = phase + joint.phase + time * joint.rate;
                float gust = .33f + .59f * Mathf.Sin(angle) + .08f * Mathf.Sin(angle * 2.3f);
                Vector3 worldAxis = downwind + lastDirection * (.23f * Mathf.Cos(angle * .71f));
                Vector3 localAxis = joint.axis.parent.InverseTransformDirection(worldAxis);
                joint.axis.localRotation = Quaternion.AngleAxis(strength * joint.degrees * gust, localAxis) * joint.rest;
            }
        }

        private void OnDisable()
        {
            if (strength > 0f)
                ResetJoints();
            strength = 0f;
        }

        private void ResetJoints()
        {
            foreach (WindJoint joint in joints)
                joint.axis.localRotation = joint.rest;
        }

        private void ApplySurfaces()
        {
            properties ??= new MaterialPropertyBlock();
            appliedWetness = wetness;
            foreach (Renderer renderer in woody)
            {
                Color dry = renderer.sharedMaterial.GetColor(BaseColor);
                ApplySurface(renderer, dry * Color.Lerp(Color.white, WetBarkTint, wetness), .52f, .20f);
            }

            Color condition = season == BanyanSeason.DrySeasonStress ? StressTint : Color.white;
            foreach (Renderer renderer in leaves)
            {
                Color dry = renderer.sharedMaterial.GetColor(BaseColor);
                ApplySurface(renderer, dry * condition * Color.Lerp(Color.white, WetLeafTint, wetness), .43f, .28f);
            }
        }

        private void ApplySurface(Renderer target, Color color, float coat, float smooth)
        {
            target.GetPropertyBlock(properties);
            properties.SetColor(BaseColor, color);
            properties.SetFloat(Coat, wetness * coat);
            properties.SetFloat(SmoothMin, wetness * smooth);
            properties.SetFloat(SmoothMax, 1f);
            target.SetPropertyBlock(properties);
        }
    }
}
