using System;
using System.Collections;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace Evoria.Waterways.Wat057
{
    [DisallowMultipleComponent]
    public sealed class Wat057Trial : MonoBehaviour
    {
        public Wat057Controller main;
        public Wat057Controller[] farPair;
        public GameObject forest, terrain, weather, keyLight, fillLight;
        public Camera cameraUnderTest;
        public VolumeSkySwitch atmosphere;
        static readonly CultureInfo Us = CultureInfo.InvariantCulture;
        static readonly FrameTiming[] LastFrame = new FrameTiming[1];
        string destination;
        StreamWriter metrics;
        bool smoke;
        RenderTexture target;
        RenderPipeline.StandardRequest request;
        int renderedFrames;
        UnityEngine.Profiling.Recorder cameraTimer;
        CommandBuffer timestamps;
        IntPtr timestampEvent;
        int nextSample;

        [DllImport("Wat057Timestamps")] static extern IntPtr Wat057GetEvent();
        [DllImport("Wat057Timestamps")] static extern double Wat057ReadMs(int sample);

        IEnumerator Start()
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int flag = Array.IndexOf(args, "-wat057Evidence");
            if (flag < 0 || flag + 1 == args.Length)
                yield break;
            smoke = Array.IndexOf(args, "-wat057Smoke") >= 0;
            destination = args[flag + 1];
            Directory.CreateDirectory(destination);
            Screen.SetResolution(1920, 1080, FullScreenMode.Windowed);
            QualitySettings.vSyncCount = 0;
            Application.targetFrameRate = -1;
            target = new RenderTexture(1920,1080,24,RenderTextureFormat.ARGB32)
                       {name = "WAT-057 · mesure hors écran"};
            target.Create();
            request = new RenderPipeline.StandardRequest {destination = target};
            cameraUnderTest.enabled = false;
            main.observer = cameraUnderTest;
            main.ExternallyDriven = true;
            foreach (var copy in farPair)
            {
                copy.observer = cameraUnderTest;
                copy.ExternallyDriven = true;
            }
            RenderPipelineManager.endCameraRendering += CountRender;
            for (int i = 0; i < 10; i++)
                yield return null;
            if (!RenderPipeline.SupportsRenderRequest(cameraUnderTest,request))
                throw new InvalidOperationException("La cible HDRP n'accepte pas la prise hors écran.");
            main.Refresh(cameraUnderTest);
            RenderPipeline.SubmitRenderRequest(cameraUnderTest,request);
            cameraTimer = UnityEngine.Profiling.Recorder.Get("HDRenderPipelineRenderCamera");
            if (cameraTimer.isValid)
                cameraTimer.enabled = true;
            if (SystemInfo.graphicsDeviceType == GraphicsDeviceType.Direct3D12)
            {
                try { timestampEvent = Wat057GetEvent(); }
                catch (DllNotFoundException) { timestampEvent = IntPtr.Zero; }
                catch (EntryPointNotFoundException) { timestampEvent = IntPtr.Zero; }
                if (timestampEvent != IntPtr.Zero)
                    timestamps = new CommandBuffer {name = "WAT-057 D3D12 timestamps"};
            }
            WriteHardware();
            WriteChecks();
            using (metrics = File.CreateText(Path.Combine(destination, "Trames.csv")))
            {
                metrics.WriteLine("suite,camera,configuration,repeat,frame,gpu_frame_ms,gpu_camera_ms,gpu_blocks,cpu_frame_ms,cpu_main_ms,cpu_render_ms,wall_ms,lod,owners,mist_cards,spray_cards,gfx_alloc_b,gpu_d3d12_ms");
                for (int repeat = 1; repeat <= (smoke ? 1 : 2); repeat++)
                {
                    yield return Measure("T61","proche","socle",repeat,false,false,false,false);
                    yield return Measure("T61","proche","opaque",repeat,true,false,false,false);
                    yield return Measure("T61","proche","alpha",repeat,true,true,false,false);
                    yield return Measure("T61","proche","brume",repeat,true,true,true,false);
                    yield return Measure("T61","proche","complet",repeat,true,true,true,true);
                    yield return Measure("T61","loin","socle",repeat,false,false,false,false);
                    yield return Measure("T61","loin","opaque",repeat,true,false,false,false);
                    yield return Measure("T61","loin","alpha_distant",repeat,true,true,false,false);
                    yield return Measure("T61","loin","alpha_force",repeat,true,true,false,false, forceFarAlpha:true);
                    yield return Measure("T61","loin","complet",repeat,true,true,true,true);
                    if (smoke)
                        break;
                    foreach (string view in new[] {"proche","panorama"})
                    {
                        yield return Measure("T62",view,"complet",repeat,true,true,true,true);
                        yield return Measure("T62",view,"sans_eau",repeat,false,true,true,true);
                        yield return Measure("T62",view,"sans_arbres",repeat,true,true,true,true,trees:false);
                        yield return Measure("T62",view,"sans_meteo",repeat,true,true,true,true,cloud:false);
                        yield return Measure("T62",view,"sans_lumiere",repeat,true,true,true,true,lights:false);
                    }
                }
            }
            RenderPipelineManager.endCameraRendering -= CountRender;
            if (cameraTimer.isValid)
                cameraTimer.enabled = false;
            timestamps?.Release();
            Debug.Log($"[WAT057] Prises HDRP hors écran : {renderedFrames}");
            target.Release();
            Destroy(target);
            File.WriteAllText(Path.Combine(destination,"Fin.txt"), DateTime.UtcNow.ToString("O",Us));
            Application.Quit();
        }

        void WriteHardware()
        {
            var sb = new StringBuilder();
            sb.AppendLine("unity=" + Application.unityVersion);
            sb.AppendLine("device=" + SystemInfo.graphicsDeviceName);
            sb.AppendLine("graphicsAPI=" + SystemInfo.graphicsDeviceType);
            sb.AppendLine("driver=" + SystemInfo.graphicsDeviceVersion);
            sb.AppendLine("operatingSystem=" + SystemInfo.operatingSystem);
            sb.AppendLine("processor=" + SystemInfo.processorType);
            sb.AppendLine("graphicsMemoryMiB=" + SystemInfo.graphicsMemorySize);
            sb.AppendLine("width=" + target.width);
            sb.AppendLine("height=" + target.height);
            sb.AppendLine("target=RenderTexture HDRP StandardRequest");
            sb.AppendLine("colorSpace=" + QualitySettings.activeColorSpace);
            sb.AppendLine("quality=" + QualitySettings.names[QualitySettings.GetQualityLevel()]);
            sb.AppendLine("gpuRecorder=" + SystemInfo.supportsGpuRecorder);
            sb.AppendLine("gpuCameraMarker=HDRenderPipelineRenderCamera");
            sb.AppendLine("gpuCameraMarkerValid=" + cameraTimer.isValid);
            sb.AppendLine("nativeD3D12Timestamps=" + (timestamps != null));
            sb.AppendLine("pipeline=" + UnityEngine.Rendering.GraphicsSettings.currentRenderPipeline);
            sb.AppendLine("vSyncCount=" + QualitySettings.vSyncCount);
            sb.AppendLine("targetFrameRate=" + Application.targetFrameRate);
            File.WriteAllText(Path.Combine(destination, "Plateforme.txt"), sb.ToString());
        }

        void WriteChecks()
        {
            terrain.SetActive(true);
            Center(new Vector3(-12, 21, 28), new Vector3(0, 13, 5), 56);
            using (var csv = File.CreateText(Path.Combine(destination, "Synchronisation.csv")))
            {
                csv.WriteLine("seconds,crest_pulse,impact_pulse,crest_q_m3s,impact_q_m3s");
                for (int frame = 0; frame < 8 * 120; frame++)
                {
                    main.SetTime(frame / 120f);
                    csv.WriteLine(FormattableString.Invariant($"{main.timeSeconds:F6},{main.PulseAtLip:F8},{main.PulseAtImpact:F8},{main.CrestDischarge:F6},{main.BasinInflux:F6}"));
                }
            }
            using (var csv = File.CreateText(Path.Combine(destination, "Coupes_LOD.csv")))
            {
                csv.WriteLine("camera_distance_m,level,sheet_owners,mist_cards,spray_cards");
                foreach (float distance in new[] {20f, 33.95f, 34.05f, 43.95f, 44.05f, 85.95f, 86.05f,
                                                    99.95f, 100.05f, 159.95f, 160.05f, 179.95f, 180.05f})
                {
                    float z = main.Profile.lipSpeedMps * Mathf.Sqrt(main.Profile.heightM / main.Profile.gravityMps2);
                    Center(new Vector3(distance, 15, z), new Vector3(0, 15, z), 53);
                    main.SetTime(3.55f);
                    main.Refresh(cameraUnderTest);
                    int count = 0;
                    foreach (var sheet in main.sheet)
                        count += sheet.enabled ? 1 : 0;
                    csv.WriteLine(FormattableString.Invariant($"{distance:F2},{main.CurrentLod},{count},{main.MistCards},{main.SprayCards}"));
                }
            }
            using (var csv = File.CreateText(Path.Combine(destination, "Confinement_brume.csv")))
            {
                csv.WriteLine("view,wind,frames,clipped_cards,outside_frames");
                for (int view = 0; view < 3; view++)
                for (int wind = 0; wind < 2; wind++)
                {
                    Vector3 position = view == 0 ? new Vector3(-9, 3.8f, 15) : view == 1 ?
                        new Vector3(1, 2.2f, 9.5f) : new Vector3(0, 25, 143);
                    Center(position, new Vector3(0, 3, 7), 55);
                    int clipped = 0, outside = 0;
                    main.stressWind = wind == 1;
                    for (int frame = 0; frame < 240; frame++)
                    {
                        main.SetTime(frame / 30f);
                        main.Refresh(cameraUnderTest);
                        clipped += main.ClippedMistCards;
                        if (main.AnyMistVertexOutsideBounds)
                            outside++;
                    }
                    csv.WriteLine($"{view},{wind},240,{clipped},{outside}");
                }
            }
            main.stressWind = false;
        }

        void Center(Vector3 at, Vector3 target, float fov)
        {
            cameraUnderTest.transform.SetPositionAndRotation(at,Quaternion.LookRotation(target - at,Vector3.up));
            cameraUnderTest.fieldOfView = fov;
        }

        IEnumerator Measure(string suite, string view, string variant, int repeat,
                            bool water, bool alpha, bool fog, bool spray, bool trees = true,
                            bool cloud = true, bool lights = true, bool forceFarAlpha = false)
        {
            bool near = view == "proche";
            bool context = suite == "T62";
            if (near)
                Center(new Vector3(-12, 20, 32), new Vector3(0, 13, 5), 57);
            else
                Center(new Vector3(0, 31, 137), new Vector3(0, 17, -4), 51);
            forest.SetActive(context && trees);
            terrain.SetActive(context);
            weather.SetActive(context && cloud);
            keyLight.SetActive(lights);
            fillLight.SetActive(lights);
            atmosphere.SetOutdoor(context);

            Configure(main, water, alpha, fog, spray);
            main.allowFarTransparencyForTest = forceFarAlpha;
            foreach (var copy in farPair)
            {
                copy.gameObject.SetActive(!near);
                if (!near)
                {
                    Configure(copy, water, alpha, fog, spray);
                    copy.allowFarTransparencyForTest = forceFarAlpha;
                }
            }
            int warmup = smoke ? 15 : 78;
            int samples = smoke ? 15 : 180;
            var sampleIds = new int[samples];
            var rows = new List<string>(samples);
            for (int i = 0; i < warmup + samples; i++)
            {
                float t = (i % 240) / 30f;
                main.SetTime(t);
                main.Refresh(cameraUnderTest);
                foreach (var copy in farPair)
                    if (copy.gameObject.activeSelf)
                    {
                        copy.SetTime(t);
                        copy.Refresh(cameraUnderTest);
                    }
                FrameTimingManager.CaptureFrameTimings();
                int sample = nextSample++;
                GpuMark(5701,sample);
                RenderPipeline.SubmitRenderRequest(cameraUnderTest,request);
                GpuMark(5702,sample);
                yield return new WaitForEndOfFrame();
                if (i < warmup)
                    continue;
                uint frames = FrameTimingManager.GetLatestTimings(1,LastFrame);
                FrameTiming timing = frames > 0 ? LastFrame[0] : default;
                int owners = 0, mist = 0, sprays = 0;
                foreach (var sheet in main.sheet)
                    owners += sheet.enabled ? 1 : 0;
                mist += main.MistCards;
                sprays += main.SprayCards;
                foreach (var copy in farPair)
                    if (copy.gameObject.activeSelf)
                    {
                        foreach (var sheet in copy.sheet)
                            owners += sheet.enabled ? 1 : 0;
                        mist += copy.MistCards;
                        sprays += copy.SprayCards;
                    }
                sampleIds[rows.Count] = sample;
                rows.Add(FormattableString.Invariant(
                    $"{suite},{view},{variant},{repeat},{i-warmup},{timing.gpuFrameTime:F5},{cameraTimer.gpuElapsedNanoseconds / 1000000.0:F5},{cameraTimer.gpuSampleBlockCount},{timing.cpuFrameTime:F5},{timing.cpuMainThreadFrameTime:F5},{timing.cpuRenderThreadFrameTime:F5},{Time.unscaledDeltaTime*1000:F5},{main.CurrentLod},{owners},{mist},{sprays},{UnityEngine.Profiling.Profiler.GetAllocatedMemoryForGraphicsDriver()}"));
            }
            if (timestamps != null)
                for (int i = 0; i < 100 && Wat057ReadMs(sampleIds[^1]) < 0; i++)
                    yield return new WaitForEndOfFrame();
            for (int i = 0; i < rows.Count; i++)
            {
                double native = timestamps == null ? -1 : Wat057ReadMs(sampleIds[i]);
                metrics.WriteLine(rows[i] + "," + native.ToString("F5",Us));
            }
            metrics.Flush();
            if (repeat == 1)
            {
                main.SetTime(3.66f);
                main.Refresh(cameraUnderTest);
                foreach (var copy in farPair)
                    if (copy.gameObject.activeSelf)
                    {
                        copy.SetTime(3.66f);
                        copy.Refresh(cameraUnderTest);
                    }
                RenderPipeline.SubmitRenderRequest(cameraUnderTest,request);
                yield return new WaitForEndOfFrame();
                Capture(Path.Combine(destination,$"{suite}_{view}_{variant}.ppm"));
                yield return null;
                yield return new WaitForEndOfFrame();
            }
        }

        void GpuMark(int eventId, int sample)
        {
            if (timestamps == null)
                return;
            timestamps.Clear();
            timestamps.IssuePluginEventAndData(timestampEvent,eventId,new IntPtr(sample));
            Graphics.ExecuteCommandBuffer(timestamps);
        }

        void CountRender(ScriptableRenderContext context, Camera camera)
        {
            if (camera == cameraUnderTest) renderedFrames++;
        }

        void Capture(string path)
        {
            int width = target.width, height = target.height;
            var texture = new Texture2D(width,height,TextureFormat.RGB24,false);
            var previous = RenderTexture.active;
            RenderTexture.active = target;
            texture.ReadPixels(new Rect(0,0,width,height),0,0,false);
            RenderTexture.active = previous;
            Color32[] pixels = texture.GetPixels32();
            using (var file = File.Create(path))
            {
                byte[] header = Encoding.ASCII.GetBytes($"P6\n{width} {height}\n255\n");
                var row = new byte[width * 3];
                file.Write(header,0,header.Length);
                for (int y = height - 1; y >= 0; y--)
                {
                    for (int x = 0; x < width; x++)
                    {
                        Color32 p = pixels[y*width+x];
                        row[x*3] = p.r; row[x*3+1] = p.g; row[x*3+2] = p.b;
                    }
                    file.Write(row,0,row.Length);
                }
            }
            Destroy(texture);
        }

        static void Configure(Wat057Controller ctl, bool water, bool alpha, bool mist, bool spray)
        {
            ctl.waterVisible = water; ctl.useTransparency = alpha;
            ctl.mistVisible = mist; ctl.sprayVisible = spray;
        }
    }

    [Serializable]
    public sealed class VolumeSkySwitch
    {
        public HDAdditionalCameraData cameraData;
        public Color bench = new Color(.37f,.42f,.46f,1);
        public Color outdoor = new Color(.21f,.31f,.40f,1);
        public void SetOutdoor(bool value) => cameraData.backgroundColorHDR = value ? outdoor : bench;
    }
}
