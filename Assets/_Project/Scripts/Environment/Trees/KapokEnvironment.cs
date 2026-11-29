using System;
using UnityEngine;

namespace Evoria.Trees
{
    public enum KapokPhenology { Foliated, Leafless, Bloom, GreenFruit, RipeFruit }

    [DisallowMultipleComponent]
    public sealed class KapokEnvironment : MonoBehaviour
    {
        [Serializable]
        public struct WindJoint
        {
            public Transform axis;
            public Quaternion rest;
            [Range(0, 2)] public int tier;
            public float phase;
        }

        private static readonly int BaseColor = Shader.PropertyToID("_BaseColor");
        private static readonly int SmoothnessMin = Shader.PropertyToID("_SmoothnessRemapMin");
        private static readonly int SmoothnessMax = Shader.PropertyToID("_SmoothnessRemapMax");
        private static readonly Vector3 Degrees = new(1.22f, 2.6f, 4.6f);
        private static readonly Vector3 Frequency = new(.63f, 1.68f, 4.7f);

        [SerializeField] private WindJoint[] joints = Array.Empty<WindJoint>();
        [SerializeField] private Renderer[] wood = Array.Empty<Renderer>();
        [SerializeField] private Renderer[] leaves = Array.Empty<Renderer>();
        [SerializeField] private GameObject bloom;
        [SerializeField] private GameObject greenFruit;
        [SerializeField] private GameObject ripeFruit;
        [SerializeField] private KapokPhenology phenology = KapokPhenology.Foliated;

        private MaterialPropertyBlock properties;
        private Vector3 targetWind;
        private Vector3 filteredWind;
        private float targetWetness;
        private float phase;
        private float lastAppliedWetness = -1f;
        private bool moving;

        public KapokPhenology Phenology => phenology;
        public float SurfaceWetness { get; private set; }

        public void Configure(WindJoint[] windJoints, Renderer[] woodySurfaces, Renderer[] foliage,
            GameObject flowering, GameObject immatureFruit, GameObject matureFruit)
        {
            joints = windJoints;
            wood = woodySurfaces;
            leaves = foliage;
            bloom = flowering;
            greenFruit = immatureFruit;
            ripeFruit = matureFruit;
            SetPhenology(KapokPhenology.Foliated);
        }

        private void Awake()
        {
            Vector3 position = transform.position;
            phase = position.x * .131f + position.z * .173f;
            SetPhenology(phenology);
        }

        public void SetPhenology(KapokPhenology state)
        {
            phenology = state;
            foreach (Renderer leaf in leaves)
                leaf.enabled = state == KapokPhenology.Foliated;
            if (bloom != null)
                bloom.SetActive(state == KapokPhenology.Bloom);
            if (greenFruit != null)
                greenFruit.SetActive(state == KapokPhenology.GreenFruit);
            if (ripeFruit != null)
                ripeFruit.SetActive(state == KapokPhenology.RipeFruit);
        }

        public void SetWind(Vector3 worldMetersPerSecond)
        {
            worldMetersPerSecond.y = 0f;
            targetWind = Vector3.ClampMagnitude(worldMetersPerSecond, 24f);
        }

        public void SetSurfaceWetness(float value, bool immediate = false)
        {
            targetWetness = Mathf.Clamp01(value);
            if (!immediate)
                return;

            SurfaceWetness = targetWetness;
            ApplyWetness();
        }

        private void LateUpdate()
        {
            float delta = Time.deltaTime;
            float response = targetWind.sqrMagnitude > filteredWind.sqrMagnitude ? 2.7f : 1.88f;
            filteredWind = Vector3.Lerp(filteredWind, targetWind, 1 - Mathf.Exp(-response * delta));
            if (filteredWind.sqrMagnitude > .0025f)
            {
                Bend(Time.time);
                moving = true;
            }
            else if (moving)
            {
                ResetBend();
            }

            float rate = targetWetness > SurfaceWetness ? .36f : .11f;
            SurfaceWetness = Mathf.MoveTowards(SurfaceWetness, targetWetness, rate * delta);
            if (Mathf.Abs(SurfaceWetness - lastAppliedWetness) > .009f ||
                (SurfaceWetness == targetWetness && SurfaceWetness != lastAppliedWetness))
                ApplyWetness();
        }

        private void Bend(float time)
        {
            float speed = Mathf.Clamp01(filteredWind.magnitude / 15f);
            Vector3 cross = Vector3.Cross(Vector3.up, filteredWind).normalized;
            float gust = .72f + .28f * Mathf.Sin(time * .52f + phase * .5f);
            foreach (WindJoint joint in joints)
            {
                float wave = Mathf.Sin(time * Frequency[joint.tier] + joint.phase + phase);
                float angle = Degrees[joint.tier] * speed * gust * (.52f + .48f * wave);
                Quaternion parentRotation = joint.axis.parent.rotation;
                Vector3 bendingAxis = Quaternion.Inverse(parentRotation) * cross;
                joint.axis.localRotation = Quaternion.AngleAxis(angle, bendingAxis) * joint.rest;
            }
        }

        private void ResetBend()
        {
            foreach (WindJoint joint in joints)
                joint.axis.localRotation = joint.rest;
            filteredWind = Vector3.zero;
            moving = false;
        }

        private void ApplyWetness()
        {
            lastAppliedWetness = SurfaceWetness;
            // The input is the local condition provided by the environment; water transport is external.
            properties ??= new MaterialPropertyBlock();
            foreach (Renderer renderer in wood)
                SetWetness(renderer, new Color(.58f, .55f, .50f), .23f, .84f);
            foreach (Renderer renderer in leaves)
                SetWetness(renderer, new Color(.79f, .83f, .73f), .17f, 1f);
        }

        private void SetWetness(Renderer target, Color saturatedColor, float wetMin, float wetMax)
        {
            target.GetPropertyBlock(properties);
            properties.SetColor(BaseColor, Color.Lerp(Color.white, saturatedColor, SurfaceWetness));
            properties.SetFloat(SmoothnessMin, wetMin * SurfaceWetness);
            properties.SetFloat(SmoothnessMax, Mathf.Lerp(1f, wetMax, SurfaceWetness));
            target.SetPropertyBlock(properties);
        }

        private void OnDisable()
        {
            if (moving)
                ResetBend();
        }
    }
}
