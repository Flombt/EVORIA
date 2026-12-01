using System;
using System.Collections;
using Stopwatch = System.Diagnostics.Stopwatch;
using System.Globalization;
using System.IO;
using System.Linq;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;

namespace Evoria.Waterways
{
    public sealed class Wat047Laboratory : MonoBehaviour
    {
        public Wat047Cascade cascade;
        public Camera inspection;
        public GameObject fixture, stage, marker;
        public Light sun, moon, fill;
        public Volume volume;
        public ReflectionProbe reflection;

        private static readonly CultureInfo Inv = CultureInfo.InvariantCulture;
        private string output;
        private readonly RenderPipeline.StandardRequest request = new();

        private void Start()
        {
            string[] cli = System.Environment.GetCommandLineArgs();
            int pos = Array.IndexOf(cli, "-wat047Evidence");
            if (pos < 0 || pos + 1 >= cli.Length) return;
            output = cli[pos + 1];
            StartCoroutine(Run());
        }

        private IEnumerator Run()
        {
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            QualitySettings.vSyncCount = 0;
            cascade.SetManualClock(true);
            using var log = new StreamWriter(Path.Combine(output, "player-context.txt")) { AutoFlush = true };
            log.WriteLine($"{Application.unityVersion} | {Application.platform} | {SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsDeviceName}");
            var pipeline = (HDRenderPipelineAsset)GraphicsSettings.currentRenderPipeline;
            var settings = pipeline.currentPlatformRenderPipelineSettings;
            log.WriteLine($"HDRP {pipeline.name} | quality {QualitySettings.names[QualitySettings.GetQualityLevel()]} | development {Debug.isDebugBuild}");
            log.WriteLine($"SSR {settings.supportSSR} | transparent SSR {settings.supportSSRTransparent} | DXR {settings.supportRayTracing} | color {QualitySettings.activeColorSpace}");
            FrameTiming[] timing = new FrameTiming[1];

            inspection.enabled = false;
            var target = PrepareTarget(1920,1080);
            yield return Warm(40);
            for (int i = 0; i < 2; i++)
            {
                cascade.SetState(i);
                cascade.Evaluate(1.09f, 0);
                CheckPort("IN", cascade.inlet, cascade.approachFilter, false, log);
                CheckPort("OUT", cascade.outlet, cascade.basinFilter, true, log);
                var state = cascade.State;
                log.WriteLine(FormattableString.Invariant($"PROFILE {state.id}; area_m2={cascade.profile.BasinArea(state,cascade.profile.hydraulic.basinStartM):F6}; Q_m3_s={state.dischargeM3S:F6}; lip_m={cascade.lip.localPosition}; impact_m={cascade.impact.localPosition}; transit_s={cascade.FlightSeconds:F6}; foam_onset_s={cascade.FoamOnsetSeconds:F6}; noMidPort={!cascade.IsConnectionZone((cascade.UnconnectableZRange.x+cascade.UnconnectableZRange.y)*.5f)}"));
                SetCompactFixture(i != 0);
                Aim(new Vector3(2.42f,1.48f,3.18f),new Vector3(0,-.31f,.89f));
                yield return Warm(8);
                Save(target, i == 0 ? "player-nominal" : "player-etiage");
            }
            cascade.SetState(0);
            cascade.Evaluate(1.095f, 0);
            fixture.SetActive(true);
            CheckNeighbor("Témoin amont", cascade.inlet.localPosition, log);
            CheckNeighbor("Témoin aval", cascade.outlet.localPosition, log);
            SetCompactFixture(true);
            Aim(new Vector3(3.36f,.81f,1.08f),new Vector3(0,-.31f,.85f));
            yield return Warm(8);
            Save(target, "player-cote");

            yield return ReflectionSweep(target, log);
            inspection.targetTexture = null;
            target.Release();
            Destroy(target);

            var performanceTarget = PrepareTarget(2560,1440);
            yield return Measure(performanceTarget, timing, log);
            inspection.targetTexture = null;
            performanceTarget.Release();
            Destroy(performanceTarget);
            log.WriteLine("WAT047_PLAYER_DONE");
            Application.Quit(0);
        }

