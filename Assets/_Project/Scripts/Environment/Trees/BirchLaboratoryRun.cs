using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using Stopwatch = System.Diagnostics.Stopwatch;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class BirchLaboratoryRun : MonoBehaviour
    {
        [SerializeField] private Camera reviewCamera;
        [SerializeField] private GameObject exploration;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private Light sun;
        [SerializeField] private GameObject specimen;
        [SerializeField] private Vector3 right, front;

        private const int Width = 2560, Height = 1440;
        private const int Warmup = 100, Samples = 180;

        private readonly struct Shot
        {
            public readonly string file;
            public readonly Vector3 eye, target;
            public readonly float fov;
            public readonly TreeLabCondition light;
            public readonly int lod;
            public readonly BirchSeason season;

            public Shot(string file, Vector3 eye, Vector3 target, float fov = 64, TreeLabCondition light = TreeLabCondition.Daylight,
                int lod = 0, BirchSeason season = BirchSeason.Summer)
            {
                this.file = file;
                this.eye = eye;
                this.target = target;
                this.fov = fov;
                this.light = light;
                this.lod = lod;
                this.season = season;
            }
        }

        public void Configure(Camera camera, GameObject player, TreeLaboratoryLighting stage, Light key,
            GameObject tree, Vector3 x, Vector3 negativeY)
        {
            reviewCamera = camera;
            exploration = player;
            lighting = stage;
            sun = key;
            specimen = tree;
            right = x;
            front = negativeY;
        }

        private Vector3 At(Vector3 authored) =>
            specimen.transform.position + right * authored.x - front * authored.y + Vector3.up * authored.z;

        private IEnumerator Start()
        {
            if (!Debug.isDebugBuild)
                yield break;
            string[] args = Environment.GetCommandLineArgs();
            int index = Array.IndexOf(args, "-evoria-birch-lab");
            if (index < 0 || index + 1 >= args.Length)
                yield break;
            string folder = Path.GetFullPath(args[index + 1]);
            Directory.CreateDirectory(folder);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            int ultra = Array.IndexOf(QualitySettings.names, "Ultra");
            if (ultra >= 0)
                QualitySettings.SetQualityLevel(ultra, true);
            exploration.SetActive(false);

            var rt = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            rt.Create();
            reviewCamera.targetTexture = rt;
            var request = new RenderPipeline.StandardRequest { destination = rt };
            try
            {
                yield return new WaitForSecondsRealtime(2);
                if (!RenderPipeline.SupportsRenderRequest(reviewCamera, request))
                    throw new InvalidOperationException("HDRP camera render requests are unavailable.");
                VerifyCollisions(folder);
                if (args.Contains("-birch-benchmark-only"))
                {
                    yield return Measure(folder, request);
                }
                else
                {
                    yield return CaptureShots(folder, request);
                    yield return VerifyStates(folder, request);
                    yield return InspectLodPath(folder, request);
                    if (!args.Contains("-birch-captures-only"))
                        yield return Measure(folder, request);
                }
            }
            finally
            {
                reviewCamera.targetTexture = null;
                rt.Release();
                Destroy(rt);
            }
            Debug.Log("Birch Laboratory completed. " + folder);
            Application.Quit();
        }

        private void Place(Vector3 eye, Vector3 target, float fov)
        {
            eye = At(eye);
            target = At(target);
            reviewCamera.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(target - eye));
            reviewCamera.fieldOfView = Camera.HorizontalToVerticalFieldOfView(fov, (float)Width / Height);
        }

        private static Shot[] Views()
        {
            var front = new Vector3(9.0f, -32f, 7.20f);
            var target = new Vector3(0.28f, 0, 9.8f);
            var baseEye = new Vector3(1.51f, -2.35f, 0.74f);
            var baseTarget = new Vector3(0.02f, -0.21f, 0.36f);
            var lodEye = new Vector3(7.75f, -43, 7.34f);
            return new[]
            {
                new Shot("01-summer", front, target, 66),
                new Shot("02-collar", baseEye, baseTarget, 46),
                new Shot("03-bark-2m", new Vector3(0.54f, -2.14f, 1.66f), new Vector3(-0.068f, -0.22f, 1.46f), 36),
                new Shot("04-bark-50cm", new Vector3(0.26f, -0.68f, 1.63f), new Vector3(-0.035f, -0.22f, 1.66f), 51, TreeLabCondition.Overcast),
                new Shot("05-bark-20cm", new Vector3(0.046f, -0.436f, 1.725f), new Vector3(-0.011f, -0.231f, 1.725f), 56),
                new Shot("06-canopy-10m", new Vector3(2.6f, -9.7f, 1.65f), new Vector3(0, 0.4f, 9.7f), 76, TreeLabCondition.Backlight),
                new Shot("07-wet", baseEye, baseTarget, 46, TreeLabCondition.WetSurfaces),
                new Shot("08-dawn", front, target, 66, TreeLabCondition.Dawn),
                new Shot("08b-dusk", front, target, 66, TreeLabCondition.Dusk),
                new Shot("09-night", front, target, 66, TreeLabCondition.Night),
                new Shot("10-spring", front, target, 66, TreeLabCondition.Daylight, 0, BirchSeason.Spring),
                new Shot("11-autumn", front, target, 66, TreeLabCondition.Daylight, 0, BirchSeason.Autumn),
                new Shot("12-winter", front, target, 66, TreeLabCondition.Daylight, 0, BirchSeason.Winter),
                new Shot("13-lod0", lodEye, target, 60, TreeLabCondition.Daylight, 0),
                new Shot("14-lod1", lodEye, target, 60, TreeLabCondition.Daylight, 1),
                new Shot("15-lod2", lodEye, target, 60, TreeLabCondition.Daylight, 2),
            };
        }

        private IEnumerator CaptureShots(string folder, RenderPipeline.StandardRequest request)
        {
            var env = specimen.GetComponent<BirchEnvironment>();
            var group = specimen.GetComponent<LODGroup>();
            var configuration = new StringBuilder()
                .AppendLine($"Unity {Application.unityVersion} | {SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsDeviceName} | {SystemInfo.graphicsDeviceVersion} | VRAM {SystemInfo.graphicsMemorySize} MiB")
                .AppendLine($"CPU {SystemInfo.processorType} | RAM {SystemInfo.systemMemorySize} MiB | {SystemInfo.operatingSystem}")
                .AppendLine($"{QualitySettings.names[QualitySettings.GetQualityLevel()]} | {Width}x{Height} | TAA | VSync off | LOD bias {QualitySettings.lodBias}")
                .AppendLine($"Development Player. HDRP render targets. Warmup {Warmup}, measured {Samples}. Readback synchronizes each submitted render.");
            foreach (Shot view in Views())
            {
                lighting.SetCondition(view.light);
                env.SetSurfaceWetness(view.light == TreeLabCondition.WetSurfaces ? 1 : 0, true);
                env.SetSeason(view.season);
                group.ForceLOD(view.lod);
                Place(view.eye, view.target, view.fov);
                for (int i = 0; i < 18; i++)
                {
                    RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                    yield return null;
                }
                Capture(request.destination, folder, view.file);
                configuration.AppendLine(FormattableString.Invariant(
                    $"{view.file} eye={At(view.eye):F3} target={At(view.target):F3} HFOV={view.fov} LOD={view.lod} {view.light} {view.season}"));
            }
            group.ForceLOD(-1);
            File.WriteAllText(Path.Combine(folder, "Configuration.txt"), configuration.ToString());
        }

        private static void Capture(RenderTexture target, string folder, string name)
        {
            var texture = new Texture2D(Width, Height, TextureFormat.RGB24, false);
            RenderTexture previous = RenderTexture.active;
            try
            {
                RenderTexture.active = target;
                texture.ReadPixels(new Rect(0, 0, Width, Height), 0, 0, false);
                texture.Apply(false);
                File.WriteAllBytes(Path.Combine(folder, name + ".png"), texture.EncodeToPNG());
            }
            finally
            {
                RenderTexture.active = previous;
                Destroy(texture);
            }
        }

        private void VerifyCollisions(string directory)
        {
            Physics.SyncTransforms();
            var colliders = specimen.GetComponentsInChildren<CapsuleCollider>();
            var root = colliders.First(c => c.name == "Root_0");
            var ray = new Ray(At(new Vector3(0, -2.4f, 1.65f)), -front);
            bool stem = Physics.Raycast(ray, out RaycastHit stemHit, 2.6f) && colliders.Contains(stemHit.collider);
            bool rootContact = root.Raycast(new Ray(root.transform.position + Vector3.up, Vector3.down), out RaycastHit rootHit, 1.2f);
            bool ground = Physics.Raycast(At(new Vector3(0, -2.4f, 1)), Vector3.down, out var groundHit, 2) &&
                          groundHit.collider.name == "TreeLaboratory_Ground";
            var probe = new GameObject("Walking capsule probe");
            probe.transform.position = At(new Vector3(0, -1.8f, 0.085f));
            var controller = probe.AddComponent<CharacterController>();
            controller.center = Vector3.up * 0.9f;
            controller.radius = 0.27f;
            controller.height = 1.80f;
            controller.minMoveDistance = 0;
            Physics.SyncTransforms();
            CollisionFlags contacts = CollisionFlags.None;
            for (int i = 0; i < 96; i++)
                contacts |= controller.Move(-front * 0.025f);
            float finalDistance = Vector3.ProjectOnPlane(probe.transform.position - specimen.transform.position, Vector3.up).magnitude;
            Destroy(probe);
            bool walk = (contacts & CollisionFlags.Sides) != 0 && finalDistance >= 0.40f && finalDistance <= 0.63f;
            string report = FormattableString.Invariant(
                $"Stem ray={stem} ({stemHit.distance:F3} m)\nRoot ray={rootContact} ({rootHit.distance:F3} m)\nGround ray={ground} ({groundHit.distance:F3} m)\nWalk blocked={walk} at {finalDistance:F3} m\n");
            File.WriteAllText(Path.Combine(directory, "Collisions.txt"), report);
            if (!stem || !rootContact || !ground || !walk)
                Debug.LogError("Birch collision check: " + report);
        }

        private IEnumerator VerifyStates(string folder, RenderPipeline.StandardRequest request)
        {
            var env = specimen.GetComponent<BirchEnvironment>();
            Transform[] objects = specimen.GetComponentsInChildren<Transform>(true);
            Transform perch = objects.Single(t => t.name == "Anchor_Perch");
            Transform ground = objects.Single(t => t.name == "Anchor_Ground");
            var leaves = specimen.GetComponentsInChildren<SkinnedMeshRenderer>(true);
            var renderer = leaves.First(r => r.name.StartsWith("Birch_Blade_", StringComparison.Ordinal) && r.name.EndsWith("_LOD0"));
            lighting.SetCondition(TreeLabCondition.Daylight);
            env.SetSurfaceWetness(0, true);
            env.SetSeason(BirchSeason.Summer);
            var report = new StringBuilder();
            foreach (BirchSeason season in Enum.GetValues(typeof(BirchSeason)))
            {
                env.SetSeason(season);
                bool bladesShown = !renderer.forceRenderingOff;
                bool flowers = objects.Single(t => t.name == "Birch_Season_Spring").gameObject.activeSelf;
                bool fruit = objects.Single(t => t.name == "Birch_Season_Fruit").gameObject.activeSelf;
                bool buds = objects.Single(t => t.name == "Birch_Season_Buds").gameObject.activeSelf;
                if (bladesShown != (season != BirchSeason.Winter) || flowers != (season == BirchSeason.Spring) ||
                    fruit != (season is BirchSeason.Summer or BirchSeason.Autumn) || buds != (season == BirchSeason.Winter))
                    Debug.LogError("Incorrect birch phenology: " + season);
                report.AppendLine($"{season}: leaf blades={bladesShown}, flowering={flowers}, infructescences={fruit}, dormant buds={buds}");
            }

            env.SetSeason(BirchSeason.Summer);
            env.SetSurfaceWetness(0.8f);
            yield return new WaitForSecondsRealtime(0.7f);
            float measuredWetness = env.SurfaceWetness;
            report.AppendLine(FormattableString.Invariant($"Progressive wetness after 0.7 s={measuredWetness:F4}; target=0.8000"));
            if (measuredWetness <= 0 || measuredWetness >= 0.8f)
                Debug.LogError("Birch wetness did not progress towards its target.");
            env.SetSurfaceWetness(0, true);

            specimen.GetComponent<LODGroup>().ForceLOD(0);
            Vector3 rest = perch.position;
            Vector3 rootRest = ground.position;
            var baked = new Mesh();
            renderer.BakeMesh(baked);
            Vector3[] baseline = baked.vertices;
            Place(new Vector3(4.3f, -12.5f, 3.8f), new Vector3(1.1f, 0, 10.7f), 63);
            foreach (float speed in new[] { 2.5f, 12f, 0f })
            {
                env.SetWind((right + front * 0.26f).normalized * speed);
                yield return new WaitForSecondsRealtime(speed == 0 ? 3.4f : 1.8f);
                float movement = Vector3.Distance(perch.position, rest);
                renderer.BakeMesh(baked);
                Vector3[] deformed = baked.vertices;
                float maximum = 0;
                for (int i = 0; i < deformed.Length; i += 37)
                    maximum = Mathf.Max(maximum, Vector3.Distance(deformed[i], baseline[i]));
                float rootMotion = Vector3.Distance(ground.position, rootRest);
                report.AppendLine(FormattableString.Invariant($"Wind {speed:F1} m/s: perch={movement:F5} m, maximum sampled blade shift={maximum:F5} m, root={rootMotion:F6} m."));
                bool pass = speed > 0 ? maximum > 0.015f && movement > 0.001f && rootMotion < 0.0001f
                    : maximum < 0.03f && movement < 0.015f;
                if (!pass)
                    Debug.LogError($"Birch wind test failed at {speed} m/s.");
                for (int i = 0; i < 16; i++)
                {
                    RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                    yield return null;
                }
                Capture(request.destination, folder, $"wind-{speed:00}");
            }
            Destroy(baked);
            specimen.GetComponent<LODGroup>().ForceLOD(-1);
            File.WriteAllText(Path.Combine(folder, "EnvironmentChecks.txt"), report.ToString());
        }

        private IEnumerator InspectLodPath(string folder, RenderPipeline.StandardRequest request)
        {
            var group = specimen.GetComponent<LODGroup>();
            group.ForceLOD(-1);
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var csv = new StreamWriter(Path.Combine(folder, "LodPath.csv"));
            csv.WriteLine("frame,distance_m,triangles");
            for (int i = 0; i <= 180; i++)
            {
                float distance = Mathf.Lerp(10, 167, Mathf.PingPong(i / 90f, 1));
                Place(new Vector3(distance * 0.16f, -distance, 1.65f), new Vector3(0.3f, 0.3f, 9.8f), 72);
                RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                yield return null;
                csv.WriteLine(FormattableString.Invariant($"{i},{distance:F3},{Counters(triangles)}"));
                if (i % 30 == 0)
                    Capture(request.destination, folder, $"lod-path-{i:000}");
            }
        }

        private IEnumerator Measure(string directory, RenderPipeline.StandardRequest request)
        {
            if (!SystemInfo.supportsAsyncGPUReadback)
                throw new NotSupportedException("Async GPU readback is required for synchronized timing.");
            Place(new Vector3(2.5f, -28, 6.2f), new Vector3(0, 5, 8.8f), 76);
            lighting.SetCondition(TreeLabCondition.Daylight);
            var environment = specimen.GetComponent<BirchEnvironment>();
            environment.SetSeason(BirchSeason.Summer);
            environment.SetSurfaceWetness(0, true);
            using var csv = new StreamWriter(Path.Combine(directory, "FrameSamples.csv"));
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var setPass = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var tris = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            csv.WriteLine("trees,mode,frame,render_complete_ms,submit_ms,cpu_main_ms,cpu_render_ms,gpu_ms,draws,setpass,triangles,allocated_bytes,texture_bytes");
            var stocks = new List<GameObject>(100);
            var timing = new FrameTiming[1];
            var stopwatch = new Stopwatch();
            foreach (var (count, mode) in new[] { (0, "normal"), (1, "normal"), (10, "normal"), (50, "normal"),
                         (100, "normal"), (100, "shadows-off"), (100, "foliage-off") })
            {
                specimen.SetActive(count > 0);
                while (stocks.Count < count - 1)
                {
                    int n = stocks.Count + 1;
                    var clone = Instantiate(specimen, At(new Vector3((n % 11 - 5) * 10.5f, 10.5f + (n / 11) * 10.5f, 0)),
                        Quaternion.Euler(0, n * 137.5078f, 0));
                    clone.GetComponent<BirchEnvironment>().UseLaboratoryLighting(null);
                    foreach (Collider obstacle in clone.GetComponentsInChildren<Collider>())
                        obstacle.enabled = false;
                    stocks.Add(clone);
                }

                sun.shadows = mode == "shadows-off" ? LightShadows.None : LightShadows.Soft;
                if (mode == "foliage-off")
                    foreach (var stock in stocks.Prepend(specimen))
                        foreach (var renderer in stock.GetComponentsInChildren<Renderer>())
                            if (renderer.name.StartsWith("Birch_Blade_", StringComparison.Ordinal) ||
                                renderer.name.StartsWith("Birch_Spray_", StringComparison.Ordinal))
                                renderer.forceRenderingOff = true;

                for (int i = 0; i < Warmup; i++)
                {
                    RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                }

                for (int i = 0; i < Samples; i++)
                {
                    stopwatch.Restart();
                    RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                    double submit = stopwatch.Elapsed.TotalMilliseconds;
                    var pixel = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                    pixel.WaitForCompletion();
                    if (pixel.hasError)
                        throw new InvalidOperationException("Birch render synchronization failed.");
                    double render = stopwatch.Elapsed.TotalMilliseconds;
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    FrameTiming t = FrameTimingManager.GetLatestTimings(1, timing) > 0 ? timing[0] : default;
                    csv.WriteLine(FormattableString.Invariant($"{count},{mode},{i},{render:F4},{submit:F4},{t.cpuMainThreadFrameTime:F4},{t.cpuRenderThreadFrameTime:F4},{t.gpuFrameTime:F4},{Counters(draws)},{Counters(setPass)},{Counters(tris)},{Profiler.GetTotalAllocatedMemoryLong()},{Texture.currentTextureMemory}"));
                }
                csv.Flush();
                Debug.Log($"Birch benchmark: {count} trees, {mode}.");
            }
        }

        private static long Counters(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;
    }
}
