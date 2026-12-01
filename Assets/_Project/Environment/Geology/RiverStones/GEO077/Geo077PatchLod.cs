using UnityEngine;
using UnityEngine.Rendering;

namespace Evoria.Geology
{
    [DisallowMultipleComponent]
    [RequireComponent(typeof(LODGroup))]
    public sealed class Geo077PatchLod : MonoBehaviour
    {
        [SerializeField, Min(0.001f)] private float maxIntermediateAxis = 0.028f;
        [SerializeField, Min(1f)] private float transitionPixels = 6f;
        [SerializeField] private Bounds patchBounds = new(Vector3.zero, new Vector3(.62f, .03f, .42f));

        private LODGroup group;
        public int CurrentLod { get; private set; } = -1;

        private void OnEnable()
        {
            group = GetComponent<LODGroup>();
            RenderPipelineManager.beginCameraRendering += EvaluateCamera;
        }

        private void OnDisable()
        {
            RenderPipelineManager.beginCameraRendering -= EvaluateCamera;
            if (group && group.enabled && group.gameObject.activeInHierarchy)
                group.ForceLOD(-1);
            CurrentLod = -1;
        }

        public float ProjectedIntermediatePixels(Camera camera)
        {
            var forward = camera.transform.forward;
            var center = transform.TransformPoint(patchBounds.center);
            var extent = patchBounds.extents;
            float depth = Vector3.Dot(center - camera.transform.position, forward);
            depth -= Mathf.Abs(Vector3.Dot(transform.TransformVector(Vector3.right * extent.x), forward));
            depth -= Mathf.Abs(Vector3.Dot(transform.TransformVector(Vector3.up * extent.y), forward));
            depth -= Mathf.Abs(Vector3.Dot(transform.TransformVector(Vector3.forward * extent.z), forward));
            var scale = transform.lossyScale;
            float axis = maxIntermediateAxis * Mathf.Max(Mathf.Abs(scale.x), Mathf.Abs(scale.z));
            float focalPixels = .5f * camera.scaledPixelHeight * Mathf.Abs(camera.projectionMatrix.m11);
            return axis * focalPixels / (camera.orthographic ? 1f : Mathf.Max(depth, camera.nearClipPlane));
        }

        private void EvaluateCamera(ScriptableRenderContext context, Camera camera)
        {
            if (camera.cameraType != CameraType.Game)
                return;
            int next = ProjectedIntermediatePixels(camera) >= transitionPixels ? 0 : 1;
            if (next != CurrentLod)
            {
                group.ForceLOD(next);
                CurrentLod = next;
            }
        }
    }
}
