using System;
using System.Collections;
using System.IO;
using System.Linq;
using Stopwatch = System.Diagnostics.Stopwatch;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace Evoria.Geology
{
    public sealed class Geo081LaboratoryRun : MonoBehaviour
    {
        private const float GameplayVerticalFov = 58.7155f;
        private const float LowWater = .010f;
        private const float HighWater = .030f;
        private const int Warmup = 75;
        private const int Samples = 150;
        private readonly RenderPipeline.StandardRequest request = new();

        public Camera inspectionCamera;
        public GameObject baseBank;
        public GameObject rareClasts;
        public GameObject hero;
        public GameObject heroSupport;
        public Light key;
        public WaterSurface water;
        public GameObject[] variants;
        public Material dry;
        public Material wet;

        private IEnumerator Start()
        {
            string[] arguments = System.Environment.GetCommandLineArgs();
            if (!arguments.Contains("-geo081-run"))
                yield break;
            int outputIndex = Array.IndexOf(arguments, "-geo081-output");
            if (outputIndex < 0 || outputIndex + 1 >= arguments.Length)
                throw new ArgumentException("Supply -geo081-output followed by a folder.");
            string output = arguments[outputIndex + 1];
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            QualitySettings.lodBias = 1;
            inspectionCamera.enabled = false;

            using var log = new StreamWriter(Path.Combine(output, "LaboratoryRun.txt")) { AutoFlush = true };
            log.WriteLine($"{Application.unityVersion} | {Application.platform} | {SystemInfo.graphicsDeviceType}");
            log.WriteLine($"{SystemInfo.graphicsDeviceName} | {SystemInfo.processorType} | {SystemInfo.systemMemorySize} MiB");
            log.WriteLine($"HDRP {GraphicsSettings.currentRenderPipeline.name} | quality {QualitySettings.names[QualitySettings.GetQualityLevel()]}");
            var pipeline = (HDRenderPipelineAsset) GraphicsSettings.currentRenderPipeline;
            log.WriteLine($"Water supported {pipeline.currentPlatformRenderPipelineSettings.supportWater}");

            RenderTexture view = Target(1920, 1080);
            yield return Frames(95);
            log.WriteLine($"SRP Batcher {GraphicsSettings.useScriptableRenderPipelineBatching} | color {QualitySettings.activeColorSpace}");
            yield return Evidence(output, view, log);
            yield return LodWalk(output, view);
            Release(view);

            RenderTexture benchmark = Target(2560, 1440);
            log.WriteLine($"Benchmark target {benchmark.width}x{benchmark.height}, camera scaled {inspectionCamera.scaledPixelWidth}x{inspectionCamera.scaledPixelHeight}");
            yield return Benchmark(output);
            Release(benchmark);
            log.WriteLine("Completed captures, LOD walk and benchmark.");
            Debug.Log("GEO-081 laboratory completed.");
            Application.Quit(0);
        }

        private RenderTexture Target(int width, int height)
        {
            var target = new RenderTexture(width, height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            inspectionCamera.targetTexture = target;
            return target;
        }

        private void Release(RenderTexture target)
        {
            inspectionCamera.targetTexture = null;
            target.Release();
            Destroy(target);
        }

        private IEnumerator Evidence(string folder, RenderTexture target, StreamWriter log)
        {
            Quaternion keyOriginal = key.transform.rotation;
            float intensity = key.intensity;
            Pose(new Vector3(.045f, .059f, -.343f), new Vector3(.021f,.005f,0), 57);
            key.transform.rotation = Quaternion.Euler(20,-42,0);
            key.intensity = 16500;
            yield return Capture(folder, "RG13_Supported_Raking", target, 22);
            key.transform.rotation = keyOriginal;
            key.intensity = intensity;
            Pose(new Vector3(.061f, .403f, -.501f), new Vector3(.017f,.012f,0), 54);
            yield return Capture(folder, "RG13_Bank_Above", target, 18);

            yield return Capture(folder, "RG24_Bed_Air", target, 15);
            water.transform.position = new Vector3(0, HighWater, -.04f);
            water.gameObject.SetActive(true);
            yield return Capture(folder, "RG24_Bed_Water", target, 45);
            Pose(new Vector3(.16f, .131f, -.543f), new Vector3(.01f,.009f,0), 52);
            yield return Capture(folder, "RG24_Water_Bank_Angle", target, 24);
            water.gameObject.SetActive(false);

            baseBank.SetActive(false);
            rareClasts.SetActive(false);
            hero.SetActive(true);
            heroSupport.SetActive(true);
            hero.transform.SetPositionAndRotation(Vector3.zero, Quaternion.Euler(0, 159, 0));
            Pose(new Vector3(.046f,.084f,-.176f), new Vector3(0,.015f,0), 35);
            foreach (bool grazing in new[] { false, true })
            {
                key.transform.rotation = grazing ? Quaternion.Euler(18,-45,0) : keyOriginal;
                key.intensity = grazing ? 15400 : intensity;
                foreach (var state in new[] { (dry, "Dry"), (wet, "Wet") })
                {
                    AssignHero(state.Item1);
                    yield return Capture(folder, $"Player_{(grazing ? "Raking" : "Diffuse")}_{state.Item2}", target, 18);
                }
            }

            key.transform.rotation = keyOriginal;
            key.intensity = intensity;
            Pose(new Vector3(.032f,.070f,-.163f), new Vector3(0,.018f,0), 35);
            AssignHero(wet);
            water.gameObject.SetActive(true);
            foreach (var state in new[] { (LowWater, "Low_10mm"), (HighWater, "High_30mm"), (LowWater, "Return_10mm") })
            {
                water.transform.position = new Vector3(0, state.Item1, -.04f);
                yield return Capture(folder, "RG25_" + state.Item2, target, 25);
            }
            water.gameObject.SetActive(false);
            var residual = new Material(dry) { name = "GEO-081 laboratory residual wetness" };
            float tint = Mathf.LinearToGammaSpace(1 - .236f * .55f);
            residual.SetColor("_BaseColor", new Color(tint,tint,tint,1));
            residual.SetFloat("_SmoothnessRemapMin", .22f * .55f);
            AssignHero(residual);
            yield return Capture(folder, "RG25_Exposed_Residual", target, 18);
            AssignHero(dry);
            Destroy(residual);

            log.WriteLine("RG-24: water level +30 mm, match bank exposure and camera between air and water.");
            log.WriteLine("RG-25: +10 / +30 / +10 mm in Unity Y; final exposure, injected residual wetness 0.55.");
            log.WriteLine("Native HDRP pool, refraction max 0.20 m, absorption distance 13 m, caustics off.");
        }

        private IEnumerator LodWalk(string folder, RenderTexture target)
        {
            var group = hero.GetComponent<LODGroup>();
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var stream = new StreamWriter(Path.Combine(folder, "LodWalk.csv"));
            stream.WriteLine("angle_deg,pass,distance_m,group_pixels,nominal_4p2mm_vein_pixels,estimated_lod,triangles_drawn");
            var center = new Vector3(0,.015f,0);
            foreach (float yaw in new[] { -30f, 64f, 148f })
            {
                Quaternion turn = Quaternion.Euler(0,yaw,0);
                Vector3 ray = turn * new Vector3(0,.25f,-1).normalized;
                for (int step = 0; step <= 84; step++)
                {
                    float progress = Mathf.PingPong(step / 42f, 1);
                    float distance = Mathf.Exp(Mathf.Lerp(Mathf.Log(.22f), Mathf.Log(23f), progress));
                    Pose(center + ray * distance, center, GameplayVerticalFov);
                    yield return Frames(2);
                    float f = .5f * inspectionCamera.scaledPixelHeight * Mathf.Abs(inspectionCamera.projectionMatrix.m11);
                    float pixels = f * group.size / distance;
                    float ratio = pixels / inspectionCamera.scaledPixelHeight;
                    int level = ratio >= .075f ? 0 : ratio >= .028f ? 1 : ratio >= .004f ? 2 : -1;
                    stream.WriteLine(FormattableString.Invariant(
                        $"{yaw},{(step <= 42 ? "out" : "in")},{distance:F4},{pixels:F3},{f*.0042f/distance:F3},{level},{Counter(triangles)}"));
                    if (yaw == -30f && (step == 0 || step == 19 || step == 31 || step == 42))
                        Save(target, folder, $"RG35_Walk_{step:00}");
                }
            }

            var position = center + new Vector3(.05f,.24f,-1).normalized * 2.15f;
            Pose(position, center, GameplayVerticalFov);
            for (int lod = 0; lod < 3; lod++)
            {
                group.ForceLOD(lod);
                yield return Capture(folder, $"RG35_Mip_LOD{lod}", target, 9);
            }
            group.ForceLOD(-1);
            hero.SetActive(false);
            heroSupport.SetActive(false);
            baseBank.SetActive(true);
        }

        private IEnumerator Benchmark(string folder)
        {
            var test = new GameObject("GEO-081 benchmark population");
            var population = new GameObject[100];
            for (int i = 0; i < population.Length; i++)
            {
                var point = new Vector3((i % 10 - 4.5f) * .54f, -.019f, (i / 10 + 1) * .49f);
                Quaternion rotation = Quaternion.Euler(0, i * 137.507f, 0);
                population[i] = Instantiate(variants[i % variants.Length], point, rotation, test.transform);
                population[i].SetActive(false);
            }
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var setPass = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var results = new StreamWriter(Path.Combine(folder, "FrameSamples.csv"));
            results.WriteLine("count,repeat,frame,z_m,frame_ms,submit_ms,complete_ms,main_ms,render_ms,gpu_ms,draws,setpass,triangles,texture_bytes,mesh_bytes");
            var sample = new FrameTiming[1];
            var timer = new Stopwatch();
            bool canReadback = SystemInfo.supportsAsyncGPUReadback;

            for (int pass = 0; pass < 3; pass++)
            {
                int[] counts = { 0, 10, 100 };
                for (int run = 0; run < counts.Length; run++)
                {
                    int count = counts[(pass + run) % counts.Length];
                    for (int i = 0; i < population.Length; i++)
                        population[i].SetActive(i < count);
                    var memory = EstimateResidents(population.Take(count));
                    for (int i = 0; i < Warmup + Samples; i++)
                    {
                        float travel = Mathf.PingPong(2f * (i % Samples) / (Samples - 1), 1f);
                        float z = Mathf.Lerp(-.8f,-9f,travel);
                        Pose(new Vector3(-.25f + travel * .97f,1.65f,z), new Vector3(.07f,.005f,1.26f), GameplayVerticalFov);
                        timer.Restart();
                        Render();
                        double submit = timer.Elapsed.TotalMilliseconds;
                        double complete = -1;
                        if (canReadback)
                        {
                            var fence = AsyncGPUReadback.Request(inspectionCamera.targetTexture, 0, 0, 1, 0, 1, 0, 1);
                            fence.WaitForCompletion();
                            if (!fence.hasError)
                                complete = timer.Elapsed.TotalMilliseconds;
                        }
                        FrameTimingManager.CaptureFrameTimings();
                        yield return null;
                        if (i < Warmup)
                            continue;
                        FrameTiming timing = FrameTimingManager.GetLatestTimings(1, sample) > 0 ? sample[0] : default;
                        results.WriteLine(FormattableString.Invariant(
                            $"{count},{pass+1},{i-Warmup},{z:F4},{Time.unscaledDeltaTime*1000:F4},{submit:F4},{complete:F4},{timing.cpuMainThreadFrameTime:F4},{timing.cpuRenderThreadFrameTime:F4},{timing.gpuFrameTime:F4},{Counter(draws)},{Counter(setPass)},{Counter(triangles)},{memory.textures},{memory.meshes}"));
                    }
                    results.Flush();
                    Debug.Log($"GEO-081 measured {count} clasts, repeat {pass+1}.");
                }
            }
            Destroy(test);
        }

        private static (long textures, long meshes) EstimateResidents(System.Collections.Generic.IEnumerable<GameObject> fixtures)
        {
            var filters = fixtures.SelectMany(p => p.GetComponentsInChildren<MeshFilter>()).ToArray();
            long meshes = filters.Select(f => f.sharedMesh).Distinct().Sum(mesh => Profiler.GetRuntimeMemorySizeLong(mesh));
            long textures = filters.Select(f => f.GetComponent<MeshRenderer>().sharedMaterial).Distinct()
                .SelectMany(mat => mat.GetTexturePropertyNames().Select(mat.GetTexture))
                .Where(tex => tex).Distinct().Sum(tex => Profiler.GetRuntimeMemorySizeLong(tex));
            return (textures, meshes);
        }

        private void AssignHero(Material material)
        {
            foreach (var renderer in hero.GetComponentsInChildren<MeshRenderer>())
                renderer.sharedMaterial = material;
        }

        private void Pose(Vector3 position, Vector3 target, float verticalFov)
        {
            inspectionCamera.transform.SetPositionAndRotation(position, Quaternion.LookRotation(target-position));
            inspectionCamera.fieldOfView = verticalFov;
        }

        private void Render()
        {
            request.destination = inspectionCamera.targetTexture;
            RenderPipeline.SubmitRenderRequest(inspectionCamera, request);
        }

        private IEnumerator Frames(int count)
        {
            for (int i = 0; i < count; i++)
            {
                Render();
                yield return null;
            }
        }

        private IEnumerator Capture(string folder, string id, RenderTexture target, int warm)
        {
            yield return Frames(warm);
            Save(target, folder, id);
        }

        private static long Counter(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;

        private static void Save(RenderTexture target, string folder, string id)
        {
            var previous = RenderTexture.active;
            RenderTexture.active = target;
            var image = new Texture2D(target.width, target.height, TextureFormat.RGB24, false, false);
            image.ReadPixels(new Rect(0,0,target.width,target.height),0,0,false);
            File.WriteAllBytes(Path.Combine(folder, id + ".png"), image.EncodeToPNG());
            Destroy(image);
            RenderTexture.active = previous;
        }
    }
}