        private void CheckPort(string id, Transform point, MeshFilter filter, bool tail, StreamWriter log)
        {
            var vertices = filter.sharedMesh.vertices;
            int count = tail ? 25 : 19;
            int j = tail ? vertices.Length-count : 0;
            Vector3 left = vertices[j], right = vertices[j+count-1];
            Vector3 mid = .5f * (left + right);
            Vector3 reference = point.localPosition;
            float expectedWidth = cascade.State.portWidthM;
            bool valid = Mathf.Abs(right.x-left.x-expectedWidth) < .01f && (mid-reference).magnitude < .005f;
            float depth = mid.y - cascade.profile.hydraulic.ports[tail?1:0].bedM;
            float calculatedFlux = (right.x-left.x) * depth * cascade.profile.PortSpeed(cascade.State,tail?1:0);
            valid &= Mathf.Abs(calculatedFlux-cascade.State.dischargeM3S) < .002f;
            log.WriteLine(FormattableString.Invariant($"PORT {cascade.State.id} {id} {(valid ? "PASS" : "FAIL")} z={mid.z:F6} y={mid.y:F6} width={right.x-left.x:F6} depth={depth:F6} Q={calculatedFlux:F6}"));
        }

        private void CheckNeighbor(string name, Vector3 socket, StreamWriter log)
        {
            var filter=fixture.GetComponentsInChildren<MeshFilter>().FirstOrDefault(f=>f.name.StartsWith(name, StringComparison.Ordinal));
            if (filter == null)
            {
                log.WriteLine($"NEIGHBOR {name} MISSING");
                return;
            }
            Vector3[] section=filter.sharedMesh.vertices.Select(v=>filter.transform.TransformPoint(v))
                .Where(v=>Mathf.Abs(v.z-socket.z)<.003f).ToArray();
            if(section.Length==0)
            {
                log.WriteLine($"NEIGHBOR {name} NO_CUT");
                return;
            }
            float width=section.Max(v=>v.x)-section.Min(v=>v.x);
            float mismatch=section.Max(v=>Mathf.Abs(v.y-socket.y));
            string result=Mathf.Abs(width-cascade.State.portWidthM)<.01f&&mismatch<.005f?"PASS":"FAIL";
            log.WriteLine(FormattableString.Invariant($"NEIGHBOR {name} {result} vertices={section.Length} width={width:F6} maxStageError={mismatch:F6}"));
        }

        private void SetCompactFixture(bool compact)
        {
            foreach (var renderer in fixture.GetComponentsInChildren<Renderer>(true))
            {
                string label = renderer.gameObject.name;
                bool body = label.StartsWith("LAB_GEO", StringComparison.Ordinal) ||
                            label.StartsWith("LAB_POOL", StringComparison.Ordinal) ||
                            label.StartsWith("LAB ·", StringComparison.Ordinal);
                renderer.enabled = !compact || body;
            }
        }

