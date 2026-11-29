using System;
using System.Collections;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Linq;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using Debug = UnityEngine.Debug;

namespace Evoria.Trees
{
    public sealed class OliveLaboratoryRun : MonoBehaviour
    {
        [SerializeField] private Camera reviewCamera;
        [SerializeField] private OliveEnvironment specimen;
        [SerializeField] private TreeLaboratoryLighting lighting;

        private const int Width = 2560;
        private const int Height = 1440;
        private const int Warmup = 40;
        private const int Samples = 90;
        private Vector3 front;
        private Vector3 right;

        public void Configure(Camera camera, OliveEnvironment olive, TreeLaboratoryLighting scenario)
        {
            reviewCamera = camera;
            specimen = olive;
            lighting = scenario;
        }

        private void OnEnable()
        {
            if (lighting != null)
                lighting.ConditionChanged += ApplyCondition;
        }

        private void OnDisable()
        {
            if (lighting != null)
                lighting.ConditionChanged -= ApplyCondition;
        }

        private void ApplyCondition(TreeLabCondition condition) =>
            specimen.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 1f : 0f);

        private IEnumerator Start()
        {
            string[] args = Environment.GetCommandLineArgs();
            int index = Array.IndexOf(args, "-olive-review");
            if (!Debug.isDebugBuild || reviewCamera == null || index < 0 || index + 1 >= args.Length)
                yield break;

            string output = Path.GetFullPath(args[index + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            front = (Anchor("Axis_Front").position - specimen.transform.position).normalized;
            right = (Anchor("Axis_Right").position - specimen.transform.position).normalized;
            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            reviewCamera.targetTexture = target;
            var request = new RenderPipeline.StandardRequest { destination = target };
            try
            {
                if (!RenderPipeline.SupportsRenderRequest(reviewCamera, request))
                    throw new InvalidOperationException("HDRP camera render requests are unavailable.");
                yield return new WaitForSecondsRealtime(1.5f);
                File.WriteAllLines(Path.Combine(output, "Configuration.txt"), new[]
                {
                    $"Unity {Application.unityVersion} | {SystemInfo.operatingSystem}",
                    $"{SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsDeviceName} | {SystemInfo.graphicsMemorySize} MiB VRAM",
                    $"{SystemInfo.processorType} | {SystemInfo.systemMemorySize} MiB RAM",
                    $"{QualitySettings.names[QualitySettings.GetQualityLevel()]} | {Width}x{Height} HDRP target | TAA | VSync off | dynamic resolution off",
                    $"FrameTimings: {FrameTimingManager.IsFeatureEnabled()} | {Warmup} warmup requests, {Samples} measured per configuration.",
                    "Render latency includes synchronization by reading one pixel. Shadows/draws/triangles are scene totals, including multiple passes.",
                    "Spacing 13 m. Fixed camera. Automatic projected transition during load tests. Calm and dry for count comparisons."
                });
                CheckContacts(output);
                yield return InspectWindAndSeasons(output);
                yield return CaptureViews(request, output);
                yield return CaptureLodPath(request, output);
                if (!args.Contains("-olive-captures-only"))
                    yield return Measure(request, output);
            }
            finally
            {
                reviewCamera.targetTexture = null;
                target.Release();
                Destroy(target);
            }
            Debug.Log("Olive Review completed: " + output);
            Application.Quit();
        }

        private Transform Anchor(string name) => specimen.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private Vector3 Point(Vector3 coordinates) =>
            specimen.transform.position + right * coordinates.x + Vector3.up * coordinates.z - front * coordinates.y;

        private void Pose(Vector3 eye, Vector3 focus, float horizontalFov)
        {
            Vector3 point = Point(eye);
            reviewCamera.transform.SetPositionAndRotation(point, Quaternion.LookRotation(Point(focus) - point));
            reviewCamera.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, (float)Width / Height);
        }

        private void CheckContacts(string output)
        {
            Physics.SyncTransforms();
            var trunk = Anchor("COL_Olive_Trunk").GetComponent<MeshCollider>();
            var westRoot = Anchor("COL_Olive_Root_WestFoot").GetComponent<MeshCollider>();
            Vector3 sample = Anchor("Anchor_Root_West").position;
            bool stem = trunk.Raycast(new Ray(Point(new Vector3(0.37f, -4, 1.3f)), -front), out RaycastHit trunkHit, 4.5f);
            bool root = westRoot.Raycast(new Ray(sample + Vector3.up * 3, Vector3.down), out RaycastHit rootHit, 3.2f);
            bool ground = Physics.Raycast(Point(new Vector3(2, -6, 5)), Vector3.down, out RaycastHit groundHit, 8f)
                && groundHit.collider.name == "Olive Review Ground";
            bool clear = !Physics.Raycast(Point(new Vector3(-3.5f, -4, 1.65f)), -front, 4f);
            File.WriteAllLines(Path.Combine(output, "Collisions.txt"), new[]
            {
                FormattableString.Invariant($"Trunk: {stem}, ray hit at {trunkHit.distance:F3} m"),
                FormattableString.Invariant($"West root: {root}, ray hit at {rootHit.distance:F3} m"),
                FormattableString.Invariant($"Ground: {ground}, ray hit at {groundHit.distance:F3} m"),
                $"Lateral walk clearance: {clear}"
            });
            if (!stem || !root || !ground || !clear)
                throw new InvalidOperationException("The independent scene failed a collider check.");
        }

        private IEnumerator InspectWindAndSeasons(string output)
        {
            Transform anchored = Anchor("Wind_Anchored");
            Transform bough = Anchor("Wind_Bough_WestSkirt");
            Transform leaf = Anchor("Wind_Leaf_WestSkirt");
            Quaternion anchorRest = anchored.rotation, boughRest = bough.rotation, leafRest = leaf.rotation;
            specimen.SetWind(new Vector3(3f, 0, 1f));
            for (int tick = 0; tick < 8; tick++)
                yield return null;
            float weak = Quaternion.Angle(leafRest, leaf.rotation);
            specimen.SetWind(new Vector3(15f, 0, 5f));
            for (int tick = 0; tick < 8; tick++)
                yield return null;
            float strong = Quaternion.Angle(leafRest, leaf.rotation);
            float bearing = Quaternion.Angle(boughRest, bough.rotation);
            float fixedBase = Quaternion.Angle(anchorRest, anchored.rotation);
            specimen.SetWind(Vector3.zero);
            yield return null;
            float recovery = Quaternion.Angle(leafRest, leaf.rotation);

            specimen.SetSurfaceWetness(0);
            float dry = specimen.SurfaceWetness;
            specimen.SetSurfaceWetness(1);
            yield return new WaitForSecondsRealtime(0.5f);
            float damp = specimen.SurfaceWetness;
            specimen.SetSurfaceWetness(0, immediate: true);
            specimen.SetSeason(OliveSeason.Flowering);
            bool bloom = Anchor("Olive_Flowering").gameObject.activeSelf && !Anchor("Olive_Fruiting").gameObject.activeSelf;
            specimen.SetSeason(OliveSeason.Fruiting);
            bool fruit = Anchor("Olive_Fruiting").gameObject.activeSelf && !Anchor("Olive_Flowering").gameObject.activeSelf;
            specimen.SetSeason(OliveSeason.DryStress);
            bool evergreen = Anchor("Olive_Leaves_LOD0").gameObject.activeInHierarchy;
            specimen.SetSeason(OliveSeason.Fruiting);

            File.WriteAllLines(Path.Combine(output, "Environment.txt"), new[]
            {
                FormattableString.Invariant($"Leaf joint world angle: weak={weak:F3}° strong={strong:F3}° recovered={recovery:F3}°"),
                FormattableString.Invariant($"Supporting branch={bearing:F3}° base={fixedBase:F3}°"),
                FormattableString.Invariant($"Dry={dry:F3} wet transition at 0.5 s={damp:F3}"),
                $"Flower-only={bloom}, fruit-only={fruit}, evergreen in dry stress={evergreen}"
            });
            if (strong < 0.1f || bearing < 0.1f || fixedBase > 0.001f || recovery > 0.06f ||
                damp <= dry || damp >= 1f || !bloom || !fruit || !evergreen)
                throw new InvalidOperationException("The olive did not pass the branch, moisture or seasonal state check.");
        }

        private IEnumerator CaptureViews(RenderPipeline.StandardRequest request, string output)
        {
            var lod = specimen.GetComponent<LODGroup>();
            var views = new (string name, Vector3 eye, Vector3 focus, float fov, TreeLabCondition condition, int level)[]
            {
                ("01-daylight", new(-6.6f, -12.1f, 2.95f), new(0, 0, 3.7f), 55, TreeLabCondition.Daylight, 0),
                ("02-collet", new(-2.88f, -3.08f, 0.95f), new(-0.48f, -0.24f, 0.63f), 51, TreeLabCondition.Daylight, 0),
                ("03-hollow", new(-0.65f, -2.1f, 1.36f), new(-0.25f, -0.32f, 1.0f), 54, TreeLabCondition.Overcast, 0),
                ("04-backlight", new(1.35f, -3.1f, 1.70f), new(0.22f, 0.24f, 4.56f), 76, TreeLabCondition.Backlight, 0),
                ("05-wet", new(-2.88f, -3.08f, 0.95f), new(-0.48f, -0.24f, 0.63f), 51, TreeLabCondition.WetSurfaces, 0),
                ("06-night", new(-6.6f, -12.1f, 2.95f), new(0, 0, 3.7f), 55, TreeLabCondition.Night, 0),
                ("07-lod0", new(4.1f, -20.5f, 3.0f), new(0, 0, 3.6f), 41, TreeLabCondition.Daylight, 0),
                ("08-lod1", new(4.1f, -20.5f, 3.0f), new(0, 0, 3.6f), 41, TreeLabCondition.Daylight, 1),
                ("09-lod2", new(4.1f, -20.5f, 3.0f), new(0, 0, 3.6f), 41, TreeLabCondition.Daylight, 2),
                ("10-dusk", new(5.6f, -10.3f, 1.7f), new(0, 0, 3.6f), 71, TreeLabCondition.Dusk, 0),
            };
            using var poses = new StreamWriter(Path.Combine(output, "Poses.csv"));
            poses.WriteLine("capture,x_m,y_m,z_m,look_x_m,look_y_m,look_z_m,hfov_deg,condition,lod");
            foreach (var view in views)
            {
                lighting.SetCondition(view.condition);
                specimen.SetSurfaceWetness(view.condition == TreeLabCondition.WetSurfaces ? 1f : 0f, immediate: true);
                Pose(view.eye, view.focus, view.fov);
                lod.ForceLOD(view.level);
                for (int frame = 0; frame < 14; frame++)
                {
                    RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                    yield return null;
                }
                SaveFrame(request.destination, Path.Combine(output, view.name + ".png"));
                var eye = Point(view.eye);
                var look = Point(view.focus);
                poses.WriteLine(FormattableString.Invariant($"{view.name},{eye.x},{eye.y},{eye.z},{look.x},{look.y},{look.z},{view.fov},{view.condition},{view.level}"));
            }
            lod.ForceLOD(-1);
            lighting.SetCondition(TreeLabCondition.Daylight);
        }

        private IEnumerator CaptureLodPath(RenderPipeline.StandardRequest request, string output)
        {
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var report = new StreamWriter(Path.Combine(output, "LodPath.csv"));
            report.WriteLine("frame,distance_m,triangles,lod_bias");
            for (int i = 0; i <= 140; i++)
            {
                float distance = Mathf.Lerp(7, 101, Mathf.PingPong(i / 70f, 1f));
                Pose(new Vector3(0, -distance, 1.70f), new Vector3(0, 0, 3.8f), 74);
                RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                yield return null;
                report.WriteLine(FormattableString.Invariant($"{i},{distance:F3},{Last(triangles)},{QualitySettings.lodBias:F3}"));
                if (i % 35 == 0)
                    SaveFrame(request.destination, Path.Combine(output, $"lod-path-{i:000}.png"));
            }
        }

        private IEnumerator Measure(RenderPipeline.StandardRequest request, string output)
        {
            Pose(new Vector3(0, -19.5f, 4.6f), new Vector3(0, 7.85f, 5), 75);
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var passes = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var shadowCasters = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Shadow Casters Count");
            using var csv = new StreamWriter(Path.Combine(output, "FrameSamples.csv"));
            csv.WriteLine("trees,mode,frame,render_complete_ms,submit_ms,cpu_main_ms,cpu_render_ms,gpu_ms,draws,setpass,triangles,shadow_casters,allocated_bytes,texture_bytes,graphics_driver_bytes");
            var copies = new List<GameObject>(100);
            var frameTimings = new FrameTiming[1];
            var timer = new Stopwatch();
            foreach (var (count, mode) in new[] { (0, "normal"), (1, "normal"), (10, "normal"),
                         (50, "normal"), (100, "normal"), (100, "shadows-off"), (100, "foliage-off") })
            {
                specimen.gameObject.SetActive(count > 0);
                while (copies.Count < count - 1)
                {
                    int i = copies.Count + 1;
                    int col = (i - 1) % 11 - 5;
                    int row = (i - 1) / 11;
                    var instance = Instantiate(specimen.gameObject, right * (col * 13f) - front * ((row + 1) * 13f),
                        Quaternion.Euler(0, i * 137.5078f, 0));
                    foreach (var collider in instance.GetComponentsInChildren<Collider>())
                        collider.enabled = false;
                    copies.Add(instance);
                }
                lighting.SetDirectionalShadows(mode != "shadows-off");
                if (mode == "foliage-off")
                    foreach (GameObject tree in copies.Prepend(specimen.gameObject))
                        foreach (Renderer renderer in tree.GetComponentsInChildren<Renderer>())
                            if (renderer.name.StartsWith("Olive_Leaves", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Olive_Spray", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Olive_Petioles", StringComparison.Ordinal))
                                renderer.forceRenderingOff = true;
                for (int i = 0; i < Warmup; i++)
                {
                    RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                }
                long allocated = Profiler.GetTotalAllocatedMemoryLong();
                ulong textureBytes = Texture.currentTextureMemory;
                long graphicsBytes = Profiler.GetAllocatedMemoryForGraphicsDriver();
                for (int i = 0; i < Samples; i++)
                {
                    timer.Restart();
                    RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                    double submitted = timer.Elapsed.TotalMilliseconds;
                    var pixel = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                    pixel.WaitForCompletion();
                    if (pixel.hasError)
                        throw new InvalidOperationException("HDRP timing failed during asynchronous pixel readback.");
                    double complete = timer.Elapsed.TotalMilliseconds;
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    FrameTiming frame = FrameTimingManager.GetLatestTimings(1, frameTimings) > 0 ? frameTimings[0] : default;
                    csv.WriteLine(FormattableString.Invariant($"{count},{mode},{i},{complete:F4},{submitted:F4},{frame.cpuMainThreadFrameTime:F4},{frame.cpuRenderThreadFrameTime:F4},{frame.gpuFrameTime:F4},{Last(draws)},{Last(passes)},{Last(triangles)},{Last(shadowCasters)},{allocated},{textureBytes},{graphicsBytes}"));
                }
                csv.Flush();
                Debug.Log($"Olive Review measured {count} trees ({mode}).");
            }
        }

        private static long Last(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;

        private static void SaveFrame(RenderTexture target, string path)
        {
            RenderTexture previous = RenderTexture.active;
            var image = new Texture2D(target.width, target.height, TextureFormat.RGB24, false);
            try
            {
                RenderTexture.active = target;
                image.ReadPixels(new Rect(0, 0, target.width, target.height), 0, 0, false);
                image.Apply(false);
                File.WriteAllBytes(path, image.EncodeToPNG());
            }
            finally
            {
                RenderTexture.active = previous;
                Destroy(image);
            }
        }
    }
}
