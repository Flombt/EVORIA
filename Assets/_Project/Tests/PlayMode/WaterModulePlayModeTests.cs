#if UNITY_EDITOR
using System.Collections;
using System.Linq;
using Evoria.Exploration;
using NUnit.Framework;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Evoria.Tests
{
    /// <summary>Comportement en Play des modules d'eau du pack 3D (assets 69 à 76).</summary>
    public sealed class WaterModulePlayModeTests
    {
        private const string Waterfall = "Assets/_Project/Environment/Water/Prefabs/Water_73_Waterfall4m.prefab";
        private const string Laboratory = "Assets/_Project/Scenes/WaterLaboratory.unity";
        private static readonly int BaseColorMapST = Shader.PropertyToID("_BaseColorMap_ST");

        private float previousCaptureDelta;

        [SetUp]
        public void FixTime()
        {
            previousCaptureDelta = Time.captureDeltaTime;
            Time.captureDeltaTime = 1f / 60f;
        }

        [TearDown]
        public void RestoreTime() => Time.captureDeltaTime = previousCaptureDelta;

        [UnityTest]
        public IEnumerator WaterfallScrollsItsWaterAndPlaysItsEffects()
        {
            var previous = SceneManager.GetActiveScene();
            var fixture = SceneManager.CreateScene("Water flow fixture");
            SceneManager.SetActiveScene(fixture);
            try
            {
                var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(Waterfall);
                Assert.That(prefab, Is.Not.Null);
                var module = Object.Instantiate(prefab);
                yield return null;

                var water = module.GetComponentsInChildren<MeshRenderer>().Single(renderer => renderer.name.EndsWith("_eau"));
                float[] Offsets()
                {
                    var block = new MaterialPropertyBlock();
                    return Enumerable.Range(0, water.sharedMaterials.Length).Select(index =>
                    {
                        water.GetPropertyBlock(block, index);
                        return block.GetVector(BaseColorMapST).w;
                    }).ToArray();
                }

                float[] before = Offsets();
                for (int i = 0; i < 20; i++)
                    yield return null;
                float[] after = Offsets();
                for (int index = 0; index < before.Length; index++)
                    Assert.That(Mathf.Abs(after[index] - before[index]), Is.GreaterThan(1e-4f),
                        $"La surface {water.sharedMaterials[index].name} doit défiler dans le sens du courant.");

                var spray = module.GetComponentsInChildren<ParticleSystem>().Single();
                Assert.That(spray.isPlaying, Is.True);
                Assert.That(spray.particleCount, Is.GreaterThan(0));
                Assert.That(module.GetComponent<LocomotionWater>().TryGetHeight(spray.transform.position + Vector3.up * .05f, out _), Is.True);
            }
            finally
            {
                if (previous.IsValid() && previous.isLoaded)
                    SceneManager.SetActiveScene(previous);
            }
            yield return SceneManager.UnloadSceneAsync(fixture);
        }

        [UnityTest]
        public IEnumerator LaboratoryRunsWithAllModulesAndTheExplorationRig()
        {
            var operation = EditorSceneManager.LoadSceneAsyncInPlayMode(Laboratory, new LoadSceneParameters(LoadSceneMode.Additive));
            yield return operation;
            var lab = SceneManager.GetSceneByPath(Laboratory);
            Assert.That(lab.isLoaded, Is.True);
            for (int i = 0; i < 30; i++)
                yield return null;

            var roots = lab.GetRootGameObjects();
            Assert.That(roots.SelectMany(root => root.GetComponentsInChildren<LocomotionWater>()).Count(), Is.EqualTo(8));
            Assert.That(roots.SelectMany(root => root.GetComponentsInChildren<ExplorationCamera>()).Count(), Is.EqualTo(1));
            yield return SceneManager.UnloadSceneAsync(lab);
        }
    }
}
#endif