        private IEnumerator ReflectionSweep(RenderTexture view, StreamWriter log)
        {
            if (!volume.profile.TryGet<ScreenSpaceReflection>(out var ssr))
                yield break;
            fixture.SetActive(false);
            marker.SetActive(true);
            marker.transform.position = new Vector3(-.48f,-.24f,1.31f);
            marker.transform.localScale = new Vector3(.13f,.23f,.25f);
            var position = new Vector3(.61f,.22f,2.52f);
            inspection.fieldOfView = 31;
            CascadeAtOpticsTime();
            var additional = reflection.GetComponent<HDAdditionalReflectionData>();
            additional.RequestRenderNextUpdate();
            for (int pass = 0; pass < 2; pass++)
            {
                bool full = pass == 0;
                ssr.enabled.Override(full);
                ssr.enabledTransparent.Override(full);
                using var csv = new StreamWriter(Path.Combine(output, full ? "t45-ssr.csv" : "t45-repli.csv"));
                csv.WriteLine("frame,target_y,marker_u,marker_v,marker_min_v,pool_u,pool_v,mirror_u,mirror_v,probe_active,transparent_ssr");
                for (int f = 0; f < 19; f++)
                {
                    float targetHeight = Mathf.Lerp(-.36f,-.89f,f/18f);
                    Aim(position + new Vector3(f*.013f,0,0),new Vector3(.10f,targetHeight,1.31f));
                    yield return Warm(f == 0 ? 20 : 2);
                    var vp = inspection.WorldToViewportPoint(marker.transform.position);
                    var bp = inspection.WorldToViewportPoint(new Vector3(-.12f,-.50f,1.52f));
                    var extent=marker.GetComponent<Renderer>().bounds.extents;
                    float minimumV=float.PositiveInfinity;
                    for (int x=-1; x<=1; x+=2)
                    for (int y=-1; y<=1; y+=2)
                    for (int z=-1; z<=1; z+=2)
                    {
                        Vector3 corner=marker.transform.position+Vector3.Scale(extent,new Vector3(x,y,z));
                        minimumV=Mathf.Min(minimumV,inspection.WorldToViewportPoint(corner).y);
                    }
                    Vector3 reflected = marker.transform.position;
                    reflected.y = 2*cascade.State.outletStageM - reflected.y;
                    Vector3 mirror = inspection.WorldToViewportPoint(reflected);
                    csv.WriteLine(FormattableString.Invariant($"{f},{targetHeight:F4},{vp.x:F5},{vp.y:F5},{minimumV:F5},{bp.x:F5},{bp.y:F5},{mirror.x:F5},{mirror.y:F5},{additional.texture != null},{ssr.enabledTransparent.value}"));
                    Save(view, (full ? "t45-ssr" : "t45-repli") + "/" + f.ToString("D2"));
                }
            }
            log.WriteLine($"T45 probe texture: {(additional.texture != null ? additional.texture.name : "null")}; HDRP volume compared SSR on/off");
            marker.SetActive(false);
            fixture.SetActive(true);
            inspection.fieldOfView = 38;
            ssr.enabled.Override(true);
            ssr.enabledTransparent.Override(true);
        }

        private void CascadeAtOpticsTime()
        {
            cascade.LayerMask = 1;
            cascade.Evaluate(.94f,0);
        }

