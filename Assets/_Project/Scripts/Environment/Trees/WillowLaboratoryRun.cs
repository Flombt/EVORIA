using System;
using System.Collections;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;
using Unity.Profiling;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.Rendering;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class WillowLaboratoryRun : MonoBehaviour
    {
        private const int Width = 2560;
        private const int Height = 1440;

        [SerializeField] private Camera reviewCamera;
        [SerializeField] private Camera explorationCamera;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private GameObject prefab;
        [SerializeField] private GameObject willow;
        [SerializeField] private GameObject[] terrains;
        [SerializeField] private Transform water;
        [SerializeField] private Vector3 front;
        [SerializeField] private Vector3 right;

        private WillowEnvironment environment;
        private LODGroup treeLods;
        private int terrainIndex;
        private int waterIndex;
        private int localWindIndex;
        private bool diagnostics;

        public void Configure(Camera review, Camera exploration, TreeLaboratoryLighting conditions, GameObject treePrefab,
            GameObject tree, GameObject[] terrainSections, Transform waterSurface, Vector3 frontAxis, Vector3 rightAxis)
        {
            reviewCamera = review;
            explorationCamera = exploration;
            lighting = conditions;
            prefab = treePrefab;
            willow = tree;
            terrains = terrainSections;
            water = waterSurface;
            front = frontAxis;
            right = rightAxis;
        }

        private void OnEnable()
        {
            environment = willow.GetComponent<WillowEnvironment>();
            treeLods = willow.GetComponent<LODGroup>();
            lighting.ConditionChanged += ApplyLighting;
        }

        private void OnDisable() => lighting.ConditionChanged -= ApplyLighting;

        private void ApplyLighting(TreeLabCondition condition) =>
            environment.SetWetness(condition == TreeLabCondition.WetSurfaces ? 1f : 0f, diagnostics);

        private void Update()
        {
            var keyboard = Keyboard.current;
            if (diagnostics || keyboard == null)
                return;
            if (keyboard.f8Key.wasPressedThisFrame)
                environment.SetSeason((WillowSeason)(((int)environment.Season + 1) % 5));
            if (keyboard.f9Key.wasPressedThisFrame)
            {
                localWindIndex = (localWindIndex + 1) % 3;
                environment.SetWind((right + front * 0.32f) * (localWindIndex == 1 ? 3f : localWindIndex == 2 ? 13f : 0f));
            }
            if (keyboard.f10Key.wasPressedThisFrame)
                SetTerrain((terrainIndex + 1) % terrains.Length);
            if (keyboard.f11Key.wasPressedThisFrame)
            {
                waterIndex = (waterIndex + 1) % 3;
                SetWater(waterIndex == 1 ? -0.28f : waterIndex == 2 ? 0.37f : 0f);
            }
        }

        private IEnumerator Start()
        {
            string[] args = Environment.GetCommandLineArgs();
            if (args.Contains("-evoria-tree-lab") || args.Contains("-evoria-beech-lab"))
            {
                gameObject.SetActive(false);
                yield break;
            }
            int argument = Array.IndexOf(args, "-evoria-willow-lab");
            if (!Debug.isDebugBuild || argument < 0 || argument + 1 >= args.Length)
            {
                ApplyLighting(lighting.CurrentCondition);
                yield break;
            }
            diagnostics = true;
            string output = Path.GetFullPath(args[argument + 1]);
            Directory.CreateDirectory(output);
            Application.runInBackground = true;
            QualitySettings.vSyncCount = 0;
            Application.targetFrameRate = -1;
            int ultra = Array.IndexOf(QualitySettings.names, "Ultra");
            if (ultra >= 0)
                QualitySettings.SetQualityLevel(ultra, true);
            foreach (var item in gameObject.scene.GetRootGameObjects())
            {
                if (item.name.StartsWith("TREE_", StringComparison.Ordinal))
                    item.SetActive(false);
            }
            explorationCamera.transform.parent.gameObject.SetActive(false);
            reviewCamera.aspect = (float)Width / Height;
            reviewCamera.enabled = false;
            yield return new WaitForSecondsRealtime(1.5f);
            File.WriteAllText(Path.Combine(output, "Configuration.txt"),
                $"{Application.unityVersion} | {QualitySettings.names[QualitySettings.GetQualityLevel()]} | {Screen.width} x {Screen.height}\n" +
                $"{SystemInfo.graphicsDeviceName} | {SystemInfo.graphicsDeviceType} | {SystemInfo.graphicsMemorySize} MB VRAM\n" +
                $"{SystemInfo.processorType} | {SystemInfo.systemMemorySize} MB RAM | {GraphicsSettings.currentRenderPipeline?.name}\n" +
                $"VSync {QualitySettings.vSyncCount}, LOD bias {QualitySettings.lodBias}, render size {Width} x {Height}\n");
            if (!args.Contains("-evoria-willow-benchmark-only"))
            {
                VerifyPlacement(output);
                yield return VisualChecks(output);
            }
            if (!args.Contains("-evoria-willow-captures-only"))
                yield return Measure(output);
            Debug.Log($"Willow Laboratory completed: {output}");
            Application.Quit();
        }

        private Vector3 World(float x, float y, float z) => willow.transform.position + right * x - front * y + Vector3.up * z;

        private void Place(Vector3 eye, Vector3 target, float horizontalFov)
        {
            reviewCamera.transform.SetPositionAndRotation(eye, Quaternion.LookRotation(target - eye));
            reviewCamera.fieldOfView = Camera.HorizontalToVerticalFieldOfView(horizontalFov, reviewCamera.aspect);
        }

        private void SetTerrain(int index)
        {
            terrainIndex = index;
            for (int i = 0; i < terrains.Length; i++)
                terrains[i].SetActive(i == index);
            water.gameObject.SetActive(index == 0);
        }

        private void SetWater(float delta)
        {
            Vector3 position = water.localPosition;
            position.y = delta;
            water.localPosition = position;
        }

        private void VerifyPlacement(string output)
        {
            var text = new StringBuilder("terrain,root,tip_minus_ground_m\n");
            var tips = willow.GetComponentsInChildren<Transform>().Where(t => t.name.StartsWith("RootTip_", StringComparison.Ordinal));
            float highestClearance = float.MinValue;
            for (int i = 0; i < terrains.Length; i++)
            {
                SetTerrain(i);
                Physics.SyncTransforms();
                var terrain = terrains[i].GetComponent<MeshCollider>();
                foreach (var tip in tips)
                {
                    Vector3 above = new(tip.position.x, willow.transform.position.y + 3f, tip.position.z);
                    if (!terrain.Raycast(new Ray(above, Vector3.down), out var contact, 8f))
                        throw new InvalidOperationException($"No terrain below {tip.name} in {terrain.name}.");
                    float clearance = tip.position.y - contact.point.y;
                    highestClearance = Mathf.Max(highestClearance, clearance);
                    text.AppendLine(FormattableString.Invariant($"{terrain.name},{tip.name},{clearance:F5}"));
                }
            }
            SetTerrain(0);
            Physics.SyncTransforms();
            var probe = new GameObject("Willow collision probe");
            probe.transform.position = World(0, -2.35f, 0.08f);
            var controller = probe.AddComponent<CharacterController>();
            controller.height = 1.74f;
            controller.radius = 0.27f;
            controller.center = Vector3.up * (controller.height * 0.5f);
            bool blocked = false;
            for (int i = 0; i < 25; i++)
                blocked |= (controller.Move(-front * 0.12f) & CollisionFlags.Sides) != 0;
            float separation = Vector3.ProjectOnPlane(probe.transform.position - willow.transform.position, Vector3.up).magnitude;
            Destroy(probe);
            text.AppendLine(FormattableString.Invariant($"character_blocked,{blocked},separation_m,{separation:F4}"));
            File.WriteAllText(Path.Combine(output, "RootContacts.csv"), text.ToString());
            if (highestClearance > 0.023f || !blocked || separation < 0.4f)
                throw new InvalidOperationException($"Root and capsule test failed. Clearance={highestClearance}, capsule={separation}.");
        }

        private IEnumerator VisualChecks(string output)
        {
            using var timings = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count", 1);
            var target = new RenderTexture(Width, Height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            target.Create();
            var request = new RenderPipeline.StandardRequest { destination = target };
            reviewCamera.targetTexture = target;
            if (!RenderPipeline.SupportsRenderRequest(reviewCamera, request))
                throw new InvalidOperationException("HDRP capture requests unavailable.");
            try
            {
                treeLods.ForceLOD(0);
                Vector3 eye = World(20.9f, -30.4f, 6.5f), crown = World(0.65f, -0.2f, 10.1f);
                var views = new (string name, Vector3 camera, Vector3 aim, float fov, TreeLabCondition light)[]
                {
                    ("01-daylight", eye, crown, 58, TreeLabCondition.Daylight),
                    ("02-collar", World(4.85f, 3.32f, 1.13f), World(0.98f, 0.32f, -0.24f), 59, TreeLabCondition.Daylight),
                    ("03-foliage", World(5.87f, -3.8f, 3.45f), World(4.65f, -2.57f, 4.13f), 47, TreeLabCondition.Daylight),
                    ("04-backlight", World(6.23f, -7.36f, 1.7f), World(1.3f, 0.25f, 8.4f), 73, TreeLabCondition.Backlight),
                    ("05-overcast", eye, crown, 58, TreeLabCondition.Overcast),
                    ("06-dusk", eye, crown, 58, TreeLabCondition.Dusk),
                    ("07-wet", World(4.85f, 3.32f, 1.13f), World(0.98f, 0.32f, -0.24f), 59, TreeLabCondition.WetSurfaces),
                    ("08-moonlight", eye, crown, 58, TreeLabCondition.Night),
                };
                foreach (var view in views)
                {
                    lighting.SetCondition(view.light);
                    Place(view.camera, view.aim, view.fov);
                    yield return null;
                    Capture(output, view.name, request);
                }

                lighting.SetCondition(TreeLabCondition.Daylight);
                Place(eye, crown, 58);
                for (int i = 0; i < 3; i++)
                {
                    treeLods.ForceLOD(i);
                    yield return null;
                    Capture(output, $"LOD{i}", request);
                }
                treeLods.ForceLOD(0);
                Place(World(4.85f, 3.32f, 1.13f), World(0.98f, 0.32f, -0.24f), 59);
                SetWater(-0.28f);
                Capture(output, "water-low", request);
                SetWater(0.37f);
                Capture(output, "water-high", request);
                SetWater(0);
                for (int i = 1; i < terrains.Length; i++)
                {
                    SetTerrain(i);
                    Capture(output, i == 1 ? "terrain-slope" : "terrain-flat", request);
                }
                SetTerrain(0);
                Place(eye, crown, 58);
                environment.SetSeason(WillowSeason.Autumn);
                Capture(output, "season-autumn", request);
                environment.SetSeason(WillowSeason.Winter);
                Capture(output, "season-winter", request);
                environment.SetSeason(WillowSeason.Summer);
                yield return VerifyWind(output, request);

                treeLods.ForceLOD(-1);
                var motion = new StringBuilder("distance_m,frame_triangles\n");
                for (int i = 0; i <= 56; i++)
                {
                    float distance = Mathf.Lerp(9f, 105f, i / 56f);
                    Place(World(distance * 0.54f, -distance * 0.84f, 5.4f), crown, 59);
                    RenderPipeline.SubmitRenderRequest(reviewCamera, request);
                    yield return null;
                    motion.AppendLine(FormattableString.Invariant($"{distance:F3},{timings.LastValue}"));
                    if (i is 9 or 20 or 36 or 52)
                        SaveTarget(target, Path.Combine(output, $"recede-{i:00}.png"));
                }
                File.WriteAllText(Path.Combine(output, "LodPath.csv"), motion.ToString());
            }
            finally
            {
                reviewCamera.targetTexture = null;
                target.Release();
                Destroy(target);
            }
        }

        private IEnumerator VerifyWind(string output, RenderPipeline.StandardRequest request)
        {
            var wood = willow.GetComponentsInChildren<SkinnedMeshRenderer>().Single(r => r.name == "WillowWood_LOD0");
            var leaves = willow.GetComponentsInChildren<SkinnedMeshRenderer>().Single(r => r.name == "WillowLeaves_LOD0");
            var baked = new Mesh();
            Vector3[] Sample(SkinnedMeshRenderer renderer)
            {
                renderer.BakeMesh(baked);
                return baked.vertices;
            }
            Vector3[] stemRest = Sample(wood), leafRest = Sample(leaves);
            environment.SetWind(right * 3f + front);
            yield return new WaitForSecondsRealtime(0.9f);
            var leafBreeze = Sample(leaves);
            environment.SetWind(right * 14f + front * 2f);
            yield return new WaitForSecondsRealtime(0.9f);
            var stemGust = Sample(wood);
            var leafGust = Sample(leaves);
            Place(World(5.87f, -3.8f, 3.45f), World(4.65f, -2.57f, 4.13f), 47);
            Capture(output, "wind-gust", request);
            environment.SetWind(Vector3.zero);
            yield return new WaitForSecondsRealtime(2.6f);
            var settled = Sample(leaves);
            Destroy(baked);
            float breeze = MaxOffset(leafRest, leafBreeze), gust = MaxOffset(leafRest, leafGust);
            float residual = MaxOffset(leafRest, settled);
            float collar = Enumerable.Range(0, stemRest.Length)
                .Where(index => wood.transform.TransformPoint(stemRest[index]).y < willow.transform.position.y + 0.9f)
                .Max(index => Vector3.Distance(stemRest[index], stemGust[index]));
            File.WriteAllText(Path.Combine(output, "Wind.txt"), FormattableString.Invariant(
                $"Max sampled blade displacement in metres\nBreeze {breeze:F6}\nGust {gust:F6}\nCollar {collar:F6}\nReturn residual {residual:F6}\n"));
            if (gust < 0.05f || collar > 0.001f || residual > 0.008f)
                throw new InvalidOperationException($"Wind displacement failed: {gust}, collar {collar}, residual {residual}.");
        }

        private static float MaxOffset(Vector3[] first, Vector3[] second)
        {
            float maximum = 0;
            for (int i = 0; i < first.Length; i++)
                maximum = Mathf.Max(maximum, Vector3.Distance(first[i], second[i]));
            return maximum;
        }

        private void Capture(string output, string name, RenderPipeline.StandardRequest request)
        {
            for (int i = 0; i < 3; i++)
                RenderPipeline.SubmitRenderRequest(reviewCamera, request);
            SaveTarget(request.destination, Path.Combine(output, name + ".png"));
        }

        private static void SaveTarget(RenderTexture target, string path)
        {
            RenderTexture previous = RenderTexture.active;
            RenderTexture.active = target;
            var image = new Texture2D(target.width, target.height, TextureFormat.RGB24, false);
            image.ReadPixels(new Rect(0, 0, target.width, target.height), 0, 0);
            File.WriteAllBytes(path, image.EncodeToPNG());
            Destroy(image);
            RenderTexture.active = previous;
        }

        private IEnumerator Measure(string output)
        {
            var instances = new GameObject[100];
            instances[0] = willow;
            for (int i = 1; i < instances.Length; i++)
            {
                int row = i / 10, column = i % 10;
                instances[i] = Instantiate(prefab, World(column * 15.4f, row * 15.4f, -2.13f), willow.transform.rotation, transform);
                instances[i].SetActive(false);
            }
            reviewCamera.targetTexture = null;
            reviewCamera.enabled = true;
            reviewCamera.aspect = (float)Screen.width / Screen.height;
            lighting.SetCondition(TreeLabCondition.Daylight);
            treeLods.ForceLOD(-1);
            using var batches = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Draw Calls Count", 1);
            using var passes = ProfilerRecorder.StartNew(ProfilerCategory.Render, "SetPass Calls Count", 1);
            using var triangles = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Triangles Count", 1);
            using var vertices = ProfilerRecorder.StartNew(ProfilerCategory.Render, "Vertices Count", 1);
            var timing = new FrameTiming[1];
            var csv = new StringBuilder("pose,instances,frame,frame_ms,main_ms,render_ms,gpu_ms,draw_calls,setpass,triangles,vertices\n");
            foreach (var run in new[] { ("near", 0), ("near", 1), ("stand", 0), ("stand", 1), ("stand", 10), ("stand", 50), ("stand", 100) })
            {
                bool near = run.Item1 == "near";
                if (near)
                    Place(World(11f, -15f, 5.1f), World(0.4f, 0.1f, 8.1f), 66f);
                else
                    Place(World(70f, -145f, 86f), World(69f, 60f, 4.1f), 72f);
                for (int i = 0; i < instances.Length; i++)
                    instances[i].SetActive(i < run.Item2);
                for (int i = -60; i < 120; i++)
                {
                    FrameTimingManager.CaptureFrameTimings();
                    yield return null;
                    if (i < 0)
                        continue;
                    FrameTiming frame = FrameTimingManager.GetLatestTimings(1, timing) != 0 ? timing[0] : default;
                    csv.AppendLine(FormattableString.Invariant(
                        $"{run.Item1},{run.Item2},{i},{Time.unscaledDeltaTime * 1000f:F4},{frame.cpuMainThreadFrameTime:F4},{frame.cpuRenderThreadFrameTime:F4},{frame.gpuFrameTime:F4},{batches.LastValue},{passes.LastValue},{triangles.LastValue},{vertices.LastValue}"));
                }
                File.WriteAllText(Path.Combine(output, "FrameSamples.csv"), csv.ToString());
            }
        }
    }
}
