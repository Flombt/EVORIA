using System;
using System.Collections;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using Stopwatch = System.Diagnostics.Stopwatch;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class TreeLaboratoryRun : MonoBehaviour
    {
        [Serializable]
        public struct Pose
        {
            public Transform transform;
            public float horizontalFov;
            public TreeLabCondition condition;
            public int forcedLod;
            public float corkOakWetness;
            public Vector3 wind;
        }

        [SerializeField] private Camera diagnosticCamera;
        [SerializeField] private Camera explorationCamera;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private GameObject oak;
        [SerializeField] private Pose[] poses;
        [SerializeField] private Transform benchmarkPose;
        [SerializeField] private string diagnosticArgument;
        [SerializeField] private GameObject[] otherSubjects;
        [SerializeField] private Transform trunkSide;
        [SerializeField] private Transform contactRoot;
        [SerializeField] private Transform walkToPose;
        [SerializeField] private CorkOakEnvironment climate;
        [SerializeField] private ScotsPineEnvironment pine;
        [SerializeField] private float benchmarkInstanceSpacing;
        [SerializeField] private string[] benchmarkFoliagePrefixes = Array.Empty<string>();

        public event Action<Transform> ViewChanged;

        public void Configure(Camera diagnostic, Camera exploration, TreeLaboratoryLighting laboratoryLighting,
            GameObject tree, Pose[] capturePoses, Transform fieldView)
        {
            diagnosticCamera = diagnostic;
            explorationCamera = exploration;
            lighting = laboratoryLighting;
            oak = tree;
            poses = capturePoses;
            benchmarkPose = fieldView;
        }

        public void ConfigureAdditionalSubject(string argument, GameObject[] comparisonSubjects, Transform front,
            Transform root, Transform walkTo, CorkOakEnvironment environment)
        {
            diagnosticArgument = argument;
            otherSubjects = comparisonSubjects;
            trunkSide = front;
            contactRoot = root;
            walkToPose = walkTo;
            climate = environment;
        }

        public void ConfigurePine(ScotsPineEnvironment environment) => pine = environment;

        public void ConfigureBenchmarkLayout(float spacing, params string[] foliagePrefixes)
        {
            benchmarkInstanceSpacing = spacing;
            benchmarkFoliagePrefixes = foliagePrefixes;
        }

        private void Update()
        {
            if (walkToPose == null || Keyboard.current?.f12Key.wasPressedThisFrame != true)
                return;

            Transform rig = explorationCamera.transform.parent;
            var body = rig.GetComponent<CharacterController>();
            if (body != null)
                body.enabled = false;
            rig.SetPositionAndRotation(walkToPose.position, walkToPose.rotation);
            if (body != null)
                body.enabled = true;
        }

        private const int WarmupFrames = 100;
        private const int MeasuredFrames = 180;
        private const int Width = 2560;
        private const int Height = 1440;

        private void OnEnable()
        {
            if (climate != null)
                lighting.ConditionChanged += OnCorkOakCondition;
        }

        private void OnDisable()
        {
            if (climate != null)
                lighting.ConditionChanged -= OnCorkOakCondition;
        }

        private void OnCorkOakCondition(TreeLabCondition condition) =>
            climate.SetClimate(condition == TreeLabCondition.WetSurfaces ? 0.84f : 0f, 0f);

        private IEnumerator Start()
        {
            if (!Debug.isDebugBuild)
                yield break;

            string[] args = Environment.GetCommandLineArgs();
            string argument = string.IsNullOrEmpty(diagnosticArgument) ? "-evoria-tree-lab" : diagnosticArgument;
            int outputIndex = Array.IndexOf(args, argument);
            if (outputIndex < 0 || outputIndex + 1 == args.Length)
            {
                if ((pine != null || !string.IsNullOrEmpty(diagnosticArgument)) &&
                    args.Any(arg => arg.StartsWith("-evoria-", StringComparison.Ordinal) && arg.EndsWith("-lab", StringComparison.Ordinal)))
                    oak.SetActive(false);
                yield break;
            }

            if (otherSubjects != null)
                foreach (var other in otherSubjects)
                    if (other != null)
                        other.SetActive(false);
            string output = Path.GetFullPath(args[outputIndex + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            explorationCamera.transform.parent.gameObject.SetActive(false);
            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            diagnosticCamera.targetTexture = target;
            var request = new RenderPipeline.StandardRequest { destination = target };
            yield return new WaitForSecondsRealtime(2);
            WriteConfiguration(output);
            VerifyCollisions(output);
            if (!RenderPipeline.SupportsRenderRequest(diagnosticCamera, request))
                throw new InvalidOperationException("HDRP render requests are unavailable in this Player.");

            try
            {
                var lod = oak.GetComponent<LODGroup>();
                if (args.Contains("-evoria-tree-motion-only"))
                {
                    yield return InspectLodPath(output, request);
                }
                else
                {
                    foreach (Pose pose in poses)
                    {
                        SetPose(pose.transform, pose.horizontalFov);
                        SetCondition(pose.condition);
                        if (climate != null)
                            climate.SetClimate(pose.corkOakWetness, 0f, immediate: true);
                        if (pine != null)
                            pine.SetWind(pose.wind);
                        lod.ForceLOD(pose.forcedLod);
                        for (int i = 0; i < 18; i++)
                        {
                            RenderPipeline.SubmitRenderRequest(diagnosticCamera, request);
                            yield return null;
                        }
                        Capture(target, output, pose.transform.name);
                    }

                    lod.ForceLOD(-1);
                    SetCondition(TreeLabCondition.Daylight);
                    if (pine != null)
                    {
                        pine.SetWind(Vector3.zero);
                        if (args.Contains("-evoria-pine-check-wind"))
                            yield return VerifyPineWind(output, request);
                    }
                    if (climate != null && args.Contains("-evoria-cork-oak-check-wind"))
                        yield return VerifyCorkOakWind(output, request);
                    if (!args.Contains("-evoria-tree-captures-only"))
                        yield return Measure(output, request);
                }
            }
            finally
            {
                diagnosticCamera.targetTexture = null;
                target.Release();
                Destroy(target);
            }

            Debug.Log($"Tree Laboratory completed. Results: {output}");
            Application.Quit();
        }

        private void SetCondition(TreeLabCondition condition)
        {
            lighting.SetCondition(condition);
            if (climate != null)
                climate.SetClimate(condition == TreeLabCondition.WetSurfaces ? 0.84f : 0f, 0f, immediate: true);
            if (pine != null)
                pine.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 0.90f : 0f, immediate: true);
        }

        private IEnumerator VerifyCorkOakWind(string output, RenderPipeline.StandardRequest request)
        {
            var axes = oak.GetComponentsInChildren<Transform>();
            Transform fixedBase = axes.Single(axis => axis.name == "Wind_Fixed");
            Transform branch = axes.Single(axis => axis.name == "Wind_Shoot_East");
            Transform blade = axes.Single(axis => axis.name == "Wind_Blade_East");
            Vector3 start = branch.position;
            Vector3 basePosition = fixedBase.position;
            Quaternion rest = blade.localRotation;
            Pose pose = poses.Single(item => item.transform.name == "06-understory");
            SetPose(pose.transform, pose.horizontalFov);
            oak.GetComponent<LODGroup>().ForceLOD(0);
            SetCondition(TreeLabCondition.Daylight);
            float weak = 0, strong = 0, grounded = 0, flutter = 0;
            for (int frame = 0; frame < 16; frame++)
            {
                RenderPipeline.SubmitRenderRequest(diagnosticCamera, request);
                yield return null;
            }
            Capture(request.destination, output, "wind-rest");
            foreach (var (speed, name) in new[] { (3.5f, "wind-weak"), (14f, "wind-gust") })
            {
                climate.SetWind(Vector3.right * speed);
                float until = Time.realtimeSinceStartup + 1.25f;
                float displacement = 0f;
                while (Time.realtimeSinceStartup < until)
                {
                    RenderPipeline.SubmitRenderRequest(diagnosticCamera, request);
                    yield return null;
                    grounded = Mathf.Max(grounded, Vector3.Distance(basePosition, fixedBase.position));
                    displacement = Mathf.Max(displacement, Vector3.Distance(start, branch.position));
                    flutter = Mathf.Max(flutter, Quaternion.Angle(rest, blade.localRotation));
                }
                if (speed < 10f)
                    weak = displacement;
                else
                    strong = displacement;
                Capture(request.destination, output, name);
            }
            climate.SetWind(Vector3.zero);
            yield return new WaitForSecondsRealtime(1.6f);
            float recovery = Vector3.Distance(start, branch.position);
            string report = FormattableString.Invariant($"fixed_base_m={grounded:F6}\nweak_3.5mps_m={weak:F6}\ngust_14mps_m={strong:F6}\nblade_degrees={flutter:F4}\nrecovery_m={recovery:F6}\n");
            File.WriteAllText(Path.Combine(output, "CorkOakWind.txt"), report);
            if (grounded > 0.0001f || weak <= 0 || strong <= weak || flutter <= 0 || recovery > 0.003f)
                Debug.LogError("Cork oak wind validation failed. " + report);
            oak.GetComponent<LODGroup>().ForceLOD(-1);
        }

        private void SetPose(Transform point, float horizontalFov)
        {
            diagnosticCamera.transform.SetPositionAndRotation(point.position, point.rotation);
            diagnosticCamera.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, diagnosticCamera.aspect);
            ViewChanged?.Invoke(point);
        }

        private void WriteConfiguration(string directory)
        {
            var text = new StringBuilder()
                .AppendLine($"Unity {Application.unityVersion} | {SystemInfo.operatingSystem}")
                .AppendLine($"{SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsDeviceName} | {SystemInfo.graphicsMemorySize} MiB VRAM")
                .AppendLine($"{SystemInfo.processorType} | {SystemInfo.systemMemorySize} MiB RAM")
                .AppendLine($"Quality={QualitySettings.names[QualitySettings.GetQualityLevel()]} | HDRP target={Width}x{Height}")
                .AppendLine($"FrameTimingManager enabled={FrameTimingManager.IsFeatureEnabled()} | Warmup={WarmupFrames} | Frames={MeasuredFrames}")
                .AppendLine("TAA, fixed camera, offscreen HDRP render, VSync off, no dynamic resolution. A one-pixel readback synchronizes each timed request.");
            foreach (Pose pose in poses)
                text.AppendLine(FormattableString.Invariant($"{pose.transform.name}: {pose.transform.position.ToString("F3", CultureInfo.InvariantCulture)} / {pose.transform.rotation.eulerAngles.ToString("F2", CultureInfo.InvariantCulture)} / HFOV {pose.horizontalFov} / {pose.condition} / forced LOD {pose.forcedLod}"));
            File.WriteAllText(Path.Combine(directory, "Configuration.txt"), text.ToString());
        }

        private void VerifyCollisions(string directory)
        {
            Physics.SyncTransforms();
            var anchors = oak.GetComponentsInChildren<Transform>();
            Vector3 forward = Vector3.ProjectOnPlane((trunkSide != null ? trunkSide : anchors.Single(t => t.name == "Anchor_Cavity")).position - oak.transform.position, Vector3.up).normalized;
            Vector3 rootCenter = (contactRoot != null ? contactRoot : anchors.Single(t => t.name == "Anchor_Root_CreekShoulder")).position;
            var colliders = oak.GetComponentsInChildren<Collider>();
            var stemRay = new Ray(oak.transform.position + forward * 5f + Vector3.up * 1.65f, -forward);
            var rootRay = new Ray(rootCenter + Vector3.up * 3f, Vector3.down);
            var groundRay = new Ray((walkToPose != null ? walkToPose.position : explorationCamera.transform.position) + Vector3.up * 5f, Vector3.down);
            bool stem = Raycast(colliders, stemRay, 5f, out RaycastHit stemHit);
            bool root = Raycast(colliders, rootRay, 3.25f, out RaycastHit rootHit);
            bool ground = Physics.Raycast(groundRay, out RaycastHit groundHit, 10f) && groundHit.collider.name == "TreeLaboratory_Ground";
            static string Result(string name, bool hit, float distance) => hit
                ? FormattableString.Invariant($"{name}=Hit at {distance:F3} m")
                : $"{name}=Miss";
            string report = string.Join("\n", Result("Stem", stem, stemHit.distance), Result("Root", root, rootHit.distance),
                Result("Ground", ground, groundHit.distance)) + "\n";
            File.WriteAllText(Path.Combine(directory, "Collisions.txt"), report);
            if (!stem || !root || !ground)
                Debug.LogError("Tree Laboratory collision check failed. " + report);
        }

        private static bool Raycast(Collider[] colliders, Ray ray, float distance, out RaycastHit nearest)
        {
            nearest = default;
            bool found = false;
            foreach (var collider in colliders)
            {
                if (!collider.Raycast(ray, out RaycastHit hit, distance))
                    continue;
                nearest = hit;
                distance = hit.distance;
                found = true;
            }
            return found;
        }

        private IEnumerator VerifyPineWind(string output, RenderPipeline.StandardRequest request)
        {
            Transform[] axes = oak.GetComponentsInChildren<Transform>(true);
            Transform baseAxis = axes.Single(t => t.name == "Wind_Anchored");
            Transform spray = axes.Single(t => t.name == "Wind_Spray_WestCrook");
            Vector3 anchor = baseAxis.position;
            Quaternion rest = spray.rotation;
            float bend = 0;
            float drift = 0;
            SetPose(benchmarkPose, 70f);
            oak.GetComponent<LODGroup>().ForceLOD(0);
            pine.SetWind(Vector3.right * 14f);
            for (int i = 0; i < 36; i++)
            {
                RenderPipeline.SubmitRenderRequest(diagnosticCamera, request);
                yield return null;
                bend = Mathf.Max(bend, Quaternion.Angle(rest, spray.rotation));
                drift = Mathf.Max(drift, Vector3.Distance(anchor, baseAxis.position));
            }
            Capture(request.destination, output, "14-wind-strong");
            pine.SetWind(Vector3.zero);
            yield return null;
            yield return null;
            float residual = Quaternion.Angle(rest, spray.rotation);
            oak.GetComponent<LODGroup>().ForceLOD(-1);
            File.WriteAllText(Path.Combine(output, "Wind.txt"), FormattableString.Invariant(
                $"14 m/s over 36 frames\nMaximum angle {bend:F3} degrees\nAnchor drift {drift:F5} m\nRest residual {residual:F3} degrees\n"));
            if (bend < 0.025f || drift > 0.002f || residual > 0.1f)
                Debug.LogError("Scots pine wind did not bend around a stable anchor or return to rest.");
        }

        private void Capture(RenderTexture target, string folder, string name)
        {
            var result = new Texture2D(Width, Height, TextureFormat.RGB24, false);
            RenderTexture previous = RenderTexture.active;
            try
            {
                RenderTexture.active = target;
                result.ReadPixels(new Rect(0, 0, Width, Height), 0, 0, false);
                result.Apply(false);
                File.WriteAllBytes(Path.Combine(folder, name + ".png"), result.EncodeToPNG());
                Debug.Log($"Tree Laboratory capture: {name}");
            }
            finally
            {
                RenderTexture.active = previous;
                Destroy(result);
            }
        }

        private IEnumerator InspectLodPath(string folder, RenderPipeline.StandardRequest request)
        {
            oak.GetComponent<LODGroup>().ForceLOD(-1);
            SetCondition(TreeLabCondition.Daylight);
            SetPose(benchmarkPose, 82f);
            Vector3 center = oak.transform.position;
            Vector3 fromTree = Vector3.ProjectOnPlane(benchmarkPose.position - center, Vector3.up).normalized;
            float targetHeight = contactRoot != null ? oak.GetComponent<LODGroup>().size * 0.45f : 10f;
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var csv = new StreamWriter(Path.Combine(folder, "LodPath.csv"));
            csv.WriteLine("frame,distance_m,camera_x,camera_y,camera_z,triangles,auto_lod_bias");
            const int turnaround = 90;
            for (int frame = 0; frame <= 2 * turnaround; frame++)
            {
                float distance = Mathf.Lerp(18, 174, Mathf.PingPong((float)frame / turnaround, 1));
                Vector3 eye = center + fromTree * distance + Vector3.up * 1.65f;
                diagnosticCamera.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(center + Vector3.up * targetHeight - eye));
                RenderPipeline.SubmitRenderRequest(diagnosticCamera, request);
                yield return null;
                csv.WriteLine(FormattableString.Invariant($"{frame},{distance:F3},{eye.x:F3},{eye.y:F3},{eye.z:F3},{Last(triangles)},{QualitySettings.lodBias:F3}"));
                if (frame % 30 == 0)
                    Capture(request.destination, folder, $"lod-path-{frame:000}");
            }
        }

        private IEnumerator Measure(string folder, RenderPipeline.StandardRequest request)
        {
            if (!SystemInfo.supportsAsyncGPUReadback)
                throw new NotSupportedException("The benchmark needs AsyncGPUReadback for GPU completion timing.");

            SetPose(benchmarkPose, 76f);
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var batches = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            var copies = new List<GameObject>(100);
            var timings = new FrameTiming[1];
            var elapsed = new Stopwatch();
            string path = Path.Combine(folder, "FrameSamples.csv");
            using var csv = new StreamWriter(path);
            csv.WriteLine("trees,mode,frame,render_complete_ms,submit_ms,cpu_main_ms,cpu_render_ms,gpu_ms,draws,setpass,triangles,allocated_bytes,texture_bytes");
            foreach (var (count, mode) in new[] { (0, "normal"), (1, "normal"), (10, "normal"), (50, "normal"), (100, "normal"),
                         (100, "shadows-off"), (100, "foliage-off") })
            {
                oak.SetActive(count > 0);
                while (copies.Count < count - 1)
                {
                    int i = copies.Count + 1;
                    int column = i % 11 - 5;
                    int row = i / 11;
                    float spacing = benchmarkInstanceSpacing > 0 ? benchmarkInstanceSpacing : contactRoot != null ? 16f : 13f;
                    var position = oak.transform.position + benchmarkPose.right * (column * spacing) + benchmarkPose.forward * (15f + row * spacing);
                    position.y = 0;
                    var copy = Instantiate(oak, position, Quaternion.Euler(0, i * 137.5078f, 0));
                    foreach (Collider collider in copy.GetComponentsInChildren<Collider>())
                        collider.enabled = false;
                    copies.Add(copy);
                }

                lighting.SetDirectionalShadows(mode != "shadows-off");
                if (mode == "foliage-off")
                    foreach (var tree in copies.Prepend(oak))
                        foreach (Renderer renderer in tree.GetComponentsInChildren<Renderer>())
                            if (benchmarkFoliagePrefixes.Any(prefix => renderer.name.StartsWith(prefix, StringComparison.Ordinal)) ||
                                renderer.name.StartsWith("Oak_Blade_", StringComparison.Ordinal) || renderer.name.StartsWith("Oak_Spray_", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("CorkOak_Leaves", StringComparison.Ordinal) || renderer.name.StartsWith("CorkOak_Sprays", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Pine_Foliage_", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Larch_Needles_", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Larch_Sprays_", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Chestnut_Leaf_", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Maple_Blade_", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Maple_Spray_", StringComparison.Ordinal))
                                renderer.forceRenderingOff = true;

                for (int i = 0; i < WarmupFrames; i++)
                {
                    RenderPipeline.SubmitRenderRequest(diagnosticCamera, request);
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                }

                long allocated = Profiler.GetTotalAllocatedMemoryLong();
                ulong textures = Texture.currentTextureMemory;
                for (int i = 0; i < MeasuredFrames; i++)
                {
                    elapsed.Restart();
                    RenderPipeline.SubmitRenderRequest(diagnosticCamera, request);
                    double submit = elapsed.Elapsed.TotalMilliseconds;
                    var readback = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                    readback.WaitForCompletion();
                    if (readback.hasError)
                        throw new InvalidOperationException("The GPU readback failed during the Tree Laboratory run.");
                    double complete = elapsed.Elapsed.TotalMilliseconds;
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    var timing = FrameTimingManager.GetLatestTimings(1, timings) > 0 ? timings[0] : default;
                    csv.WriteLine(FormattableString.Invariant($"{count},{mode},{i},{complete:F4},{submit:F4},{timing.cpuMainThreadFrameTime:F4},{timing.cpuRenderThreadFrameTime:F4},{timing.gpuFrameTime:F4},{Last(draws)},{Last(batches)},{Last(triangles)},{allocated},{textures}"));
                }

                csv.Flush();
                Debug.Log($"Tree Laboratory measured {count} trees, {mode}, at {Width}x{Height}.");
            }
        }

        private static long Last(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;
    }
}
