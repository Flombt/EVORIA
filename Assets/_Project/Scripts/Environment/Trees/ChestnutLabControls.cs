using System;
using System.Collections;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.InputSystem;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class ChestnutLabControls : MonoBehaviour
    {
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private ChestnutEnvironment tree;
        [SerializeField] private TreeLaboratoryRun review;
        [SerializeField] private Transform flowering;
        [SerializeField] private Transform autumn;
        [SerializeField] private Transform winter;
        [SerializeField] private Transform explorationEntry;
        [SerializeField] private CharacterController explorer;

        public void Configure(TreeLaboratoryLighting laboratory, ChestnutEnvironment chestnut, TreeLaboratoryRun diagnostics,
            Transform flowerView, Transform autumnView, Transform winterView, CharacterController body, Transform entry)
        {
            lighting = laboratory;
            tree = chestnut;
            review = diagnostics;
            flowering = flowerView;
            autumn = autumnView;
            winter = winterView;
            explorer = body;
            explorationEntry = entry;
        }

        private void OnEnable()
        {
            if (lighting != null) lighting.ConditionChanged += SetWetness;
            if (review != null) review.ViewChanged += SetReviewSeason;
        }

        private void OnDisable()
        {
            if (lighting != null) lighting.ConditionChanged -= SetWetness;
            if (review != null) review.ViewChanged -= SetReviewSeason;
        }

        private bool capturedPose;

        private void SetWetness(TreeLabCondition condition)
        {
            tree.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 1f : 0f, immediate: capturedPose);
            capturedPose = false;
        }

        private void SetReviewSeason(Transform pose)
        {
            capturedPose = true;
            tree.SetSeason(pose == flowering ? ChestnutSeason.Flowering
                : pose == autumn ? ChestnutSeason.Ripening
                : pose == winter ? ChestnutSeason.Winter : ChestnutSeason.LateSummer);
        }

        private void Update()
        {
            var keys = Keyboard.current;
            if (keys == null || tree == null)
                return;
            if (keys.ctrlKey.isPressed && keys.cKey.wasPressedThisFrame && explorer != null)
            {
                explorer.enabled = false;
                explorer.transform.SetPositionAndRotation(explorationEntry.position, explorationEntry.rotation);
                explorer.enabled = true;
            }
            if (!keys.altKey.isPressed)
                return;
            if (keys.digit1Key.wasPressedThisFrame) tree.SetSeason(ChestnutSeason.Flowering);
            if (keys.digit2Key.wasPressedThisFrame) tree.SetSeason(ChestnutSeason.LateSummer);
            if (keys.digit3Key.wasPressedThisFrame) tree.SetSeason(ChestnutSeason.Ripening);
            if (keys.digit4Key.wasPressedThisFrame) tree.SetSeason(ChestnutSeason.Winter);
            if (keys.digit5Key.wasPressedThisFrame) tree.SetSeason(ChestnutSeason.SnowCompatibility);
            if (keys.digit6Key.wasPressedThisFrame) tree.SetWind(new Vector3(3f, 0f, 1.6f));
            if (keys.digit7Key.wasPressedThisFrame) tree.SetWind(new Vector3(13f, 0f, 5.2f));
            if (keys.digit8Key.wasPressedThisFrame) tree.SetWind(Vector3.zero);
        }

        private IEnumerator Start()
        {
            if (!Debug.isDebugBuild || tree == null)
                yield break;
            string[] args = Environment.GetCommandLineArgs();
            int output = Array.IndexOf(args, "-evoria-chestnut-wind");
            if (output < 0 || output + 1 >= args.Length)
                yield break;
            string folder = Path.GetFullPath(args[output + 1]);
            Directory.CreateDirectory(folder);
            Application.runInBackground = true;
            if (explorer != null)
            {
                explorer.enabled = false;
                explorer.transform.SetPositionAndRotation(explorationEntry.position, explorationEntry.rotation);
                explorer.enabled = true;
            }

            Transform[] axes = tree.GetComponentsInChildren<Transform>(true);
            Transform anchor = axes.Single(axis => axis.name == "Wind_Anchored");
            Transform bough = axes.Single(axis => axis.name == "Wind_Bough_WestFork");
            Transform leaf = axes.Single(axis => axis.name == "Wind_Leaf_WestFork");
            Vector3 fixedOrigin = anchor.position;
            Quaternion boughRest = bough.localRotation;
            Quaternion leafRest = leaf.localRotation;
            Vector3 leafOrigin = leaf.position;
            using (var csv = new StreamWriter(Path.Combine(folder, "Wind.csv")))
            {
                csv.WriteLine("phase,velocity_mps,time_s,bough_deg,leaf_deg,leaf_origin_m,anchor_drift_m");
                foreach (var (phase, velocity, settling) in new[] { ("rest", 0, 0.5f), ("breeze", 4, 1.4f),
                             ("gust", 15, 1.4f), ("return", 0, 3.7f) })
                {
                    tree.SetWind(Vector3.right * velocity);
                    yield return new WaitForSecondsRealtime(settling);
                    float start = Time.realtimeSinceStartup;
                    do
                    {
                        yield return null;
                        csv.WriteLine(FormattableString.Invariant($"{phase},{velocity},{Time.realtimeSinceStartup - start:F5},{Quaternion.Angle(boughRest, bough.localRotation):F5},{Quaternion.Angle(leafRest, leaf.localRotation):F5},{Vector3.Distance(leafOrigin, leaf.position):F5},{Vector3.Distance(fixedOrigin, anchor.position):F6}"));
                    } while (Time.realtimeSinceStartup - start < 1f);
                }
            }
            var leafy = tree.GetComponentsInChildren<SkinnedMeshRenderer>().Where(item => item.name.StartsWith("Chestnut_Leaf_", StringComparison.Ordinal)).ToArray();
            using (var csv = new StreamWriter(Path.Combine(folder, "Phenology.csv")))
            {
                csv.WriteLine("season,leaves_visible,active_reproductive_meshes");
                foreach (ChestnutSeason season in Enum.GetValues(typeof(ChestnutSeason)))
                {
                    tree.SetSeason(season);
                    string matching = string.Join("|", axes.Where(axis => axis.name.StartsWith("Chestnut_Season_", StringComparison.Ordinal)
                        && axis.gameObject.activeInHierarchy).Select(axis => axis.name));
                    csv.WriteLine($"{season},{leafy.Count(renderer => !renderer.forceRenderingOff)},{matching}");
                }
            }
            Application.Quit();
        }
    }
}
