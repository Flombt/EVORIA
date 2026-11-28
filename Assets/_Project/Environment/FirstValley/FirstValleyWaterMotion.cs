using UnityEngine;

namespace Evoria.Environment
{
    [DisallowMultipleComponent]
    [RequireComponent(typeof(MeshRenderer))]
    public sealed class FirstValleyWaterMotion : MonoBehaviour
    {
        private static readonly int BaseMapTransform = Shader.PropertyToID("_BaseColorMap_ST");
        [SerializeField] private Vector2 scrollPerSecond = new Vector2(.018f, -.032f);

        private MeshRenderer surface;
        private MaterialPropertyBlock properties;
        private Vector2 tiling;
        private Vector2 offset;
        private Vector2 phase;
        private float rippleSpeed = 1f;

        public void SetRainIntensity(float intensity)
        {
            rippleSpeed = Mathf.Lerp(1f, 1.6f, Mathf.Clamp01(intensity));
        }

        private void OnEnable()
        {
            surface = GetComponent<MeshRenderer>();
            var material = surface.sharedMaterial;
            if (material == null || !material.HasProperty("_BaseColorMap"))
                return;

            tiling = material.GetTextureScale("_BaseColorMap");
            offset = material.GetTextureOffset("_BaseColorMap");
            properties = new MaterialPropertyBlock();
        }

        private void LateUpdate()
        {
            if (properties == null)
                return;

            var step = scrollPerSecond * (Time.deltaTime * rippleSpeed);
            phase.x = Mathf.Repeat(phase.x + step.x, 1f);
            phase.y = Mathf.Repeat(phase.y + step.y, 1f);
            ApplyOffset(offset.x + phase.x, offset.y + phase.y);
        }

        private void OnDisable()
        {
            if (properties != null && surface != null)
                ApplyOffset(offset.x, offset.y);
            properties = null;
        }

        private void ApplyOffset(float x, float y)
        {
            surface.GetPropertyBlock(properties);
            properties.SetVector(BaseMapTransform, new Vector4(tiling.x, tiling.y, x, y));
            surface.SetPropertyBlock(properties);
        }
    }
}
