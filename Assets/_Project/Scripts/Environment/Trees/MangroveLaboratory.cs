using System;
using System.Collections;
using System.IO;
using UnityEngine;
using UnityEngine.InputSystem;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class MangroveLaboratory : MonoBehaviour
    {
        [Serializable]
        public struct PoseState
        {
            public Transform pose;
            public int tide;
            public Vector3 wind;
            public float rain;
            public float saltStress;
            public MangrovePhenology phenology;
        }

        [SerializeField] private MangroveEnvironment specimen;
        [SerializeField] private TreeLaboratoryRun runner;
        [SerializeField] private Transform waterPlane;
        [SerializeField] private float[] waterLevels;
        [SerializeField] private Transform explorationRig;
        [SerializeField] private Transform entrance;
        [SerializeField] private Transform spray;
        [SerializeField] private Transform anchored;
        [SerializeField] private SkinnedMeshRenderer structuralMesh;
        [SerializeField] private PoseState[] views;

        private int currentTide = 0;

        public void Configure(MangroveEnvironment tree, TreeLaboratoryRun diagnostics, Transform surface, float[] tides,
            Transform rig, Transform arrival, Transform representativeSpray, Transform stationaryAxis,
            SkinnedMeshRenderer solid, PoseState[] states)
        {
            specimen = tree;
            runner = diagnostics;
            waterPlane = surface;
            waterLevels = tides;
            explorationRig = rig;
            entrance = arrival;
            spray = representativeSpray;
            anchored = stationaryAxis;
            structuralMesh = solid;
            views = states;
        }

        private void OnEnable()
        {
            if (runner != null)
                runner.ViewChanged += ApplyPose;
        }

        private void OnDisable()
        {
            if (runner != null)
                runner.ViewChanged -= ApplyPose;
        }

        private void Update()
        {
            var keyboard = Keyboard.current;
            if (keyboard == null)
                return;
            if (keyboard.f12Key.wasPressedThisFrame)
                MoveToStation();
            if (keyboard.f11Key.wasPressedThisFrame)
                ApplyTide((currentTide + 1) % waterLevels.Length, false);
        }

        private void MoveToStation()
        {
            var controller = explorationRig.GetComponent<CharacterController>();
            bool activateController = controller != null && controller.enabled;
            if (activateController)
                controller.enabled = false;
            explorationRig.SetPositionAndRotation(entrance.position, entrance.rotation);
            if (activateController)
                controller.enabled = true;
        }

        private void ApplyPose(Transform pose)
        {
            foreach (PoseState state in views)
            {
                if (state.pose != pose)
                    continue;
                ApplyTide(state.tide, true);
                specimen.SetSurfaceWetness(state.rain, true);
                specimen.SetSalinityStress(state.saltStress);
                specimen.SetWind(state.wind, true);
                specimen.SetPhenology(state.phenology);
                return;
            }
            specimen.SetWind(Vector3.zero, true);
            specimen.SetSurfaceWetness(0f, true);
            specimen.SetSalinityStress(0f);
            specimen.SetPhenology(MangrovePhenology.Propagules);
            ApplyTide(0, true);
        }

        private void ApplyTide(int index, bool immediately)
        {
            currentTide = index;
            Vector3 location = waterPlane.localPosition;
            location.y = waterLevels[index];
            waterPlane.localPosition = location;
            specimen.SetTideLevel(waterPlane.position.y, immediately);
        }

        private IEnumerator Start()
        {
            ApplyTide(currentTide, false);
            if (!Debug.isDebugBuild)
                yield break;
            string[] args = Environment.GetCommandLineArgs();
            int index = Array.IndexOf(args, "-evoria-mangrove-wind-audit");
            if (index < 0 || index + 1 >= args.Length)
                yield break;

            Application.runInBackground = true;
            string output = Path.GetFullPath(args[index + 1]);
            Directory.CreateDirectory(output);
            MoveToStation();
            yield return null;

            var scratch = new Mesh();
            structuralMesh.BakeMesh(scratch);
            Vector3[] atRest = scratch.vertices;
            Vector3 reference = anchored.position;
            Quaternion rest = spray.rotation;
            float weak = 0f, strong = 0f, drift = 0f;
            specimen.SetWind(new Vector3(2.8f, 0, 1.3f), true);
            for (float end = Time.unscaledTime + 1.7f; Time.unscaledTime < end;)
            {
                weak = Mathf.Max(weak, Quaternion.Angle(rest, spray.rotation));
                drift = Mathf.Max(drift, Vector3.Distance(reference, anchored.position));
                yield return null;
            }
            specimen.SetWind(new Vector3(15f, 0, 5.4f));
            for (float end = Time.unscaledTime + 2.4f; Time.unscaledTime < end;)
            {
                strong = Mathf.Max(strong, Quaternion.Angle(rest, spray.rotation));
                drift = Mathf.Max(drift, Vector3.Distance(reference, anchored.position));
                yield return null;
            }
            structuralMesh.BakeMesh(scratch);
            Vector3[] flexed = scratch.vertices;
            float belowArch = 0f;
            int fixedVertices = 0;
            Transform meshSpace = structuralMesh.transform;
            float ground = specimen.transform.position.y;
            for (int i = 0; i < atRest.Length; i++)
            {
                Vector3 original = meshSpace.TransformPoint(atRest[i]);
                if (original.y - ground >= 3.5f)
                    continue;
                belowArch = Mathf.Max(belowArch, Vector3.Distance(original, meshSpace.TransformPoint(flexed[i])));
                fixedVertices++;
            }
            specimen.SetWind(Vector3.zero);
            yield return new WaitForSecondsRealtime(2.7f);
            float after = Quaternion.Angle(rest, spray.rotation);
            Destroy(scratch);
            bool passed = weak > 0.05f && strong > weak && after < 0.03f && drift < 0.001f && belowArch < 0.001f && fixedVertices > 0;
            string result = FormattableString.Invariant(
                $"Wind audit | pass={passed} | weak peak={weak:F4}° | gust peak={strong:F4}° | return={after:F4}° | anchor drift={drift:F6} m | fixed vertices={fixedVertices} | max drift below 3.5 m={belowArch:F6} m");
            File.WriteAllText(Path.Combine(output, "WindAudit.txt"), result + "\n");
            Debug.Log(result);
            Application.Quit(passed ? 0 : 2);
        }
    }
}
