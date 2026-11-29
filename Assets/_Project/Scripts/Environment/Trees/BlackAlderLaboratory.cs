using System;
using System.Collections;
using System.Collections.Generic;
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
    public sealed class BlackAlderLaboratory : MonoBehaviour
    {
        private const int Width = 2560;
        private const int Height = 1440;
        private const int WarmupFrames = 75;
        private const int SampleFrames = 150;

        [SerializeField] private BlackAlderEnvironment tree;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private Light sun;
        [SerializeField] private Volume sky;
        [SerializeField] private Camera diagnostic;
        [SerializeField] private Transform explorer;
        [SerializeField] private MeshCollider substrate;

        private Vector3 right;
        private Vector3 front;

        public void Configure(BlackAlderEnvironment specimen, TreeLaboratoryLighting conditions, Light light,
            Volume volume, Camera camera, Transform explorationRig, MeshCollider bank)
        {
            tree = specimen;
            lighting = conditions;
            sun = light;
            sky = volume;
            diagnostic = camera;
            explorer = explorationRig;
            substrate = bank;
        }

        private void Awake()
        {
            right = (Marker("Axis_Right").position - tree.transform.position).normalized;
            front = (Marker("Axis_Front").position - tree.transform.position).normalized;
        }

        private void OnEnable() => lighting.ConditionChanged += ChangeSurface;
        private void OnDisable() => lighting.ConditionChanged -= ChangeSurface;

        private void ChangeSurface(TreeLabCondition state) => tree.SetSurfaceWetness(state == TreeLabCondition.WetSurfaces ? 0.95f : 0f);

        private void Update()
        {
            var keys = Keyboard.current;
            if (keys == null || !keys.numpad6Key.wasPressedThisFrame || !explorer.gameObject.activeInHierarchy)
                return;
            Vector3 position = Point(2.5f, -6.1f, 0);
            if (substrate.Raycast(new Ray(position + Vector3.up * 2, Vector3.down), out var floor, 4f))
                position.y = floor.point.y + 0.08f;
            var controller = explorer.GetComponent<CharacterController>();
            if (controller != null)
                controller.enabled = false;
            Vector3 direction = Vector3.ProjectOnPlane(tree.transform.position - position, Vector3.up);
            explorer.SetPositionAndRotation(position, Quaternion.LookRotation(direction));
            if (controller != null)
                controller.enabled = true;
        }

        private Transform Marker(string name) => tree.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private Vector3 Point(float x, float y, float height) => tree.transform.position + right * x - front * y + Vector3.up * height;

        private IEnumerator Start()
        {
            string[] args = Environment.GetCommandLineArgs();
            int path = Array.IndexOf(args, "-evoria-black-alder-lab");
            if (!Debug.isDebugBuild || path < 0 || path + 1 >= args.Length)
                yield break;

            string output = Path.GetFullPath(args[path + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            QualitySettings.lodBias = 1;
            foreach (GameObject root in gameObject.scene.GetRootGameObjects())
                if (root != gameObject && root != lighting.gameObject && root != sky.gameObject && root != sun.gameObject)
                    root.SetActive(false);
            explorer.gameObject.SetActive(false);

            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            diagnostic.targetTexture = target;
            diagnostic.aspect = (float)Width / Height;
            diagnostic.allowDynamicResolution = false;
            var request = new RenderPipeline.StandardRequest { destination = target };
            yield return new WaitForSecondsRealtime(2);
            string configuration = FormattableString.Invariant($"Unity {Application.unityVersion} | {SystemInfo.operatingSystem}\n{SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsDeviceName} | {SystemInfo.graphicsMemorySize} MiB VRAM\n{SystemInfo.processorType} | {SystemInfo.systemMemorySize} MiB RAM\n{QualitySettings.names[QualitySettings.GetQualityLevel()]} | {Width} × {Height} | TAA | LOD bias {QualitySettings.lodBias:F2}\nVSync and dynamic resolution disabled. Fixed-camera offscreen test, single-pixel GPU readback. Warmup {WarmupFrames}, samples {SampleFrames}.\n");
            File.WriteAllText(Path.Combine(output, "Configuration.txt"), configuration);
            bool success = false;
            try
            {
                if (!RenderPipeline.SupportsRenderRequest(diagnostic, request))
                    throw new InvalidOperationException("HDRP render requests unavailable.");
                VerifyCollision(output);
                if (args.Contains("-evoria-alder-measure-only"))
                {
                    yield return Measure(output, request);
                }
                else
                {
                    yield return Review(output, request);
                    yield return InspectLods(output, request);
                    if (!args.Contains("-evoria-alder-captures-only"))
                        yield return Measure(output, request);
                }
                success = true;
                Debug.Log($"Black alder laboratory completed: {output}");
            }
            finally
            {
                diagnostic.targetTexture = null;
                target.Release();
                Destroy(target);
                Application.Quit(success ? 0 : 1);
            }
        }

        private void VerifyCollision(string output)
        {
            Physics.SyncTransforms();
            var trunk = tree.GetComponentsInChildren<CapsuleCollider>().Single(c => c.name == "COL_Stem2");
            var exposedRoot = tree.GetComponentsInChildren<CapsuleCollider>().Single(c => c.name == "COL_Creek");
            bool a = trunk.Raycast(new Ray(Point(2, 0, 1.65f), -right), out RaycastHit stem, 5);
            bool b = exposedRoot.Raycast(new Ray(exposedRoot.transform.position + Vector3.up, Vector3.down), out RaycastHit root, 2);
            bool c = substrate.Raycast(new Ray(Point(1.8f, -1.1f, 3), Vector3.down), out RaycastHit shore, 4);
            File.WriteAllText(Path.Combine(output, "Collisions.txt"), FormattableString.Invariant($"Stem {a}: {stem.distance:F3} m\nExposed creek root {b}: {root.distance:F3} m\nBank {c}: {shore.distance:F3} m\n"));
            if (!a || !b || !c)
                throw new InvalidOperationException("Black alder substrate or capsule collision failed.");
        }

        private IEnumerator Review(string output, RenderPipeline.StandardRequest request)
        {
            Vector3 fullEye = Point(13.4f, -24.7f, 7.1f);
            Vector3 crown = Point(0.12f, 0.25f, 9.4f);
            const float fullFov = 73f;
            Vector3 footEye = Point(1.59f, -1.40f, 1.24f);
            Vector3 foot = Point(0.37f, -0.39f, 0.17f);
            var cases = new[]
            {
                ("01-daylight", fullEye, crown, fullFov, TreeLabCondition.Daylight, 0, BlackAlderSeason.Summer),
                ("02-root-bank", footEye, foot, 59f, TreeLabCondition.Daylight, 0, BlackAlderSeason.Summer),
                ("03-wet-root-bank", footEye, foot, 59f, TreeLabCondition.WetSurfaces, 0, BlackAlderSeason.Summer),
                ("04-under-canopy", Point(2.05f, -5.9f, 1.7f), Point(-0.8f, -0.4f, 10.9f), 78f, TreeLabCondition.Backlight, 0, BlackAlderSeason.Summer),
                ("05-overcast", fullEye, crown, fullFov, TreeLabCondition.Overcast, 0, BlackAlderSeason.Summer),
                ("06-dusk", fullEye, crown, fullFov, TreeLabCondition.Dusk, 0, BlackAlderSeason.Summer),
                ("07-night", fullEye, crown, fullFov, TreeLabCondition.Night, 0, BlackAlderSeason.Summer),
                ("08-winter", fullEye, crown, fullFov, TreeLabCondition.Daylight, 0, BlackAlderSeason.Dormant),
                ("09-flowering", Point(-1.92f, -3.27f, 3.55f), Point(-1.90f, -1.81f, 3.55f), 49f, TreeLabCondition.Overcast, 0, BlackAlderSeason.Flowering),
                ("10-lod0", fullEye, crown, fullFov, TreeLabCondition.Daylight, 0, BlackAlderSeason.Summer),
                ("11-lod1", fullEye, crown, fullFov, TreeLabCondition.Daylight, 1, BlackAlderSeason.Summer),
                ("12-lod2", fullEye, crown, fullFov, TreeLabCondition.Daylight, 2, BlackAlderSeason.Summer),
                ("13-lead-at-20cm", Point(0.47f, -0.27f, 1.89f), Point(0.25f, -0.17f, 1.88f), 47f, TreeLabCondition.Overcast, 0, BlackAlderSeason.Summer),
            };
            var lod = tree.GetComponent<LODGroup>();
            var poses = new StringBuilder();
            foreach (var (name, eye, look, fov, condition, level, season) in cases)
            {
                Aim(eye, look, fov);
                poses.AppendLine(FormattableString.Invariant($"{name} eye {eye:F3} target {look:F3} HFOV {fov:F1} {condition}, LOD{level} {season}"));
                lighting.SetCondition(condition);
                tree.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 0.95f : 0, true);
                tree.SetSeason(season);
                lod.ForceLOD(level);
                yield return SampleView(request);
                Capture(request.destination, output, name);
            }
            File.WriteAllText(Path.Combine(output, "CapturePoses.txt"), poses.ToString());
            lighting.SetCondition(TreeLabCondition.Daylight);
            tree.SetSeason(BlackAlderSeason.Summer);
            Aim(fullEye, crown, fullFov);
            lod.ForceLOD(0);
            yield return VerifyWind(output, request);
            lod.ForceLOD(-1);
        }

        private IEnumerator VerifyWind(string output, RenderPipeline.StandardRequest request)
        {
            Transform bone = Marker("W1_BankLow");
            Transform anchor = Marker("Anchor_Perch");
            Transform root = Marker("Anchor_ContactBank");
            Quaternion rest = bone.localRotation;
            Vector3 startingPoint = anchor.position;
            Vector3 startingRoot = root.position;
            var samples = new StringBuilder("mode,frame,local_angle_degrees,perch_displacement_m,root_displacement_m\n");
            float largestAngle = 0;
            float largestRoot = 0;
            foreach (var (label, speed) in new[] { ("breeze", 3.2f), ("gust", 13.6f), ("calm", 0f) })
            {
                tree.SetWind((right * 0.85f + front * 0.4f) * speed);
                yield return new WaitForSecondsRealtime(label == "calm" ? 3 : 1.5f);
                for (int i = 0; i < 32; i++)
                {
                    RenderPipeline.SubmitRenderRequest(diagnostic, request);
                    yield return null;
                    float angle = Quaternion.Angle(rest, bone.localRotation);
                    float contact = Vector3.Distance(root.position, startingRoot);
                    largestAngle = Mathf.Max(largestAngle, angle);
                    largestRoot = Mathf.Max(largestRoot, contact);
                    samples.AppendLine(FormattableString.Invariant($"{label},{i},{angle:F4},{Vector3.Distance(anchor.position, startingPoint):F6},{contact:F6}"));
                    if (i is 8 or 24)
                        Capture(request.destination, output, $"wind-{label}-{i:00}");
                }
            }
            File.WriteAllText(Path.Combine(output, "Wind.csv"), samples.ToString());
            if (largestAngle < 0.15f || largestRoot > 0.0001f || Quaternion.Angle(rest, bone.localRotation) > 0.05f)
                throw new InvalidOperationException("Wind check failed to bend, anchor, or return to rest.");
        }

        private IEnumerator InspectLods(string output, RenderPipeline.StandardRequest request)
        {
            var lod = tree.GetComponent<LODGroup>();
            lod.ForceLOD(-1);
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var trace = new StreamWriter(Path.Combine(output, "LodPath.csv"));
            trace.WriteLine("frame,distance_m,estimated_screen_height,triangles");
            for (int i = 0; i <= 160; i++)
            {
                float factor = Mathf.PingPong(i / 80f, 1);
                float distance = Mathf.Lerp(14, 127, factor);
                Vector3 eye = Point(distance * 0.46f, -0.89f * distance, 1.65f);
                Aim(eye, Point(0, 0, 8.7f), 77);
                RenderPipeline.SubmitRenderRequest(diagnostic, request);
                yield return null;
                float depth = Vector3.Dot(lod.transform.TransformPoint(lod.localReferencePoint) - eye, diagnostic.transform.forward);
                float fraction = lod.size / (2 * depth * Mathf.Tan(diagnostic.fieldOfView * Mathf.Deg2Rad * 0.5f));
                trace.WriteLine(FormattableString.Invariant($"{i},{distance:F3},{fraction:F4},{Counter(triangles)}"));
                if (i % 40 == 0)
                    Capture(request.destination, output, $"lod-path-{i:000}");
            }
        }

        private IEnumerator Measure(string output, RenderPipeline.StandardRequest request)
        {
            if (!SystemInfo.supportsAsyncGPUReadback)
                throw new NotSupportedException("The measurement uses AsyncGPUReadback.");
            var lod = tree.GetComponent<LODGroup>();
            lod.ForceLOD(-1);
            lighting.SetCondition(TreeLabCondition.Daylight);
            tree.SetSurfaceWetness(0, true);
            tree.SetSeason(BlackAlderSeason.Summer);
            Aim(Point(0, -20, 5.4f), Point(0, 3, 8.2f), 76);
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var setPass = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var csv = new StreamWriter(Path.Combine(output, "FrameSamples.csv"));
            csv.WriteLine("trees,mode,frame,render_complete_ms,submit_ms,cpu_main_ms,cpu_render_ms,gpu_ms,draws,setpass,triangles,allocated_bytes,texture_bytes");
            var clones = new List<GameObject>(99);
            var timing = new FrameTiming[1];
            var watch = new Stopwatch();
            foreach (var (count, mode) in new[] { (0, "normal"), (1, "normal"), (10, "normal"), (50, "normal"),
                         (100, "normal"), (100, "no-sun-shadows"), (100, "winter") })
            {
                tree.gameObject.SetActive(count != 0);
                while (clones.Count < count - 1)
                {
                    int index = clones.Count;
                    Vector3 position = Point((index % 11 - 5) * 9.1f, (index / 11 + 1) * 9.6f, 0);
                    var copy = Instantiate(tree.gameObject, position, Quaternion.Euler(0, index * 137.508f, 0), transform);
                    foreach (Collider collider in copy.GetComponentsInChildren<Collider>())
                        collider.enabled = false;
                    clones.Add(copy);
                }
                lighting.SetDirectionalShadows(mode != "no-sun-shadows");
                if (mode == "winter")
                {
                    tree.SetSeason(BlackAlderSeason.Dormant);
                    foreach (GameObject clone in clones)
                        clone.GetComponent<BlackAlderEnvironment>().SetSeason(BlackAlderSeason.Dormant);
                }
                for (int frame = 0; frame < WarmupFrames; frame++)
                {
                    RenderPipeline.SubmitRenderRequest(diagnostic, request);
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                }
                long allocated = Profiler.GetTotalAllocatedMemoryLong();
                ulong textureBytes = Texture.currentTextureMemory;
                for (int frame = 0; frame < SampleFrames; frame++)
                {
                    watch.Restart();
                    RenderPipeline.SubmitRenderRequest(diagnostic, request);
                    double submit = watch.Elapsed.TotalMilliseconds;
                    var signal = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                    signal.WaitForCompletion();
                    if (signal.hasError)
                        throw new InvalidOperationException("HDRP render measurement failed during GPU readback.");
                    double elapsed = watch.Elapsed.TotalMilliseconds;
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    var timed = FrameTimingManager.GetLatestTimings(1, timing) > 0 ? timing[0] : default;
                    csv.WriteLine(FormattableString.Invariant($"{count},{mode},{frame},{elapsed:F4},{submit:F4},{timed.cpuMainThreadFrameTime:F4},{timed.cpuRenderThreadFrameTime:F4},{timed.gpuFrameTime:F4},{Counter(draws)},{Counter(setPass)},{Counter(triangles)},{allocated},{textureBytes}"));
                }
                csv.Flush();
                Debug.Log($"Black alder laboratory measured {count} trees ({mode}).");
            }
        }

        private static long Counter(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;

        private void Aim(Vector3 eye, Vector3 target, float horizontalFov)
        {
            diagnostic.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(target - eye));
            diagnostic.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, diagnostic.aspect);
        }

        private IEnumerator SampleView(RenderPipeline.StandardRequest request)
        {
            for (int i = 0; i < 20; i++)
            {
                RenderPipeline.SubmitRenderRequest(diagnostic, request);
                yield return null;
            }
        }

        private static void Capture(RenderTexture texture, string output, string name)
        {
            RenderTexture previous = RenderTexture.active;
            var pixels = new Texture2D(texture.width, texture.height, TextureFormat.RGB24, false);
            try
            {
                RenderTexture.active = texture;
                pixels.ReadPixels(new Rect(0, 0, texture.width, texture.height), 0, 0, false);
                pixels.Apply(false);
                File.WriteAllBytes(Path.Combine(output, name + ".png"), pixels.EncodeToPNG());
            }
            finally
            {
                RenderTexture.active = previous;
                Destroy(pixels);
            }
        }
    }
}
