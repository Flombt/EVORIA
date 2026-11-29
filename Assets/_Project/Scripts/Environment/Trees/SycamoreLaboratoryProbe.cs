using System;
using System.Collections;
using System.Globalization;
using System.IO;
using System.Linq;
using UnityEngine;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class SycamoreLaboratoryProbe : MonoBehaviour
    {
        [Serializable]
        public struct ViewState
        {
            public Transform pose;
            public SycamoreSeason season;
            public Vector3 wind;
        }

        [SerializeField] private SycamoreEnvironment tree;
        [SerializeField] private TreeLaboratoryRun runner;
        [SerializeField] private ViewState[] views;
        [SerializeField] private GameObject fallingSamaras;

        public void Configure(SycamoreEnvironment environment, TreeLaboratoryRun laboratoryRunner, ViewState[] state, GameObject rotor)
        {
            tree = environment;
            runner = laboratoryRunner;
            views = state;
            fallingSamaras = rotor;
        }

        private void OnEnable() => runner.ViewChanged += Prepare;
        private void OnDisable() => runner.ViewChanged -= Prepare;

        private void Awake()
        {
            int ultra = Array.IndexOf(QualitySettings.names, "Ultra");
            if (Debug.isDebugBuild && ultra >= 0)
                QualitySettings.SetQualityLevel(ultra, true);
        }

        private void Prepare(Transform pose)
        {
            foreach (var state in views)
            {
                if (state.pose != pose)
                    continue;
                tree.SetSeason(state.season);
                tree.SetWind(state.wind);
                return;
            }
            tree.SetSeason(SycamoreSeason.Summer);
            tree.SetWind(Vector3.zero);
        }

        private IEnumerator Start()
        {
            string[] args = Environment.GetCommandLineArgs();
            int output = Array.IndexOf(args, "-evoria-sycamore-effects");
            if (!Debug.isDebugBuild || output < 0 || output + 1 >= args.Length)
                yield break;
            Application.runInBackground = true;
            string directory = Path.GetFullPath(args[output + 1]);
            Directory.CreateDirectory(directory);

            var nodes = tree.GetComponentsInChildren<Transform>(true);
            var baseJoint = nodes.Single(t => t.name == "Wind_Anchored");
            var twigs = nodes.Where(t => t.name.StartsWith("Wind_Spray_", StringComparison.Ordinal)).ToArray();
            var rest = twigs.Select(t => t.localRotation).ToArray();
            Vector3 anchor = baseJoint.position;
            float GreatestBend() => twigs.Select((t, i) => Quaternion.Angle(t.localRotation, rest[i])).Max();

            tree.SetWind(new Vector3(3.2f, 0, 1.25f));
            yield return new WaitForSecondsRealtime(0.32f);
            float mild = GreatestBend();
            tree.SetWind(new Vector3(14f, 0, 3.8f));
            yield return new WaitForSecondsRealtime(0.71f);
            float strong = GreatestBend();
            float anchorShift = (baseJoint.position - anchor).magnitude;
            tree.SetWind(Vector3.zero);
            yield return new WaitForSecondsRealtime(0.76f);
            float settled = GreatestBend();

            tree.SetSurfaceWetness(1f);
            yield return new WaitForSecondsRealtime(0.39f);
            float absorbed = tree.SurfaceWetness;
            tree.SetSurfaceWetness(1f, immediate: true);
            tree.SetSurfaceWetness(0f);
            yield return new WaitForSecondsRealtime(0.39f);
            float drying = tree.SurfaceWetness;
            tree.SetSurfaceWetness(0f, immediate: true);

            Transform flowers = nodes.Single(t => t.name == "Maple_SpringFlowers");
            Transform summer = nodes.Single(t => t.name == "Maple_SummerSamaras");
            Transform autumn = nodes.Single(t => t.name == "Maple_AutumnSamaras");
            Transform buds = nodes.Single(t => t.name == "Maple_WinterBuds");
            bool Stages(bool flower, bool fresh, bool dry, bool dormant) =>
                flowers.gameObject.activeSelf == flower && summer.gameObject.activeSelf == fresh &&
                autumn.gameObject.activeSelf == dry && buds.gameObject.activeSelf == dormant;
            tree.SetSeason(SycamoreSeason.Spring);
            bool spring = Stages(true, false, false, false);
            tree.SetSeason(SycamoreSeason.Autumn);
            bool fall = Stages(false, false, true, false);
            tree.SetSeason(SycamoreSeason.Winter);
            bool winter = Stages(false, false, false, true) &&
                tree.GetComponentsInChildren<Renderer>().Where(r => r.name.StartsWith("Maple_Blade_", StringComparison.Ordinal) ||
                    r.name.StartsWith("Maple_Spray_", StringComparison.Ordinal)).All(r => r.forceRenderingOff);
            tree.SetSeason(SycamoreSeason.Summer);
            bool lush = Stages(false, true, false, false);

            var rotor = Instantiate(fallingSamaras);
            Animation animation = rotor.GetComponent<Animation>();
            var wing = rotor.transform.Find("Rotor");
            Vector3 first = wing.localPosition;
            Quaternion initial = wing.localRotation;
            yield return new WaitForSecondsRealtime(0.37f);
            float spin = Quaternion.Angle(wing.localRotation, initial);
            float descent = first.y - wing.localPosition.y;
            yield return new WaitForSecondsRealtime(2.06f);
            float landing = wing.localPosition.y;
            bool pass = mild > 0.05f && strong > mild && anchorShift < 0.001f && settled < 0.04f &&
                absorbed > 0 && absorbed < 0.5f && drying > 0.6f && drying < 1 &&
                spring && fall && winter && lush && spin > 5 && descent > 0.05f && Mathf.Abs(landing - 0.012f) < 0.01f;

            string result = string.Format(CultureInfo.InvariantCulture,
                "wind mild={0:F3} deg, strong={1:F3} deg, settled={2:F3} deg, anchor drift={3:F6} m\n" +
                "wetting={4:F3}, drying={5:F3}\n" +
                "spring={6}, summer={7}, autumn={8}, winter bare={9}\n" +
                "samara rotated={10:F2} deg, descended={11:F3} m, landing={12:F3} m, legacy clip={13}\npassed={14}\n",
                mild, strong, settled, anchorShift, absorbed, drying, spring, lush, fall, winter, spin, descent, landing, animation.clip.name, pass);
            File.WriteAllText(Path.Combine(directory, "EnvironmentChecks.txt"), result);
            Debug.Log(result);
            Application.Quit(pass ? 0 : 1);
        }
    }
}
