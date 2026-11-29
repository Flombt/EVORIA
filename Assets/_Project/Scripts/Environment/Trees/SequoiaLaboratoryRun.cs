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
    public sealed class SequoiaLaboratoryRun : MonoBehaviour
    {
        private const string OutputArgument = "-evoria-sequoia-lab";
        private const int Width = 2560;
        private const int Height = 1440;
        private const int Warmup = 100;
        private const int Samples = 180;
        private const float Spacing = 27f;

        [SerializeField] private Camera referenceCamera;
        [SerializeField] private Camera explorationCamera;
        [SerializeField] private MeshCollider terrain;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private GameObject tree;
        [SerializeField] private Transform rightAxis;
        [SerializeField] private Transform frontAxis;
        [SerializeField] private Transform contactRoot;

        private SequoiaEnvironment climate;
        private LODGroup lod;
        private Vector3 right;
        private Vector3 front;
        private string output;

        private readonly struct View
        {
            public readonly string name;
            public readonly Vector3 position;
            public readonly Vector3 target;
            public readonly float fov;
            public readonly TreeLabCondition light;
            public readonly int lod;
            public readonly float wetness;
            public readonly bool snow;

            public View(string name, Vector3 position, Vector3 target, float fov, TreeLabCondition light, int lod = 0,
                float wetness = 0f, bool snow = false)
            {
                this.name = name;
                this.position = position;
                this.target = target;
                this.fov = fov;
                this.light = light;
                this.lod = lod;
                this.wetness = wetness;
                this.snow = snow;
            }
        }

        private static readonly Vector3 Panorama = new(-22f, 146f, 11f);
        private static readonly Vector3 Collet = new(-6.06f, -6.25f, 1.70f);
        private static readonly Vector3 RootTarget = new(-2.8f, -2.15f, 0.56f);
        private static readonly Vector3 Crown = new(6.3f, -31.5f, 30f);
        private static readonly Vector3 CrownTarget = new(0.0f, 0.0f, 47f);
        private static readonly View[] Views =
        {
            new("01-panorama", Panorama, new(0,0,32.25f), 49, TreeLabCondition.Daylight, 1),
            new("02-collet-dry", Collet, RootTarget, 63, TreeLabCondition.Daylight),
            new("03-collet-wet", Collet, RootTarget, 63, TreeLabCondition.Daylight, wetness: 0.92f),
            new("04-bark-20cm", new(-0.35f,-2.72f,2.52f), new(-0.36f,-2.48f,2.54f), 51, TreeLabCondition.Daylight),
            new("05-scale-10m", new(-4.0f,-10f,1.70f), new(0,0,4.75f), 63, TreeLabCondition.Overcast),
            new("06-uplook-30m", new(-12.8f,-27.3f,1.70f), new(0,0,21f), 97, TreeLabCondition.Backlight),
            new("07-dusk", Panorama, new(0,0,32.25f), 49, TreeLabCondition.Dusk, 1),
            new("08-night", Panorama, new(0,0,32.25f), 49, TreeLabCondition.Night, 1),
            new("09-crown-dry", Crown, CrownTarget, 72, TreeLabCondition.Daylight),
            new("10-crown-snow", Crown, CrownTarget, 72, TreeLabCondition.Daylight, snow: true),
            new("11-lod0", new(7, -75, 17), new(0,0,32), 68, TreeLabCondition.Daylight),
            new("12-lod1", new(7, -75, 17), new(0,0,32), 68, TreeLabCondition.Daylight, 1),
            new("13-lod2", new(7, -75, 17), new(0,0,32), 68, TreeLabCondition.Daylight, 2),
        };

        public void Configure(Camera camera, Camera exploration, MeshCollider ground, TreeLaboratoryLighting conditions,
            GameObject subject, Transform rightMarker, Transform frontMarker, Transform root)
        {
            referenceCamera = camera;
            explorationCamera = exploration;
            terrain = ground;
            lighting = conditions;
            tree = subject;
            rightAxis = rightMarker;
            frontAxis = frontMarker;
            contactRoot = root;
        }

        private void OnEnable()
        {
            climate = tree.GetComponent<SequoiaEnvironment>();
            lod = tree.GetComponent<LODGroup>();
            lighting.ConditionChanged += OnLightChanged;
        }

        private void OnDisable() => lighting.ConditionChanged -= OnLightChanged;

        private void OnLightChanged(TreeLabCondition condition) =>
            climate.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 0.90f : 0f);

        private IEnumerator Start()
        {
            if (!Debug.isDebugBuild)
                yield break;
            string[] args = Environment.GetCommandLineArgs();
            int argument = Array.IndexOf(args, OutputArgument);
            if (argument < 0 || argument + 1 >= args.Length)
                yield break;

            output = Path.GetFullPath(args[argument + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            int ultra = Array.IndexOf(QualitySettings.names, "Ultra");
            if (ultra >= 0)
                QualitySettings.SetQualityLevel(ultra);
            QualitySettings.vSyncCount = 0;

            right = (rightAxis.position - tree.transform.position).normalized;
            front = (frontAxis.position - tree.transform.position).normalized;
            foreach (GameObject root in gameObject.scene.GetRootGameObjects())
                if (root != tree && root.name.StartsWith("TREE_", StringComparison.Ordinal))
                    root.SetActive(false);

            explorationCamera.transform.parent.gameObject.SetActive(false);
            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            referenceCamera.targetTexture = target;
            var request = new RenderPipeline.StandardRequest { destination = target };
            if (!RenderPipeline.SupportsRenderRequest(referenceCamera, request))
                throw new InvalidOperationException("The sequoia review requires the HDRP standard render request.");
            yield return new WaitForSecondsRealtime(1);
            WriteConfiguration();
            CheckContacts();

            try
            {
                if (args.Contains("-evoria-sequoia-motion-only"))
                    yield return InspectMotion(request);
                else
                {
                    foreach (View view in Views)
                    {
                        SetPose(Point(view.position), Point(view.target), view.fov);
                        lighting.SetCondition(view.light);
                        climate.SetSurfaceWetness(view.wetness, true);
                        climate.SetWinterCover(view.snow);
                        lod.ForceLOD(view.lod);
                        for (int i = 0; i < 20; i++)
                        {
                            RenderPipeline.SubmitRenderRequest(referenceCamera, request);
                            yield return null;
                        }
                        Capture(target, view.name);
                    }
                    climate.SetWinterCover(false);
                    lighting.SetCondition(TreeLabCondition.Daylight);
                    yield return InspectWind(request);
                    lod.ForceLOD(-1);
                    if (!args.Contains("-evoria-tree-captures-only"))
                        yield return Measure(request);
                }
            }
            finally
            {
                referenceCamera.targetTexture = null;
                target.Release();
                Destroy(target);
            }

            Debug.Log($"Giant sequoia laboratory completed. Results: {output}");
            Application.Quit();
        }

        private Vector3 Point(Vector3 local) => tree.transform.position + local.x * right - local.y * front + Vector3.up * local.z;

        private void SetPose(Vector3 position, Vector3 target, float horizontalFov)
        {
            referenceCamera.transform.SetPositionAndRotation(position, Quaternion.LookRotation(target - position));
            referenceCamera.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, (float)Width / Height);
        }

        private void WriteConfiguration()
        {
            var settings = new List<string>
            {
                $"Unity={Application.unityVersion}; OS={SystemInfo.operatingSystem}",
                $"{SystemInfo.graphicsDeviceType}; {SystemInfo.graphicsDeviceName}; {SystemInfo.graphicsMemorySize} MiB VRAM",
                $"{SystemInfo.processorType}; {SystemInfo.systemMemorySize} MiB RAM",
                $"Quality={QualitySettings.names[QualitySettings.GetQualityLevel()]}; HDRP={Width}x{Height}; VSync={QualitySettings.vSyncCount}",
                $"TAA; dynamic resolution disabled; LOD bias={QualitySettings.lodBias:F3}; fixed target",
                $"Frame timing enabled={FrameTimingManager.IsFeatureEnabled()}; warmup={Warmup}; samples={Samples}; grid spacing={Spacing} m",
                "Completion timing synchronizes one rendered pixel. Presentation is outside the measurement.",
            };
            foreach (View view in Views)
                settings.Add(FormattableString.Invariant(
                    $"{view.name}; from={Point(view.position).ToString("F3")}; to={Point(view.target).ToString("F3")}; HFOV={view.fov}; {view.light}; LOD={view.lod}; wet={view.wetness}; snow={view.snow}"));
            File.WriteAllLines(Path.Combine(output, "Configuration.txt"), settings);
        }

        private void CheckContacts()
        {
            Physics.SyncTransforms();
            Collider[] surfaces = tree.GetComponentsInChildren<Collider>();
            bool Stem(Collider c) => c.name == "COL_SequoiaStem";
            bool Root(Collider c) => c.name == "COL_Root_SouthFan";
            Vector3 contact = contactRoot.position;
            var stem = new Ray(tree.transform.position + front * 5f + Vector3.up * 1.65f, -front);
            var root = new Ray(contact + Vector3.up * 3f, Vector3.down);
            var ground = new Ray(contact + right * 1.7f + Vector3.up * 3f, Vector3.down);
            bool valid = surfaces.Single(Stem).Raycast(stem, out RaycastHit stemHit, 5f);
            bool validRoot = surfaces.Single(Root).Raycast(root, out RaycastHit rootHit, 3.8f);
            bool validGround = terrain.Raycast(ground, out RaycastHit groundHit, 6f);
            string report = FormattableString.Invariant(
                $"Stem={valid}; distance={stemHit.distance:F3} m\nSouth fan={validRoot}; distance={rootHit.distance:F3} m\nGround={validGround}; distance={groundHit.distance:F3} m\n");
            File.WriteAllText(Path.Combine(output, "Collisions.txt"), report);
            if (!valid || !validRoot || !validGround)
                Debug.LogError("Giant sequoia collision check failed. " + report);
        }

        private void Capture(RenderTexture render, string name)
        {
            var picture = new Texture2D(Width, Height, TextureFormat.RGB24, false);
            RenderTexture previous = RenderTexture.active;
            try
            {
                RenderTexture.active = render;
                picture.ReadPixels(new Rect(0, 0, Width, Height), 0, 0, false);
                picture.Apply(false);
                File.WriteAllBytes(Path.Combine(output, name + ".png"), picture.EncodeToPNG());
                Debug.Log("Giant sequoia view: " + name);
            }
            finally
            {
                RenderTexture.active = previous;
                Destroy(picture);
            }
        }

        private IEnumerator InspectWind(RenderPipeline.StandardRequest request)
        {
            Transform[] nodes = tree.GetComponentsInChildren<Transform>();
            Transform anchor = nodes.Single(t => t.name == "Wind_Anchored");
            Transform stem = nodes.Single(t => t.name == "Wind_Stem");
            Transform tip = nodes.Single(t => t.name == "Wind_Leaf_EasternElbow");
            Vector3 fixedPosition = anchor.position;
            Quaternion stemRest = stem.rotation;
            Quaternion tipRest = tip.rotation;
            SetPose(Point(Crown), Point(CrownTarget), 72);
            lod.ForceLOD(0);
            for (int frame = 0; frame < 10; frame++)
            {
                RenderPipeline.SubmitRenderRequest(referenceCamera, request);
                yield return null;
            }
            Capture(request.destination, "14-wind-rest");
            var result = new List<string>();
            foreach (float speed in new[] { 2.7f, 14f })
            {
                float anchorError = 0, stemBend = 0, tipBend = 0;
                climate.SetWind(right * speed, speed > 10f ? 0.8f : 0.1f);
                float deadline = Time.realtimeSinceStartup + 2.0f;
                while (Time.realtimeSinceStartup < deadline)
                {
                    RenderPipeline.SubmitRenderRequest(referenceCamera, request);
                    yield return null;
                    anchorError = Mathf.Max(anchorError, Vector3.Distance(anchor.position, fixedPosition));
                    stemBend = Mathf.Max(stemBend, Quaternion.Angle(stem.rotation, stemRest));
                    tipBend = Mathf.Max(tipBend, Quaternion.Angle(tip.rotation, tipRest));
                }
                result.Add(FormattableString.Invariant($"{speed:F1} m/s; stem={stemBend:F3} deg; tip={tipBend:F3} deg; anchor_drift={anchorError:F5} m"));
                if (tipBend <= 0.02f || anchorError > 0.001f)
                    Debug.LogError("Giant sequoia wind failed its fixed-root test.");
                Capture(request.destination, speed > 10f ? "16-wind-strong" : "15-wind-light");
            }

            climate.SetWind(Vector3.zero);
            yield return new WaitForSecondsRealtime(3);
            float residual = Quaternion.Angle(tip.rotation, tipRest);
            result.Add(FormattableString.Invariant($"tip_rest_error={residual:F3} deg"));
            if (residual > 0.1f)
                Debug.LogError("Giant sequoia did not return to its rest pose.");
            File.WriteAllLines(Path.Combine(output, "Wind.txt"), result);
        }

        private IEnumerator InspectMotion(RenderPipeline.StandardRequest request)
        {
            lod.ForceLOD(-1);
            lighting.SetCondition(TreeLabCondition.Daylight);
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var rows = new StreamWriter(Path.Combine(output, "LodPath.csv"));
            rows.WriteLine("frame,distance_m,triangle_count,relative_height,lod_bias");
            Vector3 center = tree.transform.position;
            Vector3 direction = (-front * 0.97f - right * 0.20f).normalized;
            for (int frame = 0; frame <= 180; frame++)
            {
                float distance = Mathf.Lerp(17, 226, Mathf.PingPong(frame / 90f, 1));
                Vector3 eyes = center + direction * distance + Vector3.up * 1.70f;
                SetPose(eyes, center + Vector3.up * 29f, 82);
                RenderPipeline.SubmitRenderRequest(referenceCamera, request);
                yield return null;
                float projected = lod.size / (2 * Vector3.Distance(eyes, center + lod.localReferencePoint)
                    * Mathf.Tan(referenceCamera.fieldOfView * Mathf.Deg2Rad * 0.5f) );
                rows.WriteLine(FormattableString.Invariant($"{frame},{distance:F2},{Last(triangles)},{projected:F4},{QualitySettings.lodBias:F3}"));
                if (frame % 30 == 0)
                    Capture(request.destination, $"lod-path-{frame:000}");
            }
        }

        private IEnumerator Measure(RenderPipeline.StandardRequest request)
        {
            if (!SystemInfo.supportsAsyncGPUReadback)
                throw new NotSupportedException("The sequoia benchmark needs asynchronous GPU readback.");
            Vector3 center = terrain.bounds.center;
            center.y = 0f;
            SetPose(center + front * 171f + Vector3.up * 8f, center + front * 33f + Vector3.up * 26f, 94);
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var passes = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var file = new StreamWriter(Path.Combine(output, "FrameSamples.csv"));
            file.WriteLine("trees,mode,frame,render_complete_ms,submit_ms,cpu_main_ms,cpu_render_ms,gpu_ms,draws,setpass,triangles,allocated_bytes,texture_bytes");
            var instances = new List<GameObject>(100) { tree };
            var stopwatch = new Stopwatch();
            var timings = new FrameTiming[1];
            foreach (var (count, mode) in new[] { (0,"normal"), (1,"normal"), (10,"normal"), (50,"normal"),
                                                (100,"normal"), (100,"shadows-off"), (100,"foliage-off") })
            {
                tree.SetActive(count > 0);
                if (count == 1)
                    tree.transform.position = SampleGround(center + front * 119f);
                while (instances.Count < count)
                {
                    int index = instances.Count;
                    int column = (index % 10 + 1) / 2 * (index % 2 == 1 ? -1 : 1);
                    Vector3 position = center + front * (119f - index / 10 * Spacing) + right * (column * Spacing);
                    var copy = Instantiate(tree, SampleGround(position), Quaternion.Euler(0, index * 137.5078f, 0));
                    foreach (Collider collider in copy.GetComponentsInChildren<Collider>())
                        collider.enabled = false;
                    instances.Add(copy);
                }

                lighting.SetDirectionalShadows(mode != "shadows-off");
                if (mode == "foliage-off")
                    foreach (GameObject instance in instances)
                        foreach (Renderer renderer in instance.GetComponentsInChildren<Renderer>())
                            if (renderer.name.Contains("_Spray_", StringComparison.Ordinal) || renderer.name.EndsWith("_Cones", StringComparison.Ordinal))
                                renderer.forceRenderingOff = true;

                for (int i = 0; i < Warmup; i++)
                {
                    RenderPipeline.SubmitRenderRequest(referenceCamera, request);
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                }
                long allocated = Profiler.GetTotalAllocatedMemoryLong();
                ulong textureBytes = Texture.currentTextureMemory;
                for (int frame = 0; frame < Samples; frame++)
                {
                    stopwatch.Restart();
                    RenderPipeline.SubmitRenderRequest(referenceCamera, request);
                    double submit = stopwatch.Elapsed.TotalMilliseconds;
                    var readback = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                    readback.WaitForCompletion();
                    if (readback.hasError)
                        throw new InvalidOperationException("HDRP GPU completion readback failed in the sequoia benchmark.");
                    double complete = stopwatch.Elapsed.TotalMilliseconds;
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    var timing = FrameTimingManager.GetLatestTimings(1, timings) > 0 ? timings[0] : default;
                    file.WriteLine(FormattableString.Invariant(
                        $"{count},{mode},{frame},{complete:F4},{submit:F4},{timing.cpuMainThreadFrameTime:F4},{timing.cpuRenderThreadFrameTime:F4},{timing.gpuFrameTime:F4},{Last(draws)},{Last(passes)},{Last(triangles)},{allocated},{textureBytes}"));
                }
                file.Flush();
                Debug.Log($"Giant sequoia measured {count} trees ({mode}) at {Width}x{Height}.");
                if (count == 100 && mode == "normal")
                    Capture(request.destination, "17-benchmark-100");
            }
        }

        private Vector3 SampleGround(Vector3 location)
        {
            if (!terrain.Raycast(new Ray(location + Vector3.up * 20f, Vector3.down), out RaycastHit hit, 40f))
                throw new InvalidOperationException("A sequoia benchmark point crosses the laboratory boundary.");
            return hit.point;
        }

        private static long Last(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;
    }
}
