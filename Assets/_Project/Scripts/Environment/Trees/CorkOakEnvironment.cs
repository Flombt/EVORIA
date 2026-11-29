using System;
using UnityEngine;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class CorkOakEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform transform;
            public Quaternion rest;
            public int tier;
            public float phase;
        }

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly Vector4 WindAngle = new(0.55f, 1.7f, 2.4f, 4.2f);
        private static readonly Vector4 WindRate = new(0.71f, 1.16f, 2.24f, 5.26f);

        [SerializeField] private WindJoint[] joints;
        [SerializeField] private Renderer[] bark;
        [SerializeField] private Renderer[] foliage;
        [SerializeField, Range(0f, 1f)] private float targetWetness;
        [SerializeField, Range(0f, 1f)] private float targetDrought;
        [SerializeField, Min(0.01f)] private float responsePerSecond = 0.32f;

        private MaterialPropertyBlock properties;
        private float wetness;
        private float drought;
        private Vector3 requestedWind;
        private Vector3 currentWind;

        public float SurfaceWetness => wetness;

        public void Configure(WindJoint[] windJoints, Renderer[] wood, Renderer[] leaves)
        {
            joints = windJoints;
            bark = wood;
            foliage = leaves;
        }

        public void SetWind(Vector3 worldMetersPerSecond) => requestedWind = Vector3.ClampMagnitude(worldMetersPerSecond, 24f);

        public void SetClimate(float surfaceWetness, float droughtStress, bool immediate = false)
        {
            targetWetness = Mathf.Clamp01(surfaceWetness);
            targetDrought = Mathf.Clamp01(droughtStress);
            if (immediate)
                Apply(targetWetness, targetDrought);
        }

        private void Update()
        {
            if (wetness == targetWetness && drought == targetDrought)
                return;

            float step = responsePerSecond * Time.deltaTime;
            Apply(Mathf.MoveTowards(wetness, targetWetness, step), Mathf.MoveTowards(drought, targetDrought, step));
        }

        private void LateUpdate()
        {
            if (joints == null || joints.Length == 0 || (requestedWind == Vector3.zero && currentWind == Vector3.zero))
                return;

            currentWind = Vector3.MoveTowards(currentWind, requestedWind, 16f * Time.deltaTime);
            Vector3 horizontal = Vector3.ProjectOnPlane(currentWind, Vector3.up);
            float speed = Mathf.Clamp01(horizontal.magnitude / 14f);
            Vector3 bend = Vector3.Cross(Vector3.up, horizontal).normalized;
            float phase = (0.173f * transform.position.x + 0.097f * transform.position.z) % 6.283185f;
            float time = Time.time;
            foreach (var joint in joints)
            {
                if (speed <= 0.001f)
                {
                    joint.transform.localRotation = joint.rest;
                    continue;
                }
                float response = 0.65f + 0.35f * Mathf.Sin(time * WindRate[joint.tier] + joint.phase + phase);
                float angle = WindAngle[joint.tier] * speed * response;
                Vector3 localBend = joint.transform.parent.InverseTransformDirection(bend);
                joint.transform.localRotation = Quaternion.AngleAxis(angle, localBend) * joint.rest;
            }
        }

        private void Apply(float wet, float dry)
        {
            wetness = wet;
            drought = dry;
            properties ??= new MaterialPropertyBlock();
            ApplyTo(bark, wet > 0, Color.Lerp(Color.white, new Color(0.42f, 0.39f, 0.34f), wet), 0.35f * wet);
            Color leaf = Color.Lerp(Color.white, new Color(1.02f, 0.86f, 0.61f), dry);
            ApplyTo(foliage, wet > 0 || dry > 0, leaf, 0.24f * wet);
        }

        private void ApplyTo(Renderer[] renderers, bool active, Color tint, float smoothnessMin)
        {
            if (renderers == null)
                return;

            foreach (var renderer in renderers)
            {
                if (renderer == null)
                    continue;
                if (active)
                {
                    properties.SetColor(BaseColor, tint);
                    properties.SetFloat(SmoothnessMin, smoothnessMin);
                    properties.SetFloat(SmoothnessMax, 1f);
                }
                renderer.SetPropertyBlock(active ? properties : null, 0);
            }
        }
    }
}