        private IEnumerator Measure(RenderTexture view, FrameTiming[] timing, StreamWriter log)
        {
            fixture.SetActive(false);
            var copies = new Wat047Cascade[3];
            for (int i = 0; i < copies.Length; i++)
            {
                copies[i] = Instantiate(cascade, new Vector3(-6f+6*i, -.15f, -23f-i*2.7f), Quaternion.identity);
                copies[i].SetManualClock(true);
            }
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render,"Draw Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render,"Triangles Count");
            using var csv = new StreamWriter(Path.Combine(output,"t61-player.csv"));
            csv.WriteLine("pass,view,layer_mask,frame,frame_ms,submit_ms,complete_ms,main_ms,render_ms,gpu_ms,camera_cpu_ms,camera_gpu_ms,draws,triangles,near_m,near_sheet_triangles,far_sheet_triangles,droplets,mist_quads,mist_weight,droplet_weight");
            var timer = new Stopwatch();
            var samplerAccessor = typeof(HDCamera).GetProperty("profilingSampler",
                System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.NonPublic);
            var sampler = samplerAccessor?.GetValue(HDCamera.GetOrCreate(inspection)) as ProfilingSampler;
            if (sampler != null) sampler.enableRecording = true;
            log.WriteLine($"T61 GPU profiler supported: {SystemInfo.supportsGpuRecorder}; native camera sampler: {sampler?.name}");
            var views = new[] { new Vector3(2.35f,1.3f,3.62f), new Vector3(4.10f,1.39f,4.52f),
                new Vector3(9.9f,2,3.50f),new Vector3(13.45f,2,4.6f),new Vector3(2.35f,2.7f,25.9f),new Vector3(.70f,.98f,4.14f) };
            for (int test = 0; test < 3; test++)
            {
                int mask = test == 0 ? 1 : test == 1 ? 3 : 7;
                for (int p = 0; p < views.Length; p++)
                {
                    var eye = views[p];
                    float targetZ = p == 4 ? -15 : p == 5 ? -4.4f : 0;
                    var toward = new Vector3(0,-.48f,targetZ);
                    Aim(eye,toward);
                    foreach(var distant in copies) distant.gameObject.SetActive(p >= 4);
                    float distance=Vector3.Distance(eye,cascade.impact.position);
                    cascade.LayerMask = mask;
                    foreach (var distant in copies) distant.LayerMask = mask;
                    for (int j = -35; j < 80; j++)
                    {
                        float t=1.09f+j*.018f;
                        cascade.Evaluate(t,distance);
                        foreach(var far in copies)
                            if(far.isActiveAndEnabled) far.Evaluate(t,Vector3.Distance(eye,far.impact.position));
                        timer.Restart();
                        RenderView();
                        double submit = timer.Elapsed.TotalMilliseconds;
                        double complete = -1;
                        if (SystemInfo.supportsAsyncGPUReadback)
                        {
                            var fence = AsyncGPUReadback.Request(view, 0, 0, 1, 0, 1, 0, 1);
                            fence.WaitForCompletion();
                            if (!fence.hasError) complete = timer.Elapsed.TotalMilliseconds;
                        }
                        FrameTimingManager.CaptureFrameTimings();
                        yield return null;
                        if (j < 0) continue;
                        uint n=FrameTimingManager.GetLatestTimings(1,timing);
                        FrameTiming data = n > 0 ? timing[0] : default;
                        float markerMs = sampler?.gpuElapsedTime ?? -1f;
                        float cameraCpuMs = sampler?.cpuElapsedTime ?? -1f;
                        csv.WriteLine(FormattableString.Invariant(
                            $"{test},{p},{mask},{j},{Time.unscaledDeltaTime*1000:F4},{submit:F4},{complete:F4},{data.cpuMainThreadFrameTime:F4},{data.cpuRenderThreadFrameTime:F4},{data.gpuFrameTime:F4},{cameraCpuMs:F4},{markerMs:F4},{(draws.Valid?draws.LastValue:-1)},{(triangles.Valid?triangles.LastValue:-1)},{distance:F4},{cascade.CurrentSheetTriangles},{(p>=4?copies.Sum(x=>x.CurrentSheetTriangles):0)},{cascade.ActiveDroplets},{cascade.ActiveMistQuads},{cascade.MistWeight:F4},{cascade.DropletWeight:F4}"));
                    }
                    if (mask==7) Save(view,$"t61-{p}");
                }
            }
            if (sampler != null) sampler.enableRecording = false;
            log.WriteLine("T61 target 2560x1440; six views × three layer masks × 80 samples; no vertical sync");
        }

        private RenderTexture PrepareTarget(int width, int height)
        {
            var image = new RenderTexture(width,height,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);
            image.name = $"WAT047 capture {width}x{height}";
            image.Create();
            inspection.targetTexture = image;
            return image;
        }

        private void RenderView()
        {
            request.destination = inspection.targetTexture;
            RenderPipeline.SubmitRenderRequest(inspection, request);
        }

        private IEnumerator Warm(int count)
        {
            for (int i = 0; i < count; i++)
            {
                RenderView();
                yield return null;
            }
        }

        private void Aim(Vector3 pos, Vector3 look)
        {
            inspection.transform.SetPositionAndRotation(pos,Quaternion.LookRotation(look-pos,Vector3.up));
        }

        private void Save(RenderTexture target, string label)
        {
            string path=Path.Combine(output,label+".png");
            Directory.CreateDirectory(Path.GetDirectoryName(path));
            RenderTexture previous=RenderTexture.active;
            RenderTexture.active=target;
            var image=new Texture2D(target.width,target.height,TextureFormat.RGB24,false);
            image.ReadPixels(new Rect(0,0,target.width,target.height),0,0);
            image.Apply();
            File.WriteAllBytes(path,image.EncodeToPNG());
            Destroy(image);
            RenderTexture.active=previous;
        }
    }
}
