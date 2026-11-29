using Evoria.Exploration;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace Evoria.Environment
{
    [DisallowMultipleComponent]
    [RequireComponent(typeof(MeshFilter), typeof(MeshRenderer))]
    public sealed class FirstValleyWaterMotion : LocomotionWater
    {
        private const int WakeCount = 10;
        private const float FootClearance = .035f;
        private const float StepDistance = .42f;
        private const float StepInterval = .23f;
        private static readonly int NormalMap = Shader.PropertyToID("_NormalMap");
        private static readonly int WorldRect = Shader.PropertyToID("_WorldRect");
        private static readonly int Flow = Shader.PropertyToID("_Flow");
        private static readonly int WaterTime = Shader.PropertyToID("_WaterTime");
        private static readonly int Rain = Shader.PropertyToID("_Rain");
        private static readonly int Wakes = Shader.PropertyToID("_Wakes");

        [SerializeField] private Shader normalShader;
        [SerializeField] private CharacterController player;
        [SerializeField] private Camera view;
        [SerializeField] private AudioSource entryAudio;
        [SerializeField] private int volumeLayer;
        [SerializeField] private bool stream;
        [SerializeField] private Vector2 downstream;

        private readonly Vector4[] wakes = new Vector4[WakeCount];
        private MeshRenderer surface;
        private Material normalGenerator;
        private MaterialPropertyBlock surfaceProperties;
        private RenderTexture normals;
        private Volume submergedVolume;
        private VolumeProfile submergedProfile;
        private Bounds bounds;
        private ImmersiveLocomotion locomotion;
        private Vector3[] points;
        private int[] triangles;
        private Vector2 lastStep;
        private int nextWake;
        private float lastStepTime;
        private float nextDrawTime;
        private float rainIntensity;
        private bool wading;

        public bool IsConfigured => normalShader != null;
        public bool HasEntryAudio => entryAudio != null && entryAudio.clip != null;

        public void Bind(Shader shader, CharacterController body, Camera camera,
            AudioSource splash, int layer, bool isStream, Vector2 flowDirection)
        {
            normalShader = shader;
            player = body;
            view = camera;
            entryAudio = splash;
            volumeLayer = layer;
            stream = isStream;
            downstream = flowDirection;
        }

        public void SetRainIntensity(float intensity) => rainIntensity = Mathf.Clamp01(intensity);
        public void SetEntryAudio(AudioSource source) => entryAudio = source;

        private void OnEnable()
        {
            if (!IsConfigured || view == null)
                return;

            surface = GetComponent<MeshRenderer>();
            locomotion = player != null ? player.GetComponent<ImmersiveLocomotion>() : null;
            var mesh = GetComponent<MeshFilter>().sharedMesh;
            if (mesh == null || !mesh.isReadable)
            {
                Debug.LogWarning("Regenerate the procedural water mesh before using its water motion.", this);
                return;
            }

            bounds = surface.bounds;
            points = mesh.vertices;
            triangles = mesh.triangles;
            for (int i = 0; i < points.Length; i++)
                points[i] = transform.TransformPoint(points[i]);

            CreateSubmergedVolume();
            if (!normalShader.isSupported || !SystemInfo.SupportsRenderTextureFormat(RenderTextureFormat.ARGB32))
                return;

            int width = stream ? 512 : 768;
            int height = stream ? 2048 : 1024;
            normals = new RenderTexture(width, height, 0, RenderTextureFormat.ARGB32, RenderTextureReadWrite.Linear)
            {
                name = stream ? "First Valley stream normals" : "First Valley basin normals",
                useMipMap = true,
                autoGenerateMips = false,
                filterMode = FilterMode.Trilinear,
                wrapMode = TextureWrapMode.Clamp
            };
            if (!normals.Create())
            {
                Destroy(normals);
                normals = null;
                return;
            }

            normalGenerator = new Material(normalShader);
            normalGenerator.SetVector(WorldRect, new Vector4(bounds.min.x, bounds.min.z, bounds.size.x, bounds.size.z));
            normalGenerator.SetVector(Flow, new Vector4(downstream.x, downstream.y, stream ? .55f : .035f, stream ? 1f : 0f));
            surfaceProperties = new MaterialPropertyBlock();
            nextDrawTime = 0f;
            DrawNormals(Time.timeSinceLevelLoad);
        }

        private void LateUpdate()
        {
            if (points == null)
                return;

            float now = Time.timeSinceLevelLoad;
            float immersion = DepthAt(view.transform.position);
            submergedVolume.weight = Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(.025f, .26f, immersion));

            if (player != null && player.enabled)
            {
                Bounds body = player.bounds;
                var feet = new Vector3(body.center.x, body.min.y, body.center.z);
                float depth = DepthAt(feet);
                bool inWater = depth > FootClearance && depth < 4f;
                var step = new Vector2(feet.x, feet.z);
                bool usesContactTiming = locomotion != null && locomotion.isActiveAndEnabled;
                if (inWater && (!wading ||
                    (!usesContactTiming && now - lastStepTime >= StepInterval &&
                     (step - lastStep).sqrMagnitude >= StepDistance * StepDistance)))
                {
                    float strength = wading ? Mathf.Lerp(.25f, .62f, Mathf.InverseLerp(.04f, .75f, depth)) : .78f;
                    RecordWake(step, now, strength);
                    if (!wading)
                    {
                        if (HasEntryAudio && !entryAudio.isPlaying)
                            entryAudio.Play();
                    }
                }
                wading = inWater;
            }
            else
            {
                wading = false;
            }

            if (normalGenerator != null && now >= nextDrawTime)
            {
                bool nearby = bounds.SqrDistance(view.transform.position) < 40f * 40f;
                float interval = nearby ? 1f / 30f : 1f / 10f;
                nextDrawTime = Mathf.Max(nextDrawTime + interval, now + .25f * interval);
                DrawNormals(now);
            }
        }

        private float DepthAt(Vector3 position) =>
            TryGetHeight(position, out float height) ? height - position.y : 0f;

        public override bool TryGetHeight(Vector3 position, out float height)
        {
            height = 0f;
            if (points == null || position.x < bounds.min.x || position.x > bounds.max.x ||
                position.z < bounds.min.z || position.z > bounds.max.z)
                return false;

            for (int i = 0; i < triangles.Length; i += 3)
            {
                Vector3 a = points[triangles[i]];
                Vector3 b = points[triangles[i + 1]] - a;
                Vector3 c = points[triangles[i + 2]] - a;
                Vector3 p = position - a;
                float determinant = b.x * c.z - b.z * c.x;
                if (Mathf.Abs(determinant) < .00001f)
                    continue;

                float u = (p.x * c.z - p.z * c.x) / determinant;
                float v = (b.x * p.z - b.z * p.x) / determinant;
                if (u >= -.00001f && v >= -.00001f && u + v <= 1.00001f)
                {
                    height = a.y + u * b.y + v * c.y;
                    return true;
                }
            }
            return false;
        }

        public override void EmitWake(Vector3 position, float strength)
        {
            if (wading && normalGenerator != null)
                RecordWake(new Vector2(position.x, position.z), Time.timeSinceLevelLoad, strength);
        }

        private void RecordWake(Vector2 position, float now, float strength)
        {
            wakes[nextWake] = new Vector4(position.x, position.y, now, strength);
            nextWake = (nextWake + 1) % WakeCount;
            lastStep = position;
            lastStepTime = now;
            nextDrawTime = now;
        }

        private void CreateSubmergedVolume()
        {
            var go = new GameObject("Submerged water volume") { layer = volumeLayer };
            go.transform.SetParent(transform, false);
            submergedVolume = go.AddComponent<Volume>();
            submergedVolume.isGlobal = true;
            submergedVolume.priority = 50f;
            submergedVolume.weight = 0f;
            submergedProfile = ScriptableObject.CreateInstance<VolumeProfile>();
            submergedVolume.sharedProfile = submergedProfile;

            var fog = submergedProfile.Add<Fog>();
            fog.enabled.Override(true);
            fog.colorMode.Override(FogColorMode.ConstantColor);
            fog.color.Override(new Color(.065f, .19f, .18f));
            fog.meanFreePath.Override(stream ? 7f : 9f);
            fog.baseHeight.Override(bounds.max.y);
            fog.maximumHeight.Override(bounds.max.y + 1f);
            var grade = submergedProfile.Add<ColorAdjustments>();
            grade.colorFilter.Override(new Color(.72f, .94f, .91f));
        }

        private void DrawNormals(float now)
        {
            if (!normals.IsCreated() && !normals.Create())
                return;

            normalGenerator.SetFloat(WaterTime, now);
            normalGenerator.SetFloat(Rain, rainIntensity);
            normalGenerator.SetVectorArray(Wakes, wakes);
            var previousTarget = RenderTexture.active;
            try
            {
                Graphics.Blit(Texture2D.blackTexture, normals, normalGenerator, 0);
                normals.GenerateMips();
            }
            finally
            {
                RenderTexture.active = previousTarget;
            }

            surface.GetPropertyBlock(surfaceProperties);
            surfaceProperties.SetTexture(NormalMap, normals);
            surface.SetPropertyBlock(surfaceProperties);
        }

        private void OnDisable()
        {
            if (surfaceProperties != null && surface != null && surface.sharedMaterial != null)
            {
                surface.GetPropertyBlock(surfaceProperties);
                surfaceProperties.SetTexture(NormalMap, surface.sharedMaterial.GetTexture(NormalMap));
                surface.SetPropertyBlock(surfaceProperties);
            }

            if (normals != null)
            {
                normals.Release();
                Destroy(normals);
            }
            if (normalGenerator != null)
                Destroy(normalGenerator);
            if (submergedVolume != null)
            {
                submergedVolume.weight = 0f;
                Destroy(submergedVolume.gameObject);
                foreach (var component in submergedProfile.components)
                    Destroy(component);
                Destroy(submergedProfile);
            }

            normals = null;
            normalGenerator = null;
            submergedVolume = null;
            submergedProfile = null;
            surfaceProperties = null;
            points = null;
            triangles = null;
            wading = false;
            nextWake = 0;
            System.Array.Clear(wakes, 0, wakes.Length);
        }
    }
}
