using System;
using System.Collections;
using System.IO;
using Stopwatch = System.Diagnostics.Stopwatch;
using System.Linq;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace Evoria.Geology
{
    public sealed class Geo077LaboratoryRun : MonoBehaviour
    {
        private const int Warmup = 90;
        private const int Samples = 180;
        private const int Repeats = 3;
        private const float GameplayVerticalFov = 58.7155f;
        private readonly RenderPipeline.StandardRequest renderRequest = new();

        public Camera inspectionCamera;
        public GameObject patch;
        public GameObject baselineMatrix;
        public GameObject scaleRig;
        public GameObject hero;
        public GameObject heroSupport;
        public Material dry;
        public Material wet;
        public Light key;
        public WaterSurface water;

        private IEnumerator Start()
        {
            string[] args = System.Environment.GetCommandLineArgs();
            if (!args.Contains("-geo077-run"))
                yield break;
            int outputIndex = Array.IndexOf(args, "-geo077-output");
            if (outputIndex < 0 || outputIndex + 1 >= args.Length)
                throw new ArgumentException("Supply -geo077-output followed by an output directory.");

            string output = args[outputIndex + 1];
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            QualitySettings.lodBias = 1f;
            using var trace = new StreamWriter(Path.Combine(output, "LaboratoryRun.txt"));
            trace.WriteLine($"{Application.unityVersion} | {Application.platform} | {SystemInfo.graphicsDeviceType}");
            trace.WriteLine($"{SystemInfo.graphicsDeviceName} | {SystemInfo.processorType} | {SystemInfo.systemMemorySize} MiB");
            trace.WriteLine($"HDRP {GraphicsSettings.currentRenderPipeline.name} | quality {QualitySettings.names[QualitySettings.GetQualityLevel()]}");
            trace.WriteLine($"Water supported {((HDRenderPipelineAsset)GraphicsSettings.currentRenderPipeline).currentPlatformRenderPipelineSettings.supportWater}");

            var capture = new RenderTexture(1920, 1080, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            capture.Create();
            inspectionCamera.enabled = false;
            inspectionCamera.targetTexture = capture;
            yield return Frames(105);
            trace.WriteLine($"SRP Batcher {GraphicsSettings.useScriptableRenderPipelineBatching} | color {QualitySettings.activeColorSpace}");
            yield return CaptureEvidence(output, capture, trace);
            inspectionCamera.targetTexture = null;
            capture.Release();
            Destroy(capture);

            var bench = new RenderTexture(2560, 1440, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            bench.Create();
            inspectionCamera.targetTexture = bench;
            trace.WriteLine($"GPU Recorder supported {SystemInfo.supportsGpuRecorder}");
            trace.WriteLine($"Benchmark target {bench.width}×{bench.height}, camera scaled {inspectionCamera.scaledPixelWidth}×{inspectionCamera.scaledPixelHeight}");
            trace.Flush();
            yield return Benchmark(output, bench);
            inspectionCamera.targetTexture = null;
            bench.Release();
            Destroy(bench);
            trace.WriteLine("Completed captures and benchmark.");
            trace.Flush();
            Debug.Log("GEO-077 laboratory completed.");
            Application.Quit(0);
        }

        private IEnumerator CaptureEvidence(string output, RenderTexture texture, StreamWriter trace)
        {
            var mesh = hero.GetComponent<MeshRenderer>();
            var day = key.transform.rotation;
            float dayLux = key.intensity;
            scaleRig.SetActive(false);
            patch.SetActive(false);
            baselineMatrix.SetActive(false);

            heroSupport.SetActive(true);
            hero.SetActive(true);
            Pose(new Vector3(.048f, .037f, -.078f), new Vector3(0, .0075f, 0), 40);
            foreach (bool raking in new[] { false, true })
            {
                key.transform.rotation = raking ? Quaternion.Euler(12, -43, 0) : day;
                key.intensity = raking ? 12800 : dayLux;
                foreach (bool moisture in new[] { false, true })
                {
                    mesh.sharedMaterial = moisture ? wet : dry;
                    yield return Frames(20);
                    Shot(texture, output, $"RG08_{(raking ? "Raking" : "Diffuse")}_{(moisture ? "Wet" : "Dry")}");
                }
            }

            mesh.sharedMaterial = dry;
            key.transform.rotation = day;
            key.intensity = dayLux;
            scaleRig.SetActive(true);
            Pose(new Vector3(.11f, .93f, -.49f), new Vector3(.43f, 0, 0), 58);
            yield return Frames(20);
            Shot(texture, output, "RG11_Meter");
            Pose(new Vector3(0, .15f, -.042f), new Vector3(0, 0, -.005f), 29);
            yield return Frames(20);
            Shot(texture, output, "RG11_Macro");

            hero.SetActive(false);
            heroSupport.SetActive(false);
            scaleRig.SetActive(false);
            patch.SetActive(true);
            Pose(new Vector3(.035f, .064f, -.35f), new Vector3(.025f, .006f, .01f), 54);
            key.transform.rotation = Quaternion.Euler(21, -48, 0);
            key.intensity = 16200;
            yield return Frames(25);
            Shot(texture, output, "RG13_Contact");
            key.transform.rotation = day;
            key.intensity = dayLux;

            // Keep the material assignments constant across these three optical states.
            Pose(new Vector3(.07f, .42f, -.52f), new Vector3(0, .005f, 0), 51);
            yield return Frames(25);
            Shot(texture, output, "RG24_Bed");
            water.gameObject.SetActive(true);
            foreach (float height in new[] { .011f, .029f })
            {
                water.transform.position = new Vector3(0, height, -.04f);
                yield return Frames(35);
                Shot(texture, output, $"RG24_Water_{Mathf.RoundToInt(height * 1000):00}mm");
            }
            Pose(new Vector3(.17f, .14f, -.57f), new Vector3(0, .005f, -.025f), 47);
            yield return Frames(27);
            Shot(texture, output, "RG24_Water_BankAngle");
            water.gameObject.SetActive(false);

            using var lodTrace = new StreamWriter(Path.Combine(output, "LodWalk.csv"));
            lodTrace.WriteLine("height_px,position_z_m,distance_to_center_m,b_pixels_bound,selected_lod");
            var selector = patch.GetComponent<Geo077PatchLod>();
            var probe = new RenderTexture(1280, 720, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            probe.Create();
            foreach (var target in new[] { texture, probe })
            {
                inspectionCamera.targetTexture = target;
                int previous = -1;
                for (int i = 0; i <= 88; ++i)
                {
                    float z = Mathf.Lerp(-1f, -9.0f, i / 88f);
                    Pose(new Vector3(.38f, 1.65f, z), Vector3.zero, GameplayVerticalFov);
                    yield return Frames(2);
                    float pixels = selector.ProjectedIntermediatePixels(inspectionCamera);
                    lodTrace.WriteLine(FormattableString.Invariant(
                        $"{inspectionCamera.scaledPixelHeight},{z:F4},{inspectionCamera.transform.position.magnitude:F4},{pixels:F4},{selector.CurrentLod}"));
                    if (selector.CurrentLod == 1 && previous == 0 && target == texture)
                        Shot(texture, output, "LOD_Relief_FirstFrame");
                    if (selector.CurrentLod == 0 && pixels < 6.18f && target == texture)
                        Shot(texture, output, "LOD_Geometry_LastFrame");
                    previous = selector.CurrentLod;
                }
            }
            inspectionCamera.targetTexture = texture;
            probe.Release();
            Destroy(probe);
            trace.WriteLine("RG-08 fixed camera and exposure, dry/wet × two light directions.");
            trace.WriteLine("RG-24 fixed plunging pose, water heights +11 mm and +29 mm laboratory datum.");
        }

        private IEnumerator Benchmark(string output, RenderTexture target)
        {
            var patches = new GameObject[7];
            var matrices = new GameObject[7];
            for (int i = 0; i < patches.Length; i++)
            {
                var point = i == 0 ? Vector3.zero : new Vector3((i % 3 - 1) * .79f, 0, (i / 3 + 1) * .7f);
                patches[i] = i == 0 ? patch : Instantiate(patch, point, Quaternion.identity);
                matrices[i] = i == 0 ? baselineMatrix : Instantiate(baselineMatrix, point, Quaternion.identity);
            }
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var sets = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var stream = new StreamWriter(Path.Combine(output, "FrameSamples.csv"));
            stream.WriteLine("patches,clasts,repeat,frame,z_m,active_lod0,active_lod1,complete_ms,submit_ms,frame_ms,main_ms,render_ms,gpu_ms,hdrp_camera_gpu_ms,draws,setpass,triangles,texture_bytes,mesh_bytes,allocated_bytes");
            var timing = new FrameTiming[1];
            var timer = new Stopwatch();
            var cameraTiming = Recorder.Get("HDRenderPipelineRenderCamera");
            bool cameraGpuAvailable = SystemInfo.supportsGpuRecorder && cameraTiming.isValid;
            if (cameraGpuAvailable)
                cameraTiming.enabled = true;
            bool canReadback = SystemInfo.supportsAsyncGPUReadback;
            var selectors = patches.Select(obj => obj.GetComponent<Geo077PatchLod>()).ToArray();
            for (int repeat = 1; repeat <= Repeats; repeat++)
            foreach (int count in new[] { 0, 1, 7 })
            {
                for (int i = 0; i < patches.Length; i++)
                {
                    patches[i].SetActive(i < count);
                    matrices[i].SetActive(i >= count);
                }
                (long meshBytes, long textureBytes) = ResidentAssets(patches.Concat(matrices));
                for (int frame = 0; frame < Warmup + Samples; frame++)
                {
                    float travel = Mathf.PingPong(2f * (frame % Samples) / (Samples - 1), 1f);
                    float z = Mathf.Lerp(-.68f, -8.5f, travel);
                    Pose(new Vector3(-.24f + .8f * travel, 1.65f, z), new Vector3(.08f, 0, .30f), GameplayVerticalFov);
                    timer.Restart();
                    Render();
                    double submitted = timer.Elapsed.TotalMilliseconds;
                    double completed = -1;
                    if (canReadback)
                    {
                        var fence = AsyncGPUReadback.Request(target, 0, 0, 1, 0, 1, 0, 1);
                        fence.WaitForCompletion();
                        if (!fence.hasError)
                            completed = timer.Elapsed.TotalMilliseconds;
                    }
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    if (frame < Warmup)
                        continue;
                    FrameTiming latest = FrameTimingManager.GetLatestTimings(1, timing) > 0 ? timing[0] : default;
                    double cameraGpu = cameraGpuAvailable ? cameraTiming.gpuElapsedNanoseconds / 1000000.0 : -1;
                    int near = 0;
                    for (int i = 0; i < count; i++)
                        near += selectors[i].CurrentLod == 0 ? 1 : 0;
                    stream.WriteLine(FormattableString.Invariant(
                        $"{count},{count * 144},{repeat},{frame - Warmup},{z:F4},{near},{count - near},{completed:F4},{submitted:F4},{Time.unscaledDeltaTime * 1000:F4},{latest.cpuMainThreadFrameTime:F4},{latest.cpuRenderThreadFrameTime:F4},{latest.gpuFrameTime:F4},{cameraGpu:F4},{Read(draws)},{Read(sets)},{Read(triangles)},{textureBytes},{meshBytes},{Profiler.GetTotalAllocatedMemoryLong()}"));
                }
                stream.Flush();
                Debug.Log($"GEO-077 measured {count} patches, repeat {repeat}.");
            }
            if (cameraGpuAvailable)
                cameraTiming.enabled = false;
        }

        private static (long, long) ResidentAssets(System.Collections.Generic.IEnumerable<GameObject> fixtures)
        {
            var renderers = fixtures.Where(x => x.activeSelf).SelectMany(x => x.GetComponentsInChildren<MeshRenderer>()).ToArray();
            long meshes = renderers.Select(x => x.GetComponent<MeshFilter>().sharedMesh).Distinct()
                .Sum(x => Profiler.GetRuntimeMemorySizeLong(x));
            long textures = renderers.Select(x => x.sharedMaterial).Distinct()
                .SelectMany(x => x.GetTexturePropertyNames().Select(x.GetTexture)).Where(x => x != null).Distinct()
                .Sum(x => Profiler.GetRuntimeMemorySizeLong(x));
            return (meshes, textures);
        }

        private void Pose(Vector3 position, Vector3 target, float verticalFov)
        {
            inspectionCamera.transform.SetPositionAndRotation(position, Quaternion.LookRotation(target - position));
            inspectionCamera.fieldOfView = verticalFov;
        }

        private static long Read(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;
        private void Render()
        {
            renderRequest.destination = inspectionCamera.targetTexture;
            RenderPipeline.SubmitRenderRequest(inspectionCamera, renderRequest);
        }

        private IEnumerator Frames(int count)
        {
            for (int i = 0; i < count; i++)
            {
                Render();
                yield return null;
            }
        }

        private static void Shot(RenderTexture source, string folder, string id)
        {
            var previous = RenderTexture.active;
            RenderTexture.active = source;
            var image = new Texture2D(source.width, source.height, TextureFormat.RGB24, false, false);
            image.ReadPixels(new Rect(0, 0, source.width, source.height), 0, 0, false);
            File.WriteAllBytes(Path.Combine(folder, id + ".png"), image.EncodeToPNG());
            Destroy(image);
            RenderTexture.active = previous;
        }
    }
}
