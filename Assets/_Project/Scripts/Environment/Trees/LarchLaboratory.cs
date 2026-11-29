using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.InputSystem;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class LarchLaboratory : MonoBehaviour
    {
        public const string DiagnosticArgument = "-evoria-larch-lab";

        [Serializable]
        public struct ViewState
        {
            public Transform pose;
            public LarchSeason season;
            public int terrain;
            public float wind;
        }

        [SerializeField] private LarchEnvironment tree;
        [SerializeField] private TreeLaboratoryRun runner;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private Transform explorationRig;
        [SerializeField] private Transform entry;
        [SerializeField] private GameObject[] terrains;
        [SerializeField] private ViewState[] views;

        private bool diagnostics;
        private int terrainIndex;
        private int windIndex;

        public void Configure(LarchEnvironment subject, TreeLaboratoryRun run, TreeLaboratoryLighting environment,
            Transform rig, Transform stationEntry, GameObject[] ground, ViewState[] captureStates)
        {
            tree = subject;
            runner = run;
            lighting = environment;
            explorationRig = rig;
            entry = stationEntry;
            terrains = ground;
            views = captureStates;
        }

        private void Awake()
        {
            string[] args = Environment.GetCommandLineArgs();
            int index = Array.IndexOf(args, DiagnosticArgument);
            diagnostics = index >= 0 && index + 1 < args.Length;
            if (!diagnostics && args.Any(argument =>
                    argument.StartsWith("-evoria-", StringComparison.Ordinal) && argument.EndsWith("-lab", StringComparison.Ordinal)))
                gameObject.SetActive(false);
        }

        private void OnEnable()
        {
            runner.ViewChanged += ApplyView;
            lighting.ConditionChanged += ApplyLighting;
        }

        private void OnDisable()
        {
            runner.ViewChanged -= ApplyView;
            lighting.ConditionChanged -= ApplyLighting;
        }

        private void ApplyLighting(TreeLabCondition condition) =>
            tree.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 0.88f : 0f, diagnostics);

        private void SetTerrain(int next)
        {
            terrainIndex = next;
            for (int i = 0; i < terrains.Length; i++)
                terrains[i].SetActive(i == next);
        }

        private void ApplyView(Transform pose)
        {
            ViewState state = Array.Find(views, view => view.pose == pose);
            tree.SetSeason(state.season);
            tree.SetWind(new Vector3(state.wind * 0.94f, 0, state.wind * 0.34f));
            SetTerrain(state.terrain);
        }

        private void Update()
        {
            var keys = Keyboard.current;
            if (diagnostics || keys == null)
                return;
            if (keys.lKey.wasPressedThisFrame)
            {
                var controller = explorationRig.GetComponent<CharacterController>();
                controller.enabled = false;
                explorationRig.SetPositionAndRotation(entry.position, entry.rotation);
                controller.enabled = true;
            }
            if (keys.jKey.wasPressedThisFrame)
                tree.SetSeason((LarchSeason)(((int)tree.Season + 1) % 4));
            if (keys.kKey.wasPressedThisFrame)
            {
                windIndex = (windIndex + 1) % 3;
                float speed = windIndex == 1 ? 4f : windIndex == 2 ? 14f : 0f;
                tree.SetWind(new Vector3(speed, 0f, speed * 0.28f));
            }
            if (keys.hKey.wasPressedThisFrame)
                SetTerrain((terrainIndex + 1) % terrains.Length);
        }

        private void Start()
        {
            if (!diagnostics)
                return;
            string[] args = Environment.GetCommandLineArgs();
            string folder = args[Array.IndexOf(args, DiagnosticArgument) + 1];
            Directory.CreateDirectory(folder);
            var lod = tree.GetComponent<LODGroup>();
            var nodes = tree.GetComponentsInChildren<Transform>();
            var bone = nodes.First(item => item.name.StartsWith("SprayJoint_", StringComparison.Ordinal));
            var collar = nodes.Single(item => item.name == "Anchor_Ground");
            var root = nodes.Single(item => item.name == "Anchor_LarchRoot");
            var origin = collar.position;
            Quaternion rest = bone.rotation;
            float gentle = BendAt(4f, 3.2f);
            float strong = BendAt(14f, 3.2f);
            tree.SetWind(Vector3.zero);
            tree.EvaluateWind(4f);
            float returned = Quaternion.Angle(rest, bone.rotation);
            float drift = Vector3.Distance(origin, collar.position);
            tree.SetSeason(LarchSeason.Winter);
            bool winter = lod.GetLODs().All(level => level.renderers
                .Where(renderer => renderer.name.Contains("Needles") || renderer.name.Contains("Sprays"))
                .All(renderer => renderer.forceRenderingOff));
            tree.SetSeason(LarchSeason.Spring);
            bool spring = tree.GetComponentsInChildren<Transform>().Any(node => node.name == "SpringCone");
            tree.SetSeason(LarchSeason.Summer);

            var contacts = new string[terrains.Length];
            for (int i = 0; i < terrains.Length; i++)
            {
                SetTerrain(i);
                Physics.SyncTransforms();
                var ground = terrains[i].GetComponent<Collider>();
                bool center = ground.Raycast(new Ray(origin + Vector3.up * 2f, Vector3.down), out var centerHit, 4f);
                bool edge = ground.Raycast(new Ray(root.position + Vector3.up * 2f, Vector3.down), out var rootHit, 4f);
                contacts[i] = FormattableString.Invariant(
                    $"{terrains[i].name}: center hit={center}, {centerHit.point.y - origin.y:F3} m; terrain at root axis hit={edge}, {rootHit.point.y - root.position.y:F3} m");
            }
            SetTerrain(0);
            string summary = FormattableString.Invariant(
                $"Spray rotation at 4 m/s {gentle:F3} degrees; at 14 m/s {strong:F3} degrees\nRest residual {returned:F3} degrees; collar drift {drift:F6} m\nWinter needles hidden across LODs: {winter}; spring cone enabled: {spring}\n");
            File.WriteAllText(Path.Combine(folder, "LarchChecks.txt"), summary + string.Join("\n", contacts) + "\n");
            if (strong <= gentle || gentle < 0.01f || returned > 0.01f || drift > 0.001f || !winter || !spring)
                Debug.LogError("Larch wind or season validation failed.");

            float BendAt(float speed, float time)
            {
                tree.SetWind(new Vector3(speed, 0f, speed * 0.28f));
                tree.EvaluateWind(time);
                return Quaternion.Angle(rest, bone.rotation);
            }
        }
    }
}
