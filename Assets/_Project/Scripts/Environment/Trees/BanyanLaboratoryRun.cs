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
    public sealed class BanyanLaboratoryRun : MonoBehaviour
    {
        private const int Width = 2560;
        private const int Height = 1440;
        private const int Warmup = 65;
        private const int Samples = 100;

        [SerializeField] private Camera view;
        [SerializeField] private BanyanEnvironment tree;
        [SerializeField] private Collider soil;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private Transform field;
        [SerializeField] private TreeLaboratoryRun.Pose[] poses;

        public void Configure(Camera camera, BanyanEnvironment banyan, Collider ground, TreeLaboratoryLighting conditions,
            Transform benchmark, TreeLaboratoryRun.Pose[] captures)
        {
            view = camera;
            tree = banyan;
            soil = ground;
            lighting = conditions;
            field = benchmark;
            poses = captures;
        }

        public static bool IsCanopy(Renderer renderer) => renderer.name.StartsWith("Banyan_Blade_", StringComparison.Ordinal)
            || renderer.name.StartsWith("Banyan_Sprig_", StringComparison.Ordinal);

        private IEnumerator Start()
        {
            string[] args = Environment.GetCommandLineArgs();
            int output = Array.IndexOf(args, "-evoria-banyan-report");
            if (output < 0 || output + 1 >= args.Length || !Debug.isDebugBuild)
                yield break;
            string directory = Path.GetFullPath(args[output + 1]);
            Directory.CreateDirectory(directory);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            view.targetTexture = target;
            var request = new RenderPipeline.StandardRequest { destination = target };
            yield return new WaitForSecondsRealtime(1.5f);
            if (!RenderPipeline.SupportsRenderRequest(view, request) || !SystemInfo.supportsAsyncGPUReadback)
            {
                Debug.LogError("HDRP request or asynchronous GPU readback unavailable.");
                Application.Quit(1);
                yield break;
            }

            var configuration = new StringBuilder().AppendLine($"Unity {Application.unityVersion} | {SystemInfo.operatingSystem}")
                .AppendLine($"{SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsDeviceName} | {SystemInfo.graphicsMemorySize} MiB VRAM")
                .AppendLine($"{SystemInfo.processorType} | {SystemInfo.systemMemorySize} MiB RAM")
                .AppendLine($"Quality {QualitySettings.names[QualitySettings.GetQualityLevel()]} / DRS off / TAA / VSync off / {Width}x{Height}")
                .AppendLine($"Development Player, HDRP offscreen request, synchronized readback; warmup {Warmup}, samples {Samples}.")
                .AppendLine($"LOD bias {QualitySettings.lodBias:F2}; population spacing 37 m; frame timings {FrameTimingManager.IsFeatureEnabled()}.");
            foreach (var pose in poses)
                configuration.AppendLine(FormattableString.Invariant($"{pose.transform.name}: {pose.transform.position:F3}, {pose.transform.eulerAngles:F2}, HFOV {pose.horizontalFov}, {pose.condition}, LOD {pose.forcedLod}"));
            File.WriteAllText(Path.Combine(directory, "Configuration.txt"), configuration.ToString());
            bool physics = CheckCollisions(directory);
            var lod = tree.GetComponent<LODGroup>();
            try
            {
                if (!args.Contains("-evoria-banyan-benchmark-only"))
                {
                    foreach (var pose in poses)
                    {
                        Pose(pose.transform, pose.horizontalFov);
                        lod.ForceLOD(pose.forcedLod);
                        lighting.SetCondition(pose.condition);
                        tree.SetSurfaceWetness(pose.condition == TreeLabCondition.WetSurfaces ? 1 : 0, immediate: true);
                        tree.SetSeason(pose.transform.name.Contains("stress", StringComparison.Ordinal)
                            ? BanyanSeason.DrySeasonStress : BanyanSeason.Mature);
                        for (int i = 0; i < 14; i++)
                        {
                            RenderPipeline.SubmitRenderRequest(view, request);
                            yield return null;
                        }
                        Capture(target, directory, pose.transform.name);
                    }
                    tree.SetSeason(BanyanSeason.Mature);
                    lighting.SetCondition(TreeLabCondition.Daylight);
                    tree.SetSurfaceWetness(0f, immediate: true);
                    lod.ForceLOD(0);
                    yield return ProbeWind(directory);
                    lod.ForceLOD(-1);
                    yield return InspectLods(directory, request);
                }
                if (!args.Contains("-evoria-banyan-captures-only"))
                    yield return Measure(directory, request);
            }
            finally
            {
                view.targetTexture = null;
                target.Release();
                Destroy(target);
            }
            Debug.Log($"Banyan laboratory completed: {directory}");
            Application.Quit(physics ? 0 : 2);
        }

        private void Pose(Transform marker, float horizontalFov)
        {
            view.transform.SetPositionAndRotation(marker.position, marker.rotation);
            view.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, (float)Width / Height);
        }

        private static void Capture(RenderTexture target, string directory, string name)
        {
            var image = new Texture2D(target.width, target.height, TextureFormat.RGB24, false);
            RenderTexture previous = RenderTexture.active;
            try
            {
                RenderTexture.active = target;
                image.ReadPixels(new Rect(0, 0, target.width, target.height), 0, 0);
                File.WriteAllBytes(Path.Combine(directory, name + ".png"), image.EncodeToPNG());
            }
            finally
            {
                RenderTexture.active = previous;
                Destroy(image);
            }
            Debug.Log($"Banyan laboratory captured {name}.");
        }

        private bool CheckCollisions(string directory)
        {
            Physics.SyncTransforms();
            MeshCollider[] shells = tree.GetComponentsInChildren<MeshCollider>();
            Vector3 center = tree.transform.position;
            var report = new StringBuilder();
            bool all = true;
            foreach (var piece in shells)
            {
                Bounds bounds = piece.bounds;
                Vector3 position = bounds.center;
                bool horizontal = piece.name.Equals("COL_Trunk", StringComparison.Ordinal) || piece.name.StartsWith("COL_Prop_", StringComparison.Ordinal);
                Vector3 direction = horizontal ? Vector3.forward : Vector3.down;
                if (horizontal)
                    position.y = 1.65f + center.y;
                bool hit = false;
                RaycastHit result = default;
                for (int i = -4; i <= 4 && !hit; i++)
                {
                    Vector3 start = position - direction * 3f + Vector3.right * (i * .085f);
                    hit = piece.Raycast(new Ray(start, direction), out result, 5f);
                }
                all &= hit;
                report.AppendLine(FormattableString.Invariant($"{piece.name} {(hit ? "hit" : "MISS")} at {result.point:F3}"));
            }
            foreach (Transform anchor in tree.GetComponentsInChildren<Transform>())
            {
                if (!anchor.name.StartsWith("Anchor_Prop_", StringComparison.Ordinal) || !anchor.name.EndsWith("_Buried", StringComparison.Ordinal))
                    continue;
                bool found = soil.Raycast(new Ray(anchor.position + Vector3.up * 3, Vector3.down), out RaycastHit hit, 4f);
                float burial = hit.point.y - anchor.position.y;
                all &= found && burial > .30f;
                report.AppendLine(FormattableString.Invariant($"{anchor.name} burial {burial:F3} m"));
            }
            bool passage = false;
            for (float x = -3.6f; x < -1.65f && !passage; x += .08f)
            {
                var start = center + new Vector3(x, .61f, -12f);
                var end = start + Vector3.up * .95f;
                passage = !Physics.CheckCapsule(start, end, .29f) &&
                          !Physics.CapsuleCast(start, end, .29f, Vector3.forward, 24f, ~0, QueryTriggerInteraction.Ignore);
                if (passage)
                    report.AppendLine(FormattableString.Invariant($"24 m traversal clear, local X={x:F2}, capsule radius .29 m."));
            }
            if (!passage)
                report.AppendLine("24 m traversal blocked.");
            File.WriteAllText(Path.Combine(directory, "Collisions.txt"), report.ToString());
            return all && passage;
        }

        private IEnumerator ProbeWind(string directory)
        {
            var parts = tree.GetComponentsInChildren<SkinnedMeshRenderer>().Where(renderer => renderer.name is
                "Banyan_FusedWood_LOD0" or "Banyan_Aerial_LOD0" or "Banyan_Blade_Detail_LOD0").ToArray();
            var mesh = new Mesh();
            Vector3[][] rest = parts.Select(part => {
                part.BakeMesh(mesh);
                return mesh.vertices;
            }).ToArray();
            using var csv = new StreamWriter(Path.Combine(directory, "Wind.csv"));
            csv.WriteLine("meters_per_second,mesh,maximum_m,locked_base_maximum_m");
            foreach (float speed in new[] { 4f, 15f, 0f })
            {
                tree.SetWind(new Vector3(.866f, 0, .5f) * speed);
                yield return new WaitForSecondsRealtime(1f);
                for (int p = 0; p < parts.Length; p++)
                {
                    SkinnedMeshRenderer part = parts[p];
                    part.BakeMesh(mesh);
                    var deformed = mesh.vertices;
                    float maximum = 0, fixedBase = 0;
                    for (int i = 0; i < deformed.Length; i++)
                    {
                        float change = Vector3.Distance(rest[p][i], deformed[i]);
                        maximum = Mathf.Max(maximum, change);
                        if (part.transform.TransformPoint(rest[p][i]).y < 1.0f && part.name.Contains("FusedWood", StringComparison.Ordinal))
                            fixedBase = Mathf.Max(fixedBase, change);
                    }
                    csv.WriteLine(FormattableString.Invariant($"{speed:F1},{part.name},{maximum:F6},{fixedBase:F6}"));
                }
            }
            Destroy(mesh);
        }

        private IEnumerator InspectLods(string directory, RenderPipeline.StandardRequest request)
        {
            Vector3 center = tree.transform.position;
            Vector3 direction = Vector3.ProjectOnPlane(field.position - center, Vector3.up).normalized;
            view.fieldOfView = Camera.HorizontalToVerticalFieldOfView(62f, (float)Width / Height);
            using var counter = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var csv = new StreamWriter(Path.Combine(directory, "LodPath.csv"));
            csv.WriteLine("frame,distance_m,triangle_counter,relative_size_approximation,lod_bias");
            for (int frame = 0; frame <= 128; frame++)
            {
                float distance = Mathf.Lerp(15, 340, Mathf.PingPong(frame / 64f, 1f));
                Vector3 eye = center + direction * distance + Vector3.up * 1.70f;
                Vector3 target = center + Vector3.up * 10.1f;
                view.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(target - eye));
                RenderPipeline.SubmitRenderRequest(view, request);
                yield return null;
                float relative = tree.GetComponent<LODGroup>().size * .5f /
                    (Mathf.Tan(view.fieldOfView * .5f * Mathf.Deg2Rad) * Vector3.Distance(eye, target));
                csv.WriteLine(FormattableString.Invariant($"{frame},{distance:F2},{Counter(counter)},{relative:F4},{QualitySettings.lodBias:F2}"));
                if (frame % 16 == 0)
                    Capture(request.destination, directory, $"path-{frame:000}");
            }
        }

        private IEnumerator Measure(string directory, RenderPipeline.StandardRequest request)
        {
            Pose(field, 72f);
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var passes = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            var timings = new FrameTiming[1];
            var timer = new Stopwatch();
            var copies = new List<BanyanEnvironment>();
            using var csv = new StreamWriter(Path.Combine(directory, "FrameSamples.csv"));
            csv.WriteLine("instances,mode,frame,render_complete_ms,submit_ms,cpu_main_ms,cpu_render_ms,gpu_ms,draws,setpass,triangles,allocated_bytes,texture_bytes");
            foreach (var (count, mode) in new[] { (0, "normal"), (1, "normal"), (10, "normal"), (50, "normal"), (100, "normal"),
                         (100, "shadows-off"), (100, "foliage-off") })
            {
                tree.gameObject.SetActive(count > 0);
                while (copies.Count < count - 1)
                {
                    int index = copies.Count + 1;
                    int column = (index + 5) % 11 - 5;
                    int row = (index + 5) / 11;
                    Vector3 offset = new(column * 37f, 0, row * 37f);
                    var copy = Instantiate(tree, tree.transform.position + offset, Quaternion.Euler(0, index * 137.5078f, 0));
                    foreach (var collider in copy.GetComponentsInChildren<Collider>())
                        collider.enabled = false;
                    copies.Add(copy);
                }
                lighting.SetDirectionalShadows(mode != "shadows-off");
                if (mode == "foliage-off")
                    foreach (var individual in copies.Prepend(tree))
                        foreach (var surface in individual.GetComponentsInChildren<Renderer>().Where(IsCanopy))
                            surface.forceRenderingOff = true;
                for (int i = 0; i < Warmup; i++)
                {
                    RenderPipeline.SubmitRenderRequest(view, request);
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                }
                long allocated = Profiler.GetTotalAllocatedMemoryLong();
                ulong textures = Texture.currentTextureMemory;
                for (int frame = 0; frame < Samples; frame++)
                {
                    timer.Restart();
                    RenderPipeline.SubmitRenderRequest(view, request);
                    double submitted = timer.Elapsed.TotalMilliseconds;
                    var readback = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                    readback.WaitForCompletion();
                    if (readback.hasError)
                        throw new InvalidOperationException("Banyan render timing readback failed.");
                    double completed = timer.Elapsed.TotalMilliseconds;
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    FrameTiming timing = FrameTimingManager.GetLatestTimings(1, timings) > 0 ? timings[0] : default;
                    csv.WriteLine(FormattableString.Invariant($"{count},{mode},{frame},{completed:F4},{submitted:F4},{timing.cpuMainThreadFrameTime:F4},{timing.cpuRenderThreadFrameTime:F4},{timing.gpuFrameTime:F4},{Counter(draws)},{Counter(passes)},{Counter(triangles)},{allocated},{textures}"));
                }
                csv.Flush();
                Debug.Log($"Banyan laboratory measured {count} instances, {mode}.");
            }
        }

        private static long Counter(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;
    }
}
