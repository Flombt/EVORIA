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
using UnityEngine.SceneManagement;
using Stopwatch = System.Diagnostics.Stopwatch;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class SilverFirLaboratoryRun : MonoBehaviour
    {
        private const int Width = 2560;
        private const int Height = 1440;
        private const int Warmup = 60;
        private const int Samples = 120;

        [SerializeField] private Camera diagnostic;
        [SerializeField] private Camera exploration;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private GameObject fir;
        [SerializeField] private Collider ground;
        [SerializeField] private GameObject litter;
        [SerializeField] private Vector3 right;
        [SerializeField] private Vector3 front;

        private SilverFirEnvironment tree;

        public void Configure(Camera diagnosticCamera, Camera explorationCamera, TreeLaboratoryLighting conditions,
            GameObject specimen, Collider floor, GameObject needles, Vector3 side, Vector3 forward)
        {
            diagnostic = diagnosticCamera;
            exploration = explorationCamera;
            lighting = conditions;
            fir = specimen;
            ground = floor;
            litter = needles;
            right = side;
            front = forward;
        }

        private void OnEnable()
        {
            tree = fir.GetComponent<SilverFirEnvironment>();
            lighting.ConditionChanged += OnCondition;
        }

        private void OnDisable() => lighting.ConditionChanged -= OnCondition;

        private void OnCondition(TreeLabCondition condition) =>
            tree.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? .88f : 0);

        private Vector3 Local(float x, float y, float z) => fir.transform.position + right * x + Vector3.up * y - front * z;

        private static Transform Anchor(GameObject owner, string name) =>
            owner.GetComponentsInChildren<Transform>(true).First(t => t.name == name);

        private void Aim(Vector3 eye, Vector3 target, float horizontalFov)
        {
            diagnostic.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(target - eye, Vector3.up));
            diagnostic.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, Width / (float)Height);
        }

        private IEnumerator Start()
        {
            var args = Environment.GetCommandLineArgs();
            int outputIndex = Array.IndexOf(args, "-evoria-silver-fir");
            if (!Debug.isDebugBuild || outputIndex < 0 || outputIndex + 1 >= args.Length)
                yield break;
            string output = Path.GetFullPath(args[outputIndex + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            int quality = Array.IndexOf(QualitySettings.names, "Ultra");
            if (quality >= 0)
                QualitySettings.SetQualityLevel(quality, true);
            QualitySettings.lodBias = 1;
            exploration.transform.parent.gameObject.SetActive(false);
            foreach (var obj in gameObject.scene.GetRootGameObjects())
                if (obj != fir && obj.name.StartsWith("TREE_", StringComparison.Ordinal))
                    obj.SetActive(false);

            var configuration = new StringBuilder()
                .AppendLine($"Unity {Application.unityVersion}, {SystemInfo.operatingSystem}")
                .AppendLine($"{SystemInfo.graphicsDeviceType}, {SystemInfo.graphicsDeviceName}, {SystemInfo.graphicsMemorySize} MiB VRAM")
                .AppendLine($"{SystemInfo.processorType}, {SystemInfo.systemMemorySize} MiB RAM")
                .AppendLine($"{QualitySettings.names[QualitySettings.GetQualityLevel()]}, 2560 × 1440, fixed resolution, VSync off, LOD bias 1")
                .AppendLine($"HDRP offscreen target, {Warmup} warmup and {Samples} measured requests, 1-pixel GPU completion fence")
                .AppendLine($"Frame timing feature enabled={FrameTimingManager.IsFeatureEnabled()}, wind 4.31 m/s in normal benchmark cases.");
            var texture = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            texture.Create();
            diagnostic.targetTexture = texture;
            diagnostic.allowDynamicResolution = false;
            var request = new RenderPipeline.StandardRequest { destination = texture };
            if (!RenderPipeline.SupportsRenderRequest(diagnostic, request))
                throw new InvalidOperationException("The Silver Fir Laboratory requires HDRP render requests.");
            try
            {
                yield return new WaitForSecondsRealtime(.7f);
                yield return ValidatePlacement(output);
                if (!args.Contains("-evoria-silver-fir-benchmark-only"))
                    yield return CaptureStudies(output, request, configuration);
                if (!args.Contains("-evoria-silver-fir-captures-only"))
                    yield return Benchmark(output, request);
                File.WriteAllText(Path.Combine(output, "Configuration.txt"), configuration.ToString());
            }
            finally
            {
                diagnostic.targetTexture = null;
                texture.Release();
                Destroy(texture);
            }
            Debug.Log("Silver Fir Laboratory completed.");
            Application.Quit();
        }

        private IEnumerator ValidatePlacement(string output)
        {
            var isolated = SceneManager.CreateScene("Autonomous Silver Fir", new CreateSceneParameters(LocalPhysicsMode.Physics3D));
            var copy = Instantiate(fir, Vector3.zero, Quaternion.identity);
            SceneManager.MoveGameObjectToScene(copy, isolated);
            var physics = isolated.GetPhysicsScene();
            physics.Simulate(.02f);
            var colliders = copy.GetComponentsInChildren<MeshCollider>();
            var stem = colliders.Single(c => c.name == "COL_Fir_Stem");
            var root = colliders.Single(c => c.name == "COL_Fir_Root_00");
            var debris = Anchor(copy, "Anchor_Debris");
            bool trunk = stem.Raycast(new Ray(front * 3 + Vector3.up * 1.65f, -front), out RaycastHit stemHit, 4);
            bool roots = root.Raycast(new Ray(debris.position + Vector3.up * 2, Vector3.down), out RaycastHit rootHit, 3);
            bool capsule = physics.CapsuleCast(front * 3 + Vector3.up * .33f, front * 3 + Vector3.up * 1.45f,
                .24f, -front, out var capsuleHit, 3) && capsuleHit.collider == stem;
            bool floor = ground.Raycast(new Ray(Local(2.5f, 3, -1), Vector3.down), out _, 6);
            Vector3 startPerch = Anchor(copy, "Anchor_Perch").position;
            Vector3 startGround = Anchor(copy, "Anchor_Ground").position;
            var state = copy.GetComponent<SilverFirEnvironment>();
            state.SetWind(9.5f * right + 2 * front);
            state.SetSurfaceWetness(.83f);
            state.SetSeason(SilverFirSeason.Winter);
            state.SetSnowLoad(.67f);
            yield return new WaitForSecondsRealtime(1.3f);
            float perchTravel = Vector3.Distance(startPerch, Anchor(copy, "Anchor_Perch").position);
            float rootTravel = Vector3.Distance(startGround, Anchor(copy, "Anchor_Ground").position);
            float wetness = state.SurfaceWetness;
            state.SetWind(Vector3.zero);
            state.SetSeason(SilverFirSeason.Summer);
            state.SetSurfaceWetness(0, true);
            yield return new WaitForEndOfFrame();
            float reset = Vector3.Distance(startPerch, Anchor(copy, "Anchor_Perch").position);
            string report = FormattableString.Invariant(
                $"Empty physics scene: stem={trunk} {stemHit.distance:F3} m, root={roots} {rootHit.distance:F3} m, walking capsule={capsule}\nLaboratory floor={floor}, winter gust: perch travel={perchTravel:F4} m, pivot travel={rootTravel:F6} m, wetness after 1.3 s={wetness:F3}, dry/rest error={reset:F6} m\n");
            File.WriteAllText(Path.Combine(output, "Placement.txt"), report);
            yield return SceneManager.UnloadSceneAsync(isolated);
            if (!trunk || !roots || !capsule || !floor || perchTravel < .004f || rootTravel > .0001f || reset > .0001f || wetness <= 0)
                Debug.LogError("Silver fir placement validation failed. " + report);
        }

        private IEnumerator CaptureStudies(string output, RenderPipeline.StandardRequest request, StringBuilder configuration)
        {
            var group = fir.GetComponent<LODGroup>();
            Vector3 cone = Anchor(fir, "Anchor_ConeReview").position;
            Vector3 twig = Anchor(fir, "Anchor_RamuleReview").position;
            tree.SetWind(Vector3.zero);
            var views = new[]
            {
                ("01-daylight", Local(18, 13, -42), Local(0, 16.5f, 0), 77f, TreeLabCondition.Daylight, -1, SilverFirSeason.Summer),
                ("02-overcast", Local(-16, 15, -43), Local(0, 16.4f, 0), 76f, TreeLabCondition.Overcast, 1, SilverFirSeason.Summer),
                ("03-eye-backlight", Local(2.9f, 1.65f, -6.9f), Local(0, 7, 0), 80f, TreeLabCondition.Backlight, 0, SilverFirSeason.Summer),
                ("04-collar", Local(1.85f, .73f, -1.53f), Local(.06f, .34f, .01f), 55f, TreeLabCondition.Daylight, 0, SilverFirSeason.Summer),
                ("05-bark-dry", Local(.67f, 1.56f, -.69f), Local(.2f, 1.48f, -.29f), 52f, TreeLabCondition.WetSurfaces, 0, SilverFirSeason.Summer),
                ("06-bark-wet", Local(.67f, 1.56f, -.69f), Local(.2f, 1.48f, -.29f), 52f, TreeLabCondition.WetSurfaces, 0, SilverFirSeason.Summer),
                ("07-dusk", Local(14, 9, -37), Local(0, 15.8f, 0), 79f, TreeLabCondition.Dusk, -1, SilverFirSeason.Autumn),
                ("08-night", Local(16, 13, -39), Local(0, 16.7f, 0), 81f, TreeLabCondition.Night, -1, SilverFirSeason.Summer),
                ("09-winter", Local(11, 13, -28), Local(0, 15, 0), 87f, TreeLabCondition.Overcast, 0, SilverFirSeason.Winter),
                ("10-ramule", twig + front * .48f + right * .27f - Vector3.up * .16f, twig, 50f, TreeLabCondition.Daylight, 0, SilverFirSeason.Spring),
                ("11-cone", cone + front * .57f + right * .21f + Vector3.up * .34f, cone + Vector3.up * .08f,
                    52f, TreeLabCondition.Overcast, 0, SilverFirSeason.Summer)
            };
            Vector3 lodEye = Local(20, 11, -38);
            Vector3 lodFocus = Local(0, 16.4f, 0);
            foreach (var view in views.Concat(Enumerable.Range(0, 3).Select(i =>
                         ($"12-lod{i}", lodEye, lodFocus, 78f, TreeLabCondition.Daylight, i, SilverFirSeason.Summer))))
            {
                var (name, eye, focus, fov, condition, lod, season) = view;
                lighting.SetCondition(condition);
                tree.SetSeason(season);
                tree.SetSnowLoad(season == SilverFirSeason.Winter ? .65f : 0);
                tree.SetSurfaceWetness(name == "06-bark-wet" ? .88f : 0, true);
                group.ForceLOD(lod);
                Aim(eye, focus, fov);
                configuration.AppendLine(FormattableString.Invariant($"{name} at {eye:F3}, aim {focus:F3}, HFOV {fov}, {condition}, LOD {lod}, {season}"));
                for (int i = 0; i < 16; i++)
                {
                    RenderPipeline.SubmitRenderRequest(diagnostic, request);
                    yield return null;
                }
                SaveCapture(request.destination, output, name);
                Debug.Log("Silver fir capture " + name);
            }
            group.ForceLOD(-1);
            lighting.SetCondition(TreeLabCondition.Daylight);
            tree.SetWind((right + front * .32f) * 6.3f);
            using var trace = new StreamWriter(Path.Combine(output, "LodPath.csv"));
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            trace.WriteLine("frame,distance_m,projected_height_estimate,triangles,perch_x,perch_y,perch_z");
            Vector3 look = Local(0, 12.5f, 0);
            Transform perch = Anchor(fir, "Anchor_Perch");
            for (int i = 0; i <= 144; i++)
            {
                float progress = Mathf.PingPong(i / 72f, 1);
                float distance = Mathf.Lerp(14, 195, progress);
                Vector3 eye = Local(Mathf.Lerp(-5.0f, 19f, progress), 1.65f, -distance);
                Aim(eye, look, 86);
                RenderPipeline.SubmitRenderRequest(diagnostic, request);
                yield return null;
                var point = perch.position;
                float relative = 34 / (2 * Vector3.Distance(eye, look) * Mathf.Tan(diagnostic.fieldOfView * .5f * Mathf.Deg2Rad));
                trace.WriteLine(FormattableString.Invariant($"{i},{distance:F3},{relative:F4},{Last(triangles)},{point.x:F5},{point.y:F5},{point.z:F5}"));
                if (i is 0 or 24 or 48 or 72 or 120 or 144)
                    SaveCapture(request.destination, output, $"motion-{i:000}");
            }
        }

        private IEnumerator Benchmark(string output, RenderPipeline.StandardRequest request)
        {
            Aim(Local(0, 7.8f, -36), Local(0, 12.9f, 10), 84);
            lighting.SetCondition(TreeLabCondition.Daylight);
            tree.SetSeason(SilverFirSeason.Summer);
            tree.SetSurfaceWetness(0, true);
            var copies = new List<GameObject>(99);
            Vector3 wind = (right + front * .32f) * 4.1f;
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var batches = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var csv = new StreamWriter(Path.Combine(output, "FrameSamples.csv"));
            csv.WriteLine("trees,case,frame,complete_ms,submit_ms,cpu_main_ms,cpu_render_ms,gpu_ms,draw_calls,setpass,triangles,allocated_bytes,texture_bytes");
            var timer = new Stopwatch();
            var timingArray = new FrameTiming[1];
            foreach (var (count, mode) in new[] { (0, "normal"), (1, "normal"), (10, "normal"), (50, "normal"),
                         (100, "normal"), (100, "shadows-off"), (100, "foliage-off"), (100, "calm") })
            {
                fir.SetActive(count > 0);
                litter.SetActive(count > 0);
                while (copies.Count < count - 1)
                {
                    int index = copies.Count;
                    Vector3 pos = Local((index % 11 - 5) * 13.2f, 0, 16.3f + index / 11 * 13.2f);
                    if (ground.Raycast(new Ray(pos + Vector3.up * 18, Vector3.down), out var hit, 36))
                        pos = hit.point;
                    float angle = index * 137.5078f + 14;
                    var instance = Instantiate(fir, pos, Quaternion.Euler(0, angle, 0));
                    foreach (var collision in instance.GetComponentsInChildren<Collider>())
                        collision.enabled = false;
                    copies.Add(instance);
                }
                lighting.SetDirectionalShadows(mode != "shadows-off");
                foreach (var specimen in copies.Prepend(fir))
                {
                    specimen.GetComponent<SilverFirEnvironment>().SetWind(mode == "calm" ? Vector3.zero : wind);
                    foreach (var renderer in specimen.GetComponentsInChildren<Renderer>(true))
                        if (renderer.name.StartsWith("Fir_Needles", StringComparison.Ordinal)
                            || renderer.name.StartsWith("Fir_Sprays", StringComparison.Ordinal))
                            renderer.forceRenderingOff = mode == "foliage-off";
                }
                for (int i = 0; i < Warmup; i++)
                {
                    RenderPipeline.SubmitRenderRequest(diagnostic, request);
                    yield return null;
                }
                long memory = Profiler.GetTotalAllocatedMemoryLong();
                ulong textureBytes = Texture.currentTextureMemory;
                for (int i = 0; i < Samples; i++)
                {
                    timer.Restart();
                    RenderPipeline.SubmitRenderRequest(diagnostic, request);
                    double submitted = timer.Elapsed.TotalMilliseconds;
                    var read = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                    read.WaitForCompletion();
                    if (read.hasError)
                        throw new InvalidOperationException("Silver fir GPU timing readback failed.");
                    double complete = timer.Elapsed.TotalMilliseconds;
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    FrameTiming actual = FrameTimingManager.GetLatestTimings(1, timingArray) > 0 ? timingArray[0] : default;
                    csv.WriteLine(FormattableString.Invariant(
                        $"{count},{mode},{i},{complete:F4},{submitted:F4},{actual.cpuMainThreadFrameTime:F4},{actual.cpuRenderThreadFrameTime:F4},{actual.gpuFrameTime:F4},{Last(draws)},{Last(batches)},{Last(triangles)},{memory},{textureBytes}"));
                }
                csv.Flush();
                Debug.Log($"Silver fir benchmark {count} {mode} complete.");
            }
            foreach (var specimen in copies)
                Destroy(specimen);
        }

        private static long Last(ProfilerRecorder counter) => counter.Valid ? counter.LastValue : -1;

        private static void SaveCapture(RenderTexture texture, string output, string name)
        {
            RenderTexture prior = RenderTexture.active;
            var pixels = new Texture2D(Width, Height, TextureFormat.RGB24, false);
            try
            {
                RenderTexture.active = texture;
                pixels.ReadPixels(new Rect(0, 0, Width, Height), 0, 0, false);
                pixels.Apply(false);
                File.WriteAllBytes(Path.Combine(output, name + ".png"), pixels.EncodeToPNG());
            }
            finally
            {
                RenderTexture.active = prior;
                Destroy(pixels);
            }
        }
    }
}
