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
    public sealed class BeechLaboratoryRun : MonoBehaviour
    {
        private const int Width = 2560;
        private const int Height = 1440;
        private const int Warmup = 56;
        private const int Samples = 120;

        [SerializeField] private Camera captureCamera;
        [SerializeField] private Camera exploration;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private GameObject oak;
        [SerializeField] private GameObject beech;
        [SerializeField] private MeshCollider ground;
        [SerializeField] private Vector3 right;
        [SerializeField] private Vector3 front;

        private BeechEnvironment surface;
        private bool manualCapture;

        public void Configure(Camera capture, Camera player, TreeLaboratoryLighting lab, GameObject existingOak,
            GameObject newBeech, MeshCollider terrain, Vector3 axisRight, Vector3 axisFront)
        {
            captureCamera = capture;
            exploration = player;
            lighting = lab;
            oak = existingOak;
            beech = newBeech;
            ground = terrain;
            right = axisRight;
            front = axisFront;
        }

        private void OnEnable()
        {
            surface = beech.GetComponent<BeechEnvironment>();
            lighting.ConditionChanged += ApplyConditions;
        }

        private void OnDisable() => lighting.ConditionChanged -= ApplyConditions;

        private void ApplyConditions(TreeLabCondition value) =>
            surface.SetSurfaceWetness(value == TreeLabCondition.WetSurfaces ? 1 : 0, manualCapture);

        private IEnumerator Start()
        {
            string[] args = Environment.GetCommandLineArgs();
            if (args.Contains("-evoria-tree-lab"))
            {
                beech.SetActive(false);
                yield break;
            }
            int destination = Array.IndexOf(args, "-evoria-beech-lab");
            if (!Debug.isDebugBuild || destination < 0 || destination + 1 >= args.Length)
            {
                ApplyConditions(lighting.CurrentCondition);
                surface.SetWind(right * 3.1f + front * 0.9f);
                yield break;
            }

            manualCapture = true;
            bool present = args.Contains("-evoria-beech-present");
            string output = Path.GetFullPath(args[destination + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            exploration.transform.parent.gameObject.SetActive(false);
            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            captureCamera.enabled = present;
            if (!present)
                captureCamera.targetTexture = target;
            captureCamera.aspect = (float)Width / Height;
            var request = new RenderPipeline.StandardRequest { destination = target };
            yield return new WaitForSecondsRealtime(2);
            try
            {
                if (!present && !RenderPipeline.SupportsRenderRequest(captureCamera, request))
                    throw new InvalidOperationException("The active render pipeline cannot render the laboratory camera.");
                WriteConfiguration(output, present);
                VerifyCollisions(output);
                if (!present && !args.Contains("-evoria-beech-measure-only"))
                {
                    yield return Captures(output, request);
                    yield return InspectWind(output, request);
                    yield return InspectLods(output, request);
                }
                if (present || !args.Contains("-evoria-beech-captures-only"))
                    yield return Measure(output, request, present);
            }
            finally
            {
                captureCamera.targetTexture = null;
                captureCamera.enabled = false;
                target.Release();
                Destroy(target);
            }
            Debug.Log($"Beech Laboratory completed. Results: {output}");
            Application.Quit();
        }

        private Transform Anchor(string name) => beech.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        private Vector3 World(float x, float forward, float height) =>
            beech.transform.position + right * x + front * forward + Vector3.up * height;

        private void PlaceCamera(Vector3 eye, Vector3 aim, float horizontalFov)
        {
            captureCamera.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(aim - eye));
            captureCamera.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, captureCamera.aspect);
        }

        private readonly struct View
        {
            public readonly string name;
            public readonly Vector3 eye;
            public readonly Vector3 aim;
            public readonly float fov;
            public readonly TreeLabCondition condition;
            public readonly int lod;

            public View(string name, Vector3 eye, Vector3 aim, float fov, TreeLabCondition condition, int lod = 0)
            {
                this.name = name;
                this.eye = eye;
                this.aim = aim;
                this.fov = fov;
                this.condition = condition;
                this.lod = lod;
            }
        }

        private IEnumerator Captures(string output, RenderPipeline.StandardRequest request)
        {
            var treeLod = beech.GetComponent<LODGroup>();
            var oakLod = oak.GetComponent<LODGroup>();
            Vector3 stem = Anchor("Anchor_Bark_Macro").position;
            Vector3 surfaceNormal = (stem - World(0, 0, 1.58f)).normalized;
            Vector3 midpoint = (oak.transform.position + beech.transform.position) * 0.5f;
            Vector3 wide = midpoint + front * 48f + right * 1.5f + Vector3.up * 6.2f;
            Vector3 crown = World(0.5f, 0, 14.25f);
            Vector3 portrait = World(15, 43, 10);
            var daylight = TreeLabCondition.Daylight;
            var list = new List<View>
            {
                new("01-oak-and-beech", wide, midpoint + Vector3.up * 13f, 74f, daylight),
                new("02-beech-daylight", portrait, crown, 74f, daylight),
                new("03-bark-20cm", stem + surfaceNormal * 0.20f, stem, 58f, daylight),
                new("04-bark-50cm-dry", stem + surfaceNormal * 0.50f, stem, 53f, TreeLabCondition.Overcast),
                new("05-bark-50cm-wet", stem + surfaceNormal * 0.50f, stem, 53f, TreeLabCondition.Overcast),
                new("06-stem-2m", stem + surfaceNormal * 2f, stem + Vector3.up * 0.25f, 73f, daylight),
                new("07-beech-10m", stem + front * 10f, World(0, 0, 7), 84f, daylight),
                new("08-root", World(-3.73f, 3.7f, 1.51f), World(-0.90f, 0.48f, 0.38f), 63f, daylight),
                new("09-canopy-backlight", World(-2.7f, 4.1f, 1.7f), World(0.8f, -1.7f, 10.8f), 72f, TreeLabCondition.Backlight),
                new("10-dawn", portrait, crown, 74f, TreeLabCondition.Dawn),
                new("11-overcast", portrait, crown, 74f, TreeLabCondition.Overcast),
                new("12-dusk", portrait, crown, 74f, TreeLabCondition.Dusk),
                new("13-moonlight", portrait, crown, 74f, TreeLabCondition.Night),
                new("14-canopy-profile", World(-43, 0, 13.8f), crown, 74f, daylight),
                new("15-lod0", portrait, crown, 74f, daylight, 0),
                new("16-lod1", portrait, crown, 74f, daylight, 1),
                new("17-lod2", portrait, crown, 74f, daylight, 2),
                new("18-lod3", portrait, crown, 74f, daylight, 3),
                new("22-wet-surfaces", portrait, crown, 74f, TreeLabCondition.WetSurfaces),
            };
            using var csv = new StreamWriter(Path.Combine(output, "Views.csv"));
            csv.WriteLine("view,eye_x,eye_y,eye_z,aim_x,aim_y,aim_z,aim_distance_m,bark_distance_m,hfov,condition,wetness,forced_lod");
            oakLod.ForceLOD(0);
            foreach (View view in list)
            {
                oak.SetActive(view.name == "01-oak-and-beech");
                PlaceCamera(view.eye, view.aim, view.fov);
                treeLod.ForceLOD(view.lod);
                lighting.SetCondition(view.condition);
                if (view.name == "05-bark-50cm-wet")
                    surface.SetSurfaceWetness(1, true);
                if (view.condition == TreeLabCondition.Night)
                    lighting.SetInspectionExposure(-3.8f);
                csv.WriteLine(FormattableString.Invariant($"{view.name},{view.eye.x:F3},{view.eye.y:F3},{view.eye.z:F3},{view.aim.x:F3},{view.aim.y:F3},{view.aim.z:F3},{Vector3.Distance(view.eye, view.aim):F3},{Vector3.Distance(view.eye, stem):F3},{view.fov},{view.condition},{surface.SurfaceWetness:F2},{view.lod}"));
                yield return Draw(request, 18);
                Capture(request.destination, output, view.name);
            }
            oakLod.ForceLOD(-1);
            treeLod.ForceLOD(0);
            PlaceCamera(portrait, crown, 74f);
            lighting.SetCondition(daylight);
            surface.SetSeason(BeechSeason.LateAutumn);
            yield return Draw(request, 22);
            Capture(request.destination, output, "19-autumn");
            surface.SetSeason(BeechSeason.Winter);
            yield return Draw(request, 22);
            Capture(request.destination, output, "20-winter");
            surface.SetMarcescence(true);
            yield return Draw(request, 12);
            Capture(request.destination, output, "23-marcescence");
            surface.SetMarcescence(false);
            surface.SetSeason(BeechSeason.Summer);
            treeLod.ForceLOD(-1);
        }

        private IEnumerator Draw(RenderPipeline.StandardRequest request, int frames)
        {
            for (int i = 0; i < frames; i++)
            {
                RenderPipeline.SubmitRenderRequest(captureCamera, request);
                yield return null;
            }
        }

        private void VerifyCollisions(string output)
        {
            Physics.SyncTransforms();
            Vector3 stem = Anchor("Anchor_Bark_Macro").position;
            Vector3 root = Anchor("Anchor_Root_RillShoulder").position;
            Vector3 pivot = Anchor("Anchor_Ground").position;
            var wood = beech.GetComponentInChildren<MeshCollider>();
            bool trunkHit = wood.Raycast(new Ray(stem + front * 3f, -front), out var trunk, 3.4f);
            bool rootHit = wood.Raycast(new Ray(root + Vector3.up * 3f, Vector3.down), out var shoulder, 3.4f);
            bool groundHit = ground.Raycast(new Ray(pivot + Vector3.up * 5, Vector3.down), out var terrain, 10);
            static string Result(string label, bool hit, RaycastHit sample) => hit
                ? FormattableString.Invariant($"{label}=Hit at {sample.distance:F4} m")
                : $"{label}=Miss";
            string text = string.Join("\n", Result("Stem", trunkHit, trunk), Result("Root", rootHit, shoulder),
                Result("Ground at pivot", groundHit, terrain));
            File.WriteAllText(Path.Combine(output, "Collisions.txt"), text + "\n");
            if (!trunkHit || !rootHit || !groundHit || Mathf.Abs(terrain.distance - 5f) > 0.08f)
                Debug.LogError("Beech laboratory collision mismatch. " + text);
        }

        private IEnumerator InspectWind(string output, RenderPipeline.StandardRequest request)
        {
            var rig = beech.GetComponentsInChildren<Transform>(true);
            string[] jointNames = { "Wind_Anchored", "Wind_Stem", "Wind_Bough_LowCurtain", "Wind_Spray_LowCurtain", "Wind_Leaf_LowCurtain" };
            var joints = jointNames.Select(name => rig.Single(t => t.name == name)).ToArray();
            Quaternion[] rest = joints.Select(joint => joint.localRotation).ToArray();
            Vector3[] position = joints.Select(joint => joint.position).ToArray();
            beech.GetComponent<LODGroup>().ForceLOD(0);
            Vector3 branch = Anchor("Anchor_Shoot_Review").position;
            PlaceCamera(branch + front * 8.3f - right * 1.5f - Vector3.up * 1.5f, branch, 62f);
            yield return Draw(request, 18);
            Capture(request.destination, output, "21-wind-rest");
            surface.SetWind(right * 12f - front * 5.2f);
            using var csv = new StreamWriter(Path.Combine(output, "Wind.csv"));
            csv.WriteLine("frame,time,joint,local_delta_degrees,world_displacement_m");
            int frame = 0;
            foreach (int windFrame in new[] { 20, 44, 68 })
            {
                while (frame < windFrame)
                {
                    RenderPipeline.SubmitRenderRequest(captureCamera, request);
                    yield return null;
                    for (int i = 0; i < joints.Length; i++)
                        csv.WriteLine(FormattableString.Invariant($"{frame},{Time.time:F4},{jointNames[i]},{Quaternion.Angle(joints[i].localRotation, rest[i]):F5},{Vector3.Distance(position[i], joints[i].position):F5}"));
                    frame++;
                }
                Capture(request.destination, output, $"wind-{frame:000}");
            }
            surface.SetWind(Vector3.zero);
            beech.GetComponent<LODGroup>().ForceLOD(-1);
            yield return null;
        }

        private IEnumerator InspectLods(string output, RenderPipeline.StandardRequest request)
        {
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var csv = new StreamWriter(Path.Combine(output, "LodPath.csv"));
            csv.WriteLine("frame,distance_m,lod_bias,triangles");
            for (int i = 0; i <= 140; i++)
            {
                float distance = Mathf.Lerp(11f, 385f, (float)i / 140);
                PlaceCamera(World(0, distance, 1.68f), World(0, 0, 12.3f), 72f);
                RenderPipeline.SubmitRenderRequest(captureCamera, request);
                yield return null;
                csv.WriteLine(FormattableString.Invariant($"{i},{distance:F3},{QualitySettings.lodBias:F3},{Last(triangles)}"));
                if (i % 35 == 0)
                    Capture(request.destination, output, $"lod-path-{i:000}");
            }
        }

        private IEnumerator Measure(string output, RenderPipeline.StandardRequest request, bool present)
        {
            if (!present && !SystemInfo.supportsAsyncGPUReadback)
                throw new NotSupportedException("The renderer does not support the benchmark synchronization.");
            var copies = new List<BeechEnvironment>();
            var timings = new FrameTiming[1];
            var clock = new Stopwatch();
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var batches = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Batches Count");
            using var passes = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var gpuMemory = ProfilerRecorder.StartNew(ProfilerCategory.Memory, "Gfx Used Memory");
            using var csv = new StreamWriter(Path.Combine(output, "FrameSamples.csv"));
            csv.WriteLine("trees,mode,frame,render_complete_ms,submit_ms,main_ms,render_thread_ms,gpu_ms,draws,batches,setpass,triangles,allocated_bytes,texture_bytes,gfx_bytes");
            oak.SetActive(false);
            lighting.SetCondition(TreeLabCondition.Daylight);
            GameObject prototype = Instantiate(beech);
            prototype.SetActive(false);
            foreach (var (count, mode) in new[] { (0, "open"), (1, "near"), (1, "near-shadows-off"),
                         (1, "near-foliage-off"), (1, "open"), (10, "open"), (32, "open"), (32, "wind"), (32, "shadows-off"), (32, "foliage-off") })
            {
                bool near = mode.StartsWith("near", StringComparison.Ordinal);
                bool wind = mode == "wind";
                bool bare = mode.EndsWith("foliage-off", StringComparison.Ordinal);
                var season = bare ? BeechSeason.Winter : BeechSeason.Summer;
                beech.SetActive(count > 0);
                surface.SetSeason(season);
                surface.SetWind(wind ? right * 7.4f : Vector3.zero);
                lighting.SetDirectionalShadows(!mode.EndsWith("shadows-off", StringComparison.Ordinal));
                if (near)
                    PlaceCamera(World(6.5f, 17.5f, 1.68f), World(0, 0, 11), 84f);
                else
                    PlaceCamera(World(1, 82, 16), World(1, -36, 9.2f), 84f);
                while (copies.Count < count - 1)
                {
                    int id = copies.Count;
                    int number = id + 1, row = number / 7;
                    float x = (number % 7 - 3) * 23.5f + (row % 2) * 6.4f;
                    Vector3 pos = World(x, -row * 25.5f, 10);
                    if (ground.Raycast(new Ray(pos, Vector3.down), out var floor, 30))
                        pos = floor.point;
                    else
                        pos.y = beech.transform.position.y;
                    GameObject copy = Instantiate(prototype, pos, Quaternion.Euler(0, number * 137.5078f, 0));
                    var environment = copy.GetComponent<BeechEnvironment>();
                    foreach (Collider collision in copy.GetComponentsInChildren<Collider>())
                        collision.enabled = false;
                    copy.SetActive(true);
                    copies.Add(environment);
                }
                foreach (BeechEnvironment copy in copies)
                {
                    copy.SetSeason(season);
                    copy.SetWind(wind ? right * 7.4f : Vector3.zero);
                }
                for (int i = 0; i < Warmup; i++)
                {
                    if (!present)
                        RenderPipeline.SubmitRenderRequest(captureCamera, request);
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                }
                for (int frame = 0; frame < Samples; frame++)
                {
                    double submission = double.NaN;
                    double render = double.NaN;
                    if (!present)
                    {
                        clock.Restart();
                        RenderPipeline.SubmitRenderRequest(captureCamera, request);
                        submission = clock.Elapsed.TotalMilliseconds;
                        var fence = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                        fence.WaitForCompletion();
                        if (fence.hasError)
                            throw new InvalidOperationException("Laboratory GPU synchronization failed.");
                        render = clock.Elapsed.TotalMilliseconds;
                    }
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    var measured = FrameTimingManager.GetLatestTimings(1, timings) > 0 ? timings[0] : default;
                    csv.WriteLine(FormattableString.Invariant($"{count},{mode},{frame},{render:F4},{submission:F4},{measured.cpuMainThreadFrameTime:F4},{measured.cpuRenderThreadFrameTime:F4},{measured.gpuFrameTime:F4},{Last(draws)},{Last(batches)},{Last(passes)},{Last(triangles)},{Profiler.GetTotalAllocatedMemoryLong()},{Texture.currentTextureMemory},{Last(gpuMemory)}"));
                }
                csv.Flush();
                Debug.Log($"Beech measured {count} trees: {mode}.");
            }
            Destroy(prototype);
        }

        private static long Last(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;

        private void WriteConfiguration(string output, bool present)
        {
            var record = new StringBuilder()
                .AppendLine($"Unity {Application.unityVersion} | {SystemInfo.operatingSystem}")
                .AppendLine($"{SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsDeviceName} | {SystemInfo.graphicsMemorySize} MiB VRAM")
                .AppendLine($"{SystemInfo.processorType} | {SystemInfo.systemMemorySize} MiB RAM")
                .AppendLine($"{QualitySettings.names[QualitySettings.GetQualityLevel()]} | {Width}x{Height} | TAA | LOD bias {QualitySettings.lodBias}")
                .AppendLine($"Timing manager {FrameTimingManager.IsFeatureEnabled()} | warmup {Warmup} | measured {Samples}")
                .AppendLine(present
                    ? $"Normal HDRP camera on the Player display ({Screen.width}x{Screen.height}), VSync and dynamic resolution off."
                    : "Offscreen HDRP request, VSync and dynamic resolution off. One-pixel GPU readback per measured frame.");
            File.WriteAllText(Path.Combine(output, "Configuration.txt"), record.ToString());
        }

        private static void Capture(RenderTexture target, string output, string name)
        {
            var frame = new Texture2D(Width, Height, TextureFormat.RGB24, false);
            RenderTexture previous = RenderTexture.active;
            try
            {
                RenderTexture.active = target;
                frame.ReadPixels(new Rect(0, 0, Width, Height), 0, 0, false);
                frame.Apply(false);
                File.WriteAllBytes(Path.Combine(output, name + ".png"), frame.EncodeToPNG());
            }
            finally
            {
                RenderTexture.active = previous;
                Destroy(frame);
            }
        }
    }
}
