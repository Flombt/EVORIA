using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using Stopwatch = System.Diagnostics.Stopwatch;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class WildCherryLaboratoryRun : MonoBehaviour
    {
        private const int Width = 2560;
        private const int Height = 1440;
        private const int Warmup = 44;
        private const int Frames = 90;

        [SerializeField] private GameObject cherry;
        [SerializeField] private GameObject oak;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private Camera cameraForProof;
        [SerializeField] private Camera explorer;
        [SerializeField] private MeshCollider terrain;

        private WildCherryEnvironment environment;
        private LODGroup lod;
        private Vector3 front;
        private Vector3 right;

        public void Configure(GameObject tree, TreeLaboratoryLighting lab, Camera diagnostic, Camera userCamera,
            MeshCollider ground, GameObject comparison)
        {
            cherry = tree;
            lighting = lab;
            cameraForProof = diagnostic;
            explorer = userCamera;
            terrain = ground;
            oak = comparison;
        }

        private void OnEnable()
        {
            if (cherry == null || lighting == null)
                return;
            environment = cherry.GetComponent<WildCherryEnvironment>();
            lod = cherry.GetComponent<LODGroup>();
            Transform[] anchors = cherry.GetComponentsInChildren<Transform>(true);
            front = (anchors.Single(t => t.name == "Cherry_Axis_Front").position - cherry.transform.position).normalized;
            right = (anchors.Single(t => t.name == "Cherry_Axis_Right").position - cherry.transform.position).normalized;
            lighting.ConditionChanged += ApplySurfaceCondition;
        }

        private void OnDisable()
        {
            if (lighting != null)
                lighting.ConditionChanged -= ApplySurfaceCondition;
        }

        private void ApplySurfaceCondition(TreeLabCondition condition) =>
            environment.SetConditions(Vector3.zero, condition == TreeLabCondition.WetSurfaces ? 0.87f : 0f);

        private Vector3 Place(float x, float y, float z) => cherry.transform.position + right * x + Vector3.up * y + front * z;

        private void Look(Vector3 from, Vector3 at, float horizontalFov)
        {
            cameraForProof.transform.SetPositionAndRotation(from, Quaternion.LookRotation(at - from));
            cameraForProof.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, (float)Width / Height);
        }

        private IEnumerator Start()
        {
            string[] args = Environment.GetCommandLineArgs();
            int position = Array.IndexOf(args, "-evoria-cherry-audit");
            if (!Debug.isDebugBuild || position < 0 || position + 1 == args.Length)
                yield break;

            string output = Path.GetFullPath(args[position + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            QualitySettings.lodBias = 1f;
            var quality = Array.IndexOf(QualitySettings.names, "Ultra");
            if (quality >= 0)
                QualitySettings.SetQualityLevel(quality, true);
            QualitySettings.vSyncCount = 0;
            QualitySettings.lodBias = 1f;
            explorer.enabled = false;
            foreach (GameObject root in gameObject.scene.GetRootGameObjects())
            {
                if (root != cherry && root.name.StartsWith("TREE_", StringComparison.Ordinal))
                    root.SetActive(false);
            }

            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            cameraForProof.targetTexture = target;
            var request = new RenderPipeline.StandardRequest { destination = target };
            bool completed = false;
            try
            {
                if (!RenderPipeline.SupportsRenderRequest(cameraForProof, request))
                    throw new InvalidOperationException("The HDRP camera does not support standalone render requests.");
                File.WriteAllLines(Path.Combine(output, "Configuration.txt"), new[]
                {
                    $"Unity {Application.unityVersion}, {SystemInfo.operatingSystem}; {SystemInfo.graphicsDeviceType}, {SystemInfo.graphicsDeviceName}, {SystemInfo.graphicsMemorySize} MiB VRAM",
                    $"{SystemInfo.processorType}; {SystemInfo.systemMemorySize} MiB RAM",
                    $"{QualitySettings.names[QualitySettings.GetQualityLevel()]}; {Width}×{Height}; LOD bias {QualitySettings.lodBias}; VSync off; FrameTimingManager {FrameTimingManager.IsFeatureEnabled()}",
                    $"Offscreen HDRP/TAA camera. Benchmark: {Warmup} warmup, {Frames} measured, 13 m spacing. Render-complete latency includes synchronization for a one-pixel readback.",
                });
                yield return new WaitForSecondsRealtime(1f);
                WriteCollisions(output);
                yield return Review(output, request);
                yield return ObserveWind(output, request);
                yield return WalkLods(output, request);
                if (!args.Contains("-cherry-captures-only"))
                    yield return Benchmark(output, request);
                completed = true;
                File.WriteAllText(Path.Combine(output, "Complete.txt"), "Wild cherry laboratory checks completed.\n");
            }
            finally
            {
                cameraForProof.targetTexture = null;
                target.Release();
                Destroy(target);
                Application.Quit(completed ? 0 : 1);
            }
        }

        private void WriteCollisions(string output)
        {
            Physics.SyncTransforms();
            var collider = cherry.GetComponentInChildren<MeshCollider>();
            Vector3 origin = Place(0, 1.65f, 3.0f);
            bool stem = collider.Raycast(new Ray(origin, -front), out var stemHit, 3f);
            bool root = collider.Raycast(new Ray(Place(0.56f, 1.0f, 0.41f), Vector3.down), out var rootHit, 1.32f);
            bool soil = terrain.Raycast(new Ray(Place(-2.2f, 2.0f, 1.4f), Vector3.down), out var soilHit, 4f);
            var vehicle = new GameObject("Temporary 1.70 m collision probe");
            vehicle.transform.position = Place(0, 0.1f, 2.7f);
            var body = vehicle.AddComponent<CharacterController>();
            body.height = 1.70f;
            body.radius = 0.23f;
            body.center = Vector3.up * body.height * 0.5f;
            Physics.SyncTransforms();
            bool stopped = false;
            for (int step = 0; step < 75; step++)
                stopped |= (body.Move(-front * 0.04f) & CollisionFlags.Sides) != 0;
            float boundary = Vector3.Dot(vehicle.transform.position - cherry.transform.position, front);
            Destroy(vehicle);
            string report = FormattableString.Invariant($"Trunk hit={stem} at {stemHit.distance:F3} m\nRoot hit={root} at {rootHit.distance:F3} m\nGround hit={soil} at {soilHit.distance:F3} m\nCharacter side hit={stopped}, stopped {boundary:F3} m from pivot\n");
            File.WriteAllText(Path.Combine(output, "Collisions.txt"), report);
            if (!stem || !root || !soil || !stopped || boundary < 0.30f)
                Debug.LogError("Wild cherry collision check reported a miss. " + report);
        }

        private IEnumerator Review(string output, RenderPipeline.StandardRequest request)
        {
            var shots = new[]
            {
                ("01-daylight", Place(15, 7.1f, 26), Place(0, 10.0f, 0), 69f, TreeLabCondition.Daylight, WildCherrySeason.Summer, 0),
                ("02-collet", Place(2.05f, 1.36f, 2.66f), Place(0.08f, 0.28f, 0.13f), 46f, TreeLabCondition.Overcast, WildCherrySeason.Summer, 0),
                ("03-bark", Place(0.09f, 1.67f, 0.72f), Place(-0.047f, 1.61f, 0.30f), 42f, TreeLabCondition.Daylight, WildCherrySeason.Summer, 0),
                ("04-backlight", Place(1.9f, 1.7f, 4.8f), Place(0.0f, 10.3f, 0), 78f, TreeLabCondition.Backlight, WildCherrySeason.Summer, 0),
                ("05-wet", Place(1.9f, 1.7f, 2.55f), Place(0.08f, 0.49f, 0.13f), 45f, TreeLabCondition.WetSurfaces, WildCherrySeason.Summer, 0),
                ("06-dusk", Place(15, 7.1f, 26), Place(0, 10.0f, 0), 69f, TreeLabCondition.Dusk, WildCherrySeason.Summer, 0),
                ("07-night", Place(15, 7.1f, 26), Place(0, 10.0f, 0), 69f, TreeLabCondition.Night, WildCherrySeason.Summer, 0),
                ("08-blossom", Place(15, 7.1f, 26), Place(0, 10.0f, 0), 69f, TreeLabCondition.Overcast, WildCherrySeason.Blossom, 0),
                ("09-autumn", Place(15, 7.1f, 26), Place(0, 10.0f, 0), 69f, TreeLabCondition.Daylight, WildCherrySeason.Autumn, 0),
                ("10-winter", Place(15, 7.1f, 26), Place(0, 10.0f, 0), 69f, TreeLabCondition.Overcast, WildCherrySeason.Winter, 0),
                ("11-lod0", Place(18, 8.2f, 36), Place(0, 10.0f, 0), 62f, TreeLabCondition.Daylight, WildCherrySeason.Summer, 0),
                ("12-lod1", Place(18, 8.2f, 36), Place(0, 10.0f, 0), 62f, TreeLabCondition.Daylight, WildCherrySeason.Summer, 1),
                ("13-lod2", Place(18, 8.2f, 36), Place(0, 10.0f, 0), 62f, TreeLabCondition.Daylight, WildCherrySeason.Summer, 2),
            };
            using var poses = new StreamWriter(Path.Combine(output, "Poses.txt"));
            foreach (var (name, eye, focus, fov, sky, season, level) in shots)
            {
                lighting.SetCondition(sky);
                environment.SetSeason(season);
                Look(eye, focus, fov);
                lod.ForceLOD(level);
                if (sky == TreeLabCondition.WetSurfaces)
                    yield return new WaitForSecondsRealtime(2.6f);
                for (int i = 0; i < 12; i++)
                {
                    RenderPipeline.SubmitRenderRequest(cameraForProof, request);
                    yield return null;
                }
                Screenshot(request.destination, output, name);
                poses.WriteLine(FormattableString.Invariant($"{name} | {eye:F3} | {focus:F3} | H-FOV {fov}° | {sky} | {season} | LOD{level}"));
            }
            lighting.SetCondition(TreeLabCondition.Daylight);
            environment.SetSeason(WildCherrySeason.Summer);
            lod.ForceLOD(-1);
        }

        private IEnumerator ObserveWind(string output, RenderPipeline.StandardRequest request)
        {
            Transform[] tree = cherry.GetComponentsInChildren<Transform>(true);
            var fixedRoot = tree.Single(axis => axis.name == "FixedRoot");
            var spray = tree.First(axis => axis.name.StartsWith("Wind_Spray_LowGlade_", StringComparison.Ordinal));
            Quaternion rest = spray.rotation;
            Vector3 anchor = fixedRoot.position;
            float drift = 0f;
            Look(Place(3.2f, 2.3f, 5.5f), Place(1.5f, 9.0f, 0.25f), 69f);
            string[] measurements = new string[2];
            for (int condition = 0; condition < 2; condition++)
            {
                float speed = condition == 0 ? 3f : 14f;
                environment.SetConditions(right * speed, 0f);
                yield return new WaitForSecondsRealtime(0.65f);
                float largest = 0f;
                for (int i = 0; i < 30; i++)
                {
                    RenderPipeline.SubmitRenderRequest(cameraForProof, request);
                    yield return null;
                    largest = Mathf.Max(largest, Quaternion.Angle(rest, spray.rotation));
                    drift = Mathf.Max(drift, Vector3.Distance(anchor, fixedRoot.position));
                }
                Screenshot(request.destination, output, condition == 0 ? "14-vent-faible" : "15-rafale");
                measurements[condition] = FormattableString.Invariant($"{speed:F0} m/s: maximum sampled rotation {largest:F3}°");
            }
            environment.SetConditions(Vector3.zero, 0f);
            yield return new WaitForSecondsRealtime(1.6f);
            File.WriteAllLines(Path.Combine(output, "Wind.txt"), measurements.Concat(new[]
            {
                FormattableString.Invariant($"Anchor drift {drift:F5} m; residual rotation {Quaternion.Angle(rest, spray.rotation):F3}°"),
            }));
        }

        private IEnumerator WalkLods(string output, RenderPipeline.StandardRequest request)
        {
            using var log = new StreamWriter(Path.Combine(output, "LodPath.csv"));
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            log.WriteLine("frame,distance_m,triangles");
            for (int i = 0; i <= 96; i++)
            {
                float distance = Mathf.Lerp(17f, 135f, Mathf.PingPong(i / 48f, 1));
                Look(Place(0, 1.65f, distance), Place(0, 10.0f, 0), 74f);
                RenderPipeline.SubmitRenderRequest(cameraForProof, request);
                yield return null;
                log.WriteLine(FormattableString.Invariant($"{i},{distance:F3},{Read(triangles)}"));
                if (i is 4 or 20 or 38 or 57 or 77)
                    Screenshot(request.destination, output, $"lod-path-{i:000}");
            }
            oak.SetActive(true);
            Look((oak.transform.position + cherry.transform.position) * 0.5f + front * 44.5f + Vector3.up * 5.5f,
                (oak.transform.position + cherry.transform.position) * 0.5f + Vector3.up * 9.5f, 77f);
            for (int i = 0; i < 13; i++)
            {
                RenderPipeline.SubmitRenderRequest(cameraForProof, request);
                yield return null;
            }
            Screenshot(request.destination, output, "16-comparaison-chene");
            oak.SetActive(false);
        }

        private IEnumerator Benchmark(string output, RenderPipeline.StandardRequest request)
        {
            using var draw = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var setPass = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangle = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var log = new StreamWriter(Path.Combine(output, "FrameSamples.csv"));
            log.WriteLine("count,mode,frame,render_complete_ms,submit_ms,main_ms,render_ms,gpu_ms,draws,setpass,triangles,total_allocated_bytes,texture_bytes");
            var instances = new List<GameObject>();
            var timing = new FrameTiming[1];
            var clock = new Stopwatch();
            Look(Place(0, 6.4f, 48f), Place(0, 9.5f, -36f), 75f);
            bool canRead = SystemInfo.supportsAsyncGPUReadback;
            foreach (var (count, shadows) in new[] { (0, true), (1, true), (10, true), (50, true), (100, true), (100, false) })
            {
                cherry.SetActive(count > 0);
                int index = instances.Count + 1;
                for (; index < count; index++)
                {
                    int x = index % 10 - 5;
                    int row = index / 10;
                    Vector3 point = Place(x * 13f + (row % 2) * 4.7f, 0, -13f * (row + 1));
                    if (terrain.Raycast(new Ray(point + Vector3.up * 12f, Vector3.down), out var hit, 24f))
                        point = hit.point;
                    GameObject copy = Instantiate(cherry, point, Quaternion.Euler(0, index * 137.508f, 0));
                    copy.GetComponentInChildren<MeshCollider>().enabled = false;
                    instances.Add(copy);
                }
                lighting.SetDirectionalShadows(shadows);
                for (int frame = 0; frame < Warmup; frame++)
                {
                    RenderPipeline.SubmitRenderRequest(cameraForProof, request);
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                }
                long allocation = Profiler.GetTotalAllocatedMemoryLong();
                ulong textureBytes = Texture.currentTextureMemory;
                for (int frame = 0; frame < Frames; frame++)
                {
                    clock.Restart();
                    RenderPipeline.SubmitRenderRequest(cameraForProof, request);
                    double submit = clock.Elapsed.TotalMilliseconds;
                    double complete = -1;
                    if (canRead)
                    {
                        var sync = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                        sync.WaitForCompletion();
                        if (!sync.hasError)
                            complete = clock.Elapsed.TotalMilliseconds;
                    }
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    FrameTiming frameTiming = FrameTimingManager.GetLatestTimings(1, timing) > 0 ? timing[0] : default;
                    log.WriteLine(FormattableString.Invariant($"{count},{(shadows ? "normal" : "no-shadows")},{frame},{complete:F4},{submit:F4},{frameTiming.cpuMainThreadFrameTime:F4},{frameTiming.cpuRenderThreadFrameTime:F4},{frameTiming.gpuFrameTime:F4},{Read(draw)},{Read(setPass)},{Read(triangle)},{allocation},{textureBytes}"));
                }
                log.Flush();
                Debug.Log($"Wild cherry measured {count} trees, directional shadows {shadows}.");
            }
            foreach (GameObject copy in instances)
                Destroy(copy);
            lighting.SetDirectionalShadows(true);
        }

        private static long Read(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;

        private static void Screenshot(RenderTexture target, string output, string name)
        {
            var pixels = new Texture2D(Width, Height, TextureFormat.RGB24, false);
            var previous = RenderTexture.active;
            try
            {
                RenderTexture.active = target;
                pixels.ReadPixels(new Rect(0, 0, Width, Height), 0, 0, false);
                pixels.Apply();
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
