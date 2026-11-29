using UnityEngine;
using UnityEngine.Rendering;

namespace Evoria.Environment
{
    [DisallowMultipleComponent]
    public sealed class FirstValleyMeadow : MonoBehaviour
    {
        private const float DetailEnd = 34f;
        private const float CoverEnd = 104f;
        private static readonly int ViewPosition = Shader.PropertyToID("_EvoriaMeadowView");
        private static readonly int Distances = Shader.PropertyToID("_EvoriaMeadowDistances");
        private static readonly Vector4 FadeDistances = new Vector4(23f, DetailEnd, 78f, CoverEnd);

        [SerializeField] private Camera view;
        [SerializeField] private FirstValleyMeadowLayout layout;
        [SerializeField] private Material material;
        [SerializeField] private Mesh nearTuft;
        [SerializeField] private Mesh farTuft;

        private readonly Plane[] planes = new Plane[6];

#if UNITY_EDITOR
        public bool Bind(Camera camera, FirstValleyMeadowLayout meadow, Material surface, Mesh detail, Mesh distance)
        {
            if (view == camera && layout == meadow && material == surface && nearTuft == detail && farTuft == distance)
                return false;

            view = camera;
            layout = meadow;
            material = surface;
            nearTuft = detail;
            farTuft = distance;
            return true;
        }
#endif

        private void LateUpdate()
        {
            if (!SystemInfo.supportsInstancing || view == null || !view.isActiveAndEnabled || layout == null ||
                material == null || !material.enableInstancing || nearTuft == null || farTuft == null)
                return;

            Vector3 eye = view.transform.position;
            Shader.SetGlobalVector(ViewPosition, eye);
            Shader.SetGlobalVector(Distances, FadeDistances);
            GeometryUtility.CalculateFrustumPlanes(view, planes);

            var draw = new RenderParams(material)
            {
                camera = view,
                layer = gameObject.layer,
                receiveShadows = true,
                shadowCastingMode = ShadowCastingMode.Off,
                motionVectorMode = MotionVectorGenerationMode.Object,
                lightProbeUsage = LightProbeUsage.Off
            };

            foreach (var tile in layout.Tiles)
            {
                // Match the shader's horizontal distance even when looking across a steep valley.
                Vector3 point = new Vector3(eye.x, tile.Bounds.center.y, eye.z);
                float distance = tile.Bounds.SqrDistance(point);
                if (distance >= CoverEnd * CoverEnd || !GeometryUtility.TestPlanesAABB(planes, tile.Bounds))
                    continue;

                draw.worldBounds = tile.Bounds;
                Mesh tuft = distance < DetailEnd * DetailEnd ? nearTuft : farTuft;
                Graphics.RenderMeshInstanced(draw, tuft, 0, tile.Tufts);
            }
        }
    }
}
