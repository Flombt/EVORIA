using System;
using System.Collections;
using System.IO;
using UnityEngine;
using UnityEngine.InputSystem;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class BaobabLabControls : MonoBehaviour
    {
        [SerializeField] private BaobabEnvironment tree;
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private Transform rig;
        [SerializeField] private Transform viewpoint;
        private int windPreset;
        private bool diagnostics;

        public void Configure(BaobabEnvironment subject, TreeLaboratoryLighting scenario, Transform exploration, Transform view)
        {
            tree = subject;
            lighting = scenario;
            rig = exploration;
            viewpoint = view;
        }

        private void OnEnable() => lighting.ConditionChanged += ApplyWetness;
        private void OnDisable() => lighting.ConditionChanged -= ApplyWetness;

        private void ApplyWetness(TreeLabCondition condition) =>
            tree.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 0.9f : 0f, immediate: diagnostics);

        private IEnumerator Start()
        {
            string[] args = Environment.GetCommandLineArgs();
            int index = Array.IndexOf(args, "-evoria-baobab-lab");
            diagnostics = index >= 0 && index + 1 < args.Length;
            if (!diagnostics)
                yield break;
            int season = Array.IndexOf(args, "-baobab-season");
            if (season >= 0 && season + 1 < args.Length && Enum.TryParse(args[season + 1], true, out BaobabSeason state))
                tree.SetSeason(state);
            if (Array.IndexOf(args, "-baobab-wind-check") >= 0)
                yield return VerifyWind(args[index + 1]);
        }

        private void Update()
        {
            if (diagnostics || Keyboard.current == null)
                return;
            if (viewpoint != null && Keyboard.current.f10Key.wasPressedThisFrame)
            {
                var body = rig.GetComponent<CharacterController>();
                bool restore = body != null && body.enabled;
                if (restore)
                    body.enabled = false;
                rig.SetPositionAndRotation(viewpoint.position, viewpoint.rotation);
                if (restore)
                    body.enabled = true;
            }

            if ((rig.position - tree.transform.position).sqrMagnitude > 55f * 55f)
                return;
            if (Keyboard.current.bKey.wasPressedThisFrame)
                tree.SetSeason((BaobabSeason)(((int)tree.Season + 1) % 4));
            if (Keyboard.current.nKey.wasPressedThisFrame)
            {
                windPreset = (windPreset + 1) % 3;
                tree.SetWind(Vector3.right * (windPreset == 0 ? 0 : windPreset == 1 ? 4 : 14));
            }
        }

        private IEnumerator VerifyWind(string directory)
        {
            Transform anchor = null;
            Transform fork = null;
            foreach (Transform part in tree.GetComponentsInChildren<Transform>(true))
            {
                if (part.name == "Wind_Anchored")
                    anchor = part;
                if (part.name == "Wind_EastInner")
                    fork = part;
            }
            if (anchor == null || fork == null)
                throw new InvalidOperationException("Missing baobab wind joints.");
            Vector3 stable = anchor.position;
            Quaternion rest = fork.localRotation;
            var skin = Array.Find(tree.GetComponentsInChildren<SkinnedMeshRenderer>(true),
                renderer => renderer.name == "Baobab_Foliage_0_LOD0");
            if (skin == null)
                throw new InvalidOperationException("Missing the baobab wind test foliage.");
            var sample = new Mesh();
            skin.BakeMesh(sample);
            Vector3[] before = sample.vertices;
            tree.SetWind(Vector3.right * 14f);
            yield return new WaitForSecondsRealtime(1.25f);
            skin.BakeMesh(sample);
            Vector3[] after = sample.vertices;
            float travel = 0;
            for (int i = 0; i < before.Length; i += 127)
                travel = Mathf.Max(travel, Vector3.Distance(before[i], after[i]));
            Destroy(sample);
            float bend = Quaternion.Angle(rest, fork.localRotation);
            float drift = Vector3.Distance(stable, anchor.position);
            tree.SetWind(Vector3.zero);
            yield return new WaitForSecondsRealtime(2.1f);
            float residual = Quaternion.Angle(rest, fork.localRotation);
            string report = FormattableString.Invariant(
                $"Wind=14 m/s\nJoint bend={bend:F4} deg\nFoliage sample travel={travel:F4} m\nAnchor drift={drift:F6} m\nRest residual={residual:F4} deg\n");
            Directory.CreateDirectory(directory);
            File.WriteAllText(Path.Combine(directory, "BaobabWind.txt"), report);
            if (bend < 0.02f || travel < 0.005f || drift > 0.002f || residual > 0.1f)
                Debug.LogError("Baobab wind acceptance check failed. " + report);
        }
    }
}
