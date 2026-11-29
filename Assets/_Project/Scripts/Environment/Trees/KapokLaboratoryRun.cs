using System;
using System.Collections;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.Profiling;
using UnityEngine.Rendering;
using Debug = UnityEngine.Debug;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class KapokLaboratoryRun : MonoBehaviour
    {
        private const int Width = 2560;
        private const int Height = 1440;
        private const int Warmup = 75;
        private const int Samples = 150;
        private static readonly Vector3 Up = Vector3.up;

        [SerializeField] private GameObject kapok;
        [SerializeField] private Camera capture;
        [SerializeField] private Camera player;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private MeshCollider laboratoryGround;
        [SerializeField] private GameObject greenCapsule;
        [SerializeField] private GameObject openCapsule;

        private KapokEnvironment environment;
        private Vector3 right;
        private Vector3 front;
        private bool automatic;
        private int liveWind;

        private readonly struct View
        {
            public readonly string name;
            public readonly Vector3 eye;
            public readonly Vector3 aim;
            public readonly float fov;
            public readonly TreeLabCondition condition;
            public readonly int lod;

            public View(string name, Vector3 eye, Vector3 aim, float fov,
                TreeLabCondition condition = TreeLabCondition.Daylight, int lod = 0)
            {
                this.name = name;
                this.eye = eye;
                this.aim = aim;
                this.fov = fov;
                this.condition = condition;
                this.lod = lod;
            }
        }

        public void Configure(GameObject tree, Camera reviewCamera, Camera explorationCamera, TreeLaboratoryLighting conditions,
            MeshCollider ground, GameObject immatureCapsule, GameObject splitCapsule)
        {
            kapok = tree;
            capture = reviewCamera;
            player = explorationCamera;
            lighting = conditions;
            laboratoryGround = ground;
            greenCapsule = immatureCapsule;
            openCapsule = splitCapsule;
        }

        private void OnEnable()
        {
            if (kapok == null)
                return;
            environment = kapok.GetComponent<KapokEnvironment>();
            Vector3 pivot = kapok.transform.position;
            front = (Anchor("Axis_Front").position - pivot).normalized;
            right = (Anchor("Axis_Right").position - pivot).normalized;
            lighting.ConditionChanged += Weather;
        }

        private void OnDisable()
        {
            if (lighting != null)
                lighting.ConditionChanged -= Weather;
        }

        private void Weather(TreeLabCondition condition)
        {
            environment.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 1f : 0f, automatic);
        }

        private void Update()
        {
            if (automatic || environment == null || Keyboard.current == null)
                return;
            if (Keyboard.current.pageUpKey.wasPressedThisFrame)
                environment.SetPhenology((KapokPhenology)(((int)environment.Phenology + 1) % 5));
            if (Keyboard.current.pageDownKey.wasPressedThisFrame)
            {
                liveWind = (liveWind + 1) % 3;
                environment.SetWind((right + front * .3f) * (liveWind == 2 ? 13f : liveWind == 1 ? 4f : 0f));
            }
        }

        private Transform Anchor(string name) =>
            kapok.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        // Tuples are expressed in the Blender reference basis: x, horizontal y, up.
        private Vector3 World(Vector3 point) => kapok.transform.position + right * point.x - front * point.y + Up * point.z;

        private IEnumerator Start()
        {
            string[] args = System.Environment.GetCommandLineArgs();
            int option = Array.IndexOf(args, "-evoria-kapok-out");
            if (!Debug.isDebugBuild || option < 0 || option + 1 >= args.Length)
                yield break;

            automatic = true;
            string output = Path.GetFullPath(args[option + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            Application.targetFrameRate = -1;
            int ultra = Array.IndexOf(QualitySettings.names, "Ultra");
            if (ultra < 0)
                throw new InvalidOperationException("Kapok profile requires the project's Ultra tier.");
            QualitySettings.SetQualityLevel(ultra, true);
            QualitySettings.vSyncCount = 0;
            QualitySettings.lodBias = 1f;
            player.transform.parent.gameObject.SetActive(false);
            foreach (GameObject item in gameObject.scene.GetRootGameObjects())
                if (item != kapok && item.name.StartsWith("TREE_", StringComparison.Ordinal))
                    item.SetActive(false);
            capture.allowDynamicResolution = false;
            capture.nearClipPlane = .025f;
            capture.farClipPlane = 500f;
            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            capture.targetTexture = target;
            var request = new RenderPipeline.StandardRequest { destination = target };
            bool reportComplete = false;
            try
            {
                if (!RenderPipeline.SupportsRenderRequest(capture, request))
                    throw new InvalidOperationException("HDRP render requests are unavailable.");
                File.WriteAllText(Path.Combine(output, "Configuration.txt"), Configuration());
                yield return new WaitForSecondsRealtime(1.1f);
                if (!args.Contains("-evoria-kapok-profile-only"))
                {
                    VerifyCollisions(output);
                    yield return CaptureViews(output, request);
                    yield return InspectWind(output, request);
                    yield return InspectLodPath(output, request);
                    yield return InspectRootSites(output, request);
                }
                if (!args.Contains("-evoria-kapok-captures-only"))
                    yield return Measure(output, request);
                reportComplete = true;
                File.WriteAllText(Path.Combine(output, "Completed.txt"), "Kapok review finished.\n");
            }
            finally
            {
                capture.targetTexture = null;
                target.Release();
                Destroy(target);
                Application.Quit(reportComplete ? 0 : 1);
            }
        }

        private void Place(Vector3 eye, Vector3 aim, float fov)
        {
            capture.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(aim - eye));
            capture.fieldOfView = Camera.HorizontalToVerticalFieldOfView(fov, Width / (float)Height);
        }

        private static View[] Views()
        {
            Vector3 far = new(19.8f, -69f, 8.4f);
            Vector3 middle = new(0, .4f, 20.6f);
            Vector3 bottom = new(-.12f, -2.62f, 1.21f);
            Vector3 rootEye = new(-.25f, -6.9f, 1.65f);
            return new[]
            {
                new View("01-daylight", far, middle, 66f),
                new View("02-human-scale", new Vector3(5.4f, -10.4f, 1.70f), new Vector3(0, -.28f, 5.3f), 80f),
                new View("03-root-collet", rootEye, bottom, 60f),
                new View("04-bark-50cm", new Vector3(1.01f, -.95f, 2.86f), new Vector3(.54f, -.57f, 2.87f), 53f),
                new View("05-backlight", new Vector3(-2.8f, -19f, 1.7f), new Vector3(0, 0, 28f), 91f, TreeLabCondition.Backlight),
                new View("06-cloudy", rootEye, bottom, 60f, TreeLabCondition.Overcast),
                new View("07-low-sun", far, middle, 66f, TreeLabCondition.Dawn),
                new View("08-wet", rootEye, bottom, 60f, TreeLabCondition.WetSurfaces),
                new View("09-night", far, middle, 66f, TreeLabCondition.Night),
                new View("10-dusk", far, middle, 66f, TreeLabCondition.Dusk),
                new View("11-lod0", far, middle, 66f, lod: 0),
                new View("12-lod1", far, middle, 66f, lod: 1),
                new View("13-lod2", far, middle, 66f, lod: 2),
                new View("14-forks", new Vector3(15.9f, -13.4f, 27.7f), new Vector3(2f, .7f, 29.5f), 67f),
            };
        }

        private IEnumerator Draw(RenderPipeline.StandardRequest request, int frames)
        {
            for (int i = 0; i < frames; i++)
            {
                RenderPipeline.SubmitRenderRequest(capture, request);
                yield return null;
            }
        }

        private IEnumerator CaptureViews(string output, RenderPipeline.StandardRequest request)
        {
            var lod = kapok.GetComponent<LODGroup>();
            foreach (View view in Views())
            {
                lighting.SetCondition(view.condition);
                lod.ForceLOD(view.lod);
                Place(World(view.eye), World(view.aim), view.fov);
                yield return Draw(request, 15);
                WriteCapture(request.destination, output, view.name);
            }
            lighting.SetCondition(TreeLabCondition.Daylight);
            Place(World(new Vector3(17f, -46f, 11f)), World(new Vector3(0, 0, 27f)), 65f);
            foreach (KapokPhenology state in new[] { KapokPhenology.Leafless, KapokPhenology.Bloom, KapokPhenology.GreenFruit, KapokPhenology.RipeFruit })
            {
                environment.SetPhenology(state);
                yield return Draw(request, 15);
                WriteCapture(request.destination, output, "phenology-" + state);
            }
            environment.SetPhenology(KapokPhenology.Foliated);
            lod.ForceLOD(-1);
            var green = Instantiate(greenCapsule, World(new Vector3(15, -3, 2.35f)), Quaternion.identity);
            var open = Instantiate(openCapsule, World(new Vector3(15.21f, -3, 2.35f)), Quaternion.Euler(16f, 19f, 8f));
            Place(World(new Vector3(15.13f, -3.56f, 2.36f)), World(new Vector3(15.12f, -3, 2.25f)), 53f);
            yield return Draw(request, 15);
            WriteCapture(request.destination, output, "15-capsule-modules");
            Destroy(green);
            Destroy(open);
        }

        private void VerifyCollisions(string output)
        {
            Physics.SyncTransforms();
            var root = kapok.GetComponentInChildren<MeshCollider>();
            var firstTrunk = kapok.GetComponentsInChildren<CapsuleCollider>()[0];
            Ray stemRay = new(World(new Vector3(0, -3f, 6.2f)), -front);
            Ray baseRay = new(World(new Vector3(-.34f, -5.5f, 1.65f)), -front);
            Ray rootRay = new(World(new Vector3(-.21f, -2.66f, 4f)), Vector3.down);
            Ray dirtRay = new(World(new Vector3(9f, 4f, 4f)), Vector3.down);
            bool trunk = firstTrunk.Raycast(stemRay, out var t, 6f);
            bool shoulder = root.Raycast(baseRay, out var c, 8f);
            bool exposed = root.Raycast(rootRay, out var r, 5f);
            bool ground = laboratoryGround.Raycast(dirtRay, out var g, 8f);
            bool walker = Physics.CapsuleCast(World(new Vector3(-.34f, -5.5f, .34f)),
                World(new Vector3(-.34f, -5.5f, 1.4f)), .27f, -front, out var block, 6f)
                && block.collider == root;
            static string Hit(string name, bool found, RaycastHit hit) =>
                found ? FormattableString.Invariant($"{name}=hit distance_m={hit.distance:F4}") : $"{name}=miss";
            string report = string.Join("\n", Hit("trunk_capsule", trunk, t), Hit("walking_height", shoulder, c),
                Hit("exposed_buttress", exposed, r), Hit("laboratory_ground", ground, g), Hit("player_radius_capsule", walker, block)) + "\n";
            File.WriteAllText(Path.Combine(output, "Collisions.txt"), report);
            if (!trunk || !shoulder || !exposed || !ground || !walker)
                Debug.LogError("Kapok collision checks: " + report);
        }

        private IEnumerator InspectWind(string output, RenderPipeline.StandardRequest request)
        {
            var lod = kapok.GetComponent<LODGroup>();
            lod.ForceLOD(0);
            Place(World(new Vector3(15.9f, -13.4f, 27.7f)), World(new Vector3(2f, .5f, 29.3f)), 67f);
            var bones = new[] { Anchor("Wind_Anchored"), Anchor("Wind_Bough_EastTerrace"),
                Anchor("Wind_Spray_EastTerrace"), Anchor("Wind_Leaf_EastTerrace") };
            Vector3[] positions = bones.Select(bone => bone.position).ToArray();
            Quaternion[] rotations = bones.Select(bone => bone.rotation).ToArray();
            using var csv = new StreamWriter(Path.Combine(output, "Wind.csv"));
            csv.WriteLine("frame,command_m_s,time_s,anchor_displacement_m,bough_deg,spray_deg,leaf_deg");
            for (int frame = 0; frame <= 278; frame++)
            {
                float speed = frame < 28 || frame > 174 ? 0 : frame < 80 ? 4f : 14f;
                environment.SetWind((right * .85f + front * .527f) * speed);
                yield return Draw(request, 1);
                csv.WriteLine(FormattableString.Invariant(
                    $"{frame},{speed:F2},{Time.time:F4},{Vector3.Distance(positions[0], bones[0].position):F5},{Quaternion.Angle(rotations[1], bones[1].rotation):F4},{Quaternion.Angle(rotations[2], bones[2].rotation):F4},{Quaternion.Angle(rotations[3], bones[3].rotation):F4}"));
                if (frame is 20 or 77 or 150 or 175 or 278)
                    WriteCapture(request.destination, output, $"wind-{frame:000}");
            }
            environment.SetWind(Vector3.zero);
            lod.ForceLOD(-1);
        }

        private IEnumerator InspectLodPath(string output, RenderPipeline.StandardRequest request)
        {
            using var count = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var csv = new StreamWriter(Path.Combine(output, "LodPath.csv"));
            csv.WriteLine("frame,distance_m,triangles,projected_height");
            var lod = kapok.GetComponent<LODGroup>();
            lod.ForceLOD(-1);
            for (int frame = 0; frame <= 200; frame++)
            {
                float distance = Mathf.Lerp(21f, 225f, Mathf.PingPong(frame / 100f, 1f));
                Vector3 eye = World(new Vector3(9.1f, -distance, 1.65f));
                Place(eye, World(new Vector3(0, .4f, 19.4f)), 85f);
                float projected = lod.size / (2 * Vector3.Distance(eye, kapok.transform.TransformPoint(lod.localReferencePoint))
                    * Mathf.Tan(capture.fieldOfView * Mathf.Deg2Rad * .5f));
                yield return Draw(request, 1);
                csv.WriteLine(FormattableString.Invariant($"{frame},{distance:F3},{Last(count)},{projected:F4}"));
                if (frame % 25 == 0)
                    WriteCapture(request.destination, output, $"lod-path-{frame:000}");
            }
        }

        private IEnumerator InspectRootSites(string output, RenderPipeline.StandardRequest request)
        {
            using var csv = new StreamWriter(Path.Combine(output, "RootPlacement.csv"));
            csv.WriteLine("surface,tip,root_y,ground_y,bury_margin_m,result");
            foreach (string site in new[] { "flat", "broken-slope", "loam-pocket" })
            {
                Vector3 origin = World(new Vector3(13f, 39f, 3.5f));
                var tree = Instantiate(kapok, origin, kapok.transform.rotation);
                var plate = new GameObject("Kapok root place " + site);
                plate.transform.position = origin;
                var surface = plate.AddComponent<MeshFilter>();
                var collider = plate.AddComponent<MeshCollider>();
                plate.AddComponent<MeshRenderer>().sharedMaterial = laboratoryGround.GetComponent<MeshRenderer>().sharedMaterial;
                surface.sharedMesh = TerrainPatch(site);
                collider.sharedMesh = surface.sharedMesh;
                Physics.SyncTransforms();
                foreach (Transform anchor in tree.GetComponentsInChildren<Transform>(true).Where(t => t.name.StartsWith("Anchor_Buried_", StringComparison.Ordinal)))
                {
                    var ray = new Ray(anchor.position + Up * 3, Vector3.down);
                    if (!collider.Raycast(ray, out var hit, 6f))
                        throw new InvalidOperationException($"No grade sample beneath {anchor.name} at {site}.");
                    float margin = hit.point.y - anchor.position.y;
                    csv.WriteLine(FormattableString.Invariant($"{site},{anchor.name},{anchor.position.y:F4},{hit.point.y:F4},{margin:F4},{(margin >= 0 ? "buried" : "needs-grade-adjustment")}"));
                }
                Vector3 eye = origin + right * 2.4f + front * 8.7f + Up * 1.7f;
                Place(eye, origin + front * .7f + Up * 1.6f, 71f);
                yield return Draw(request, 12);
                WriteCapture(request.destination, output, "ground-" + site);
                Destroy(collider);
                Destroy(surface.sharedMesh);
                Destroy(plate);
                Destroy(tree);
                yield return null;
            }
        }

        private static Mesh TerrainPatch(string type)
        {
            const int rows = 45;
            var vertices = new Vector3[rows * rows];
            var uv = new Vector2[vertices.Length];
            var triangles = new int[(rows - 1) * (rows - 1) * 6];
            int tris = 0;
            for (int z = 0; z < rows; z++)
            for (int x = 0; x < rows; x++)
            {
                int i = x + rows * z;
                float u = (x - (rows - 1) * .5f) * .46f;
                float v = (z - (rows - 1) * .5f) * .46f;
                float y = type switch
                {
                    "broken-slope" => .064f * u + .019f * v + .075f * Mathf.Sin(u * 1.9f) * Mathf.Sin(v * .86f),
                    "loam-pocket" => -.20f * Mathf.Exp(-((u + .26f) * (u + .26f) + (v + 3.6f) * (v + 3.6f)) / 3.7f)
                        + .045f * Mathf.Sin(u * .70f) * Mathf.Sin(v * 1.21f),
                    _ => 0f,
                };
                vertices[i] = new Vector3(u, y, v);
                uv[i] = new Vector2(u, v) * .42f;
                if (x == rows - 1 || z == rows - 1)
                    continue;
                triangles[tris++] = i;
                triangles[tris++] = i + rows;
                triangles[tris++] = i + 1;
                triangles[tris++] = i + 1;
                triangles[tris++] = i + rows;
                triangles[tris++] = i + rows + 1;
            }
            var mesh = new Mesh { name = "Kapok contact surface", vertices = vertices, triangles = triangles, uv = uv };
            mesh.RecalculateNormals();
            mesh.RecalculateTangents();
            return mesh;
        }

        private IEnumerator Measure(string output, RenderPipeline.StandardRequest request)
        {
            if (!SystemInfo.supportsAsyncGPUReadback)
                throw new NotSupportedException("GPU completion measurement needs AsyncGPUReadback.");
            lighting.SetCondition(TreeLabCondition.Daylight);
            var groundPositions = new List<Vector3>(100);
            for (int row = 0; row < 10; row++)
            for (int column = 0; column < 10; column++)
            {
                Vector3 position = right * ((column - 4.5f) * 27f + (row % 2) * 4.8f)
                    + front * (100f - row * 26f);
                groundPositions.Add(laboratoryGround.Raycast(new Ray(position + Up * 12, Vector3.down), out var soil, 24)
                    ? soil.point : position);
            }
            Vector3 eye = front * 153f + Up * 6.1f;
            Place(eye, front * 35f + Up * 20f, 79f);
            groundPositions = groundPositions.OrderBy(p => (p - eye).sqrMagnitude).ToList();
            kapok.transform.position = groundPositions[0];
            var trees = new List<GameObject>(100) { kapok };
            var elapsed = new Stopwatch();
            var timings = new FrameTiming[1];
            using var draws = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count");
            using var setpass = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count");
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count");
            using var csv = new StreamWriter(Path.Combine(output, "FrameSamples.csv"));
            csv.WriteLine("trees,mode,frame,render_complete_ms,submit_ms,cpu_main_ms,cpu_render_ms,gpu_ms,draws,setpass,triangles,allocated_bytes,textures_bytes");
            foreach (var (count, mode) in new[] { (0, "baseline"), (1, "foliated"), (10, "foliated"), (50, "foliated"),
                         (100, "foliated"), (100, "shadows-off"), (100, "leafless") })
            {
                kapok.SetActive(count > 0);
                while (trees.Count < count)
                {
                    int i = trees.Count;
                    var copy = Instantiate(kapok, groundPositions[i], Quaternion.Euler(0, i * 137.50776f, 0));
                    foreach (Collider c in copy.GetComponentsInChildren<Collider>())
                        c.enabled = false;
                    trees.Add(copy);
                }
                lighting.SetDirectionalShadows(mode != "shadows-off");
                foreach (GameObject tree in trees)
                    tree.GetComponent<KapokEnvironment>().SetPhenology(mode == "leafless" ? KapokPhenology.Leafless : KapokPhenology.Foliated);
                yield return Draw(request, Warmup);
                long allocated = Profiler.GetTotalAllocatedMemoryLong();
                ulong textures = Texture.currentTextureMemory;
                for (int frame = 0; frame < Samples; frame++)
                {
                    elapsed.Restart();
                    RenderPipeline.SubmitRenderRequest(capture, request);
                    double submit = elapsed.Elapsed.TotalMilliseconds;
                    var read = AsyncGPUReadback.Request(request.destination, 0, 0, 1, 0, 1, 0, 1);
                    read.WaitForCompletion();
                    if (read.hasError)
                        throw new InvalidOperationException("GPU readback failed during Kapok timing.");
                    double complete = elapsed.Elapsed.TotalMilliseconds;
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    var timing = FrameTimingManager.GetLatestTimings(1, timings) == 0 ? default : timings[0];
                    csv.WriteLine(FormattableString.Invariant(
                        $"{count},{mode},{frame},{complete:F4},{submit:F4},{timing.cpuMainThreadFrameTime:F4},{timing.cpuRenderThreadFrameTime:F4},{timing.gpuFrameTime:F4},{Last(draws)},{Last(setpass)},{Last(triangles)},{allocated},{textures}"));
                }
                csv.Flush();
                Debug.Log($"Kapok benchmark {count} {mode} finished.");
            }
        }

        private static long Last(ProfilerRecorder recorder) => recorder.Valid ? recorder.LastValue : -1;

        private string Configuration()
        {
            var report = new StringBuilder()
                .AppendLine($"Unity {Application.unityVersion} | {SystemInfo.operatingSystem}")
                .AppendLine($"{SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsDeviceName} | VRAM {SystemInfo.graphicsMemorySize} MiB")
                .AppendLine($"{SystemInfo.processorType} | RAM {SystemInfo.systemMemorySize} MiB")
                .AppendLine($"Ultra | HDRP {Width}x{Height} | TAA | lodBias 1 | warmup {Warmup} | samples {Samples}")
                .AppendLine("Development build. Offscreen fixed resolution and VSync off. One-pixel readback defines render_complete_ms.")
                .AppendLine("Benchmark trees spaced 26–27 m. Other species hidden. Wind and phenology inspected separately.");
            foreach (View view in Views())
                report.AppendLine(FormattableString.Invariant($"{view.name}: {World(view.eye).ToString("F3", CultureInfo.InvariantCulture)} / HFOV {view.fov:F1} / {view.condition} / LOD{view.lod}"));
            return report.ToString();
        }

        private static void WriteCapture(RenderTexture target, string output, string name)
        {
            var result = new Texture2D(Width, Height, TextureFormat.RGB24, false);
            RenderTexture previous = RenderTexture.active;
            try
            {
                RenderTexture.active = target;
                result.ReadPixels(new Rect(0, 0, Width, Height), 0, 0, false);
                result.Apply(false);
                File.WriteAllBytes(Path.Combine(output, name + ".png"), result.EncodeToPNG());
            }
            finally
            {
                RenderTexture.active = previous;
                Destroy(result);
            }
        }
    }
}
