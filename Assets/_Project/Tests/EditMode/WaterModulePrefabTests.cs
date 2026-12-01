using System.Linq;
using Evoria.Exploration;
using NUnit.Framework;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;

namespace Evoria.Tests
{
    /// <summary>Modules d'eau du pack 3D (assets 69 à 76) construits par EVORIA/Water.</summary>
    public sealed class WaterModulePrefabTests
    {
        private const string Prefabs = "Assets/_Project/Environment/Water/Prefabs/";

        private static readonly string[] Modules =
        {
            "Water_69_StreamStraight", "Water_70_StreamBend45", "Water_71_StreamRiffle", "Water_72_StreamBoulderEddy",
            "Water_73_Waterfall4m", "Water_74_WaterfallSteps", "Water_75_PoolCalm", "Water_76_SectionStreamWaterfallPool"
        };

        private Scene scene;

        [SetUp]
        public void OpenPreview() => scene = EditorSceneManager.NewPreviewScene();

        [TearDown]
        public void ClosePreview() => EditorSceneManager.ClosePreviewScene(scene);

        private GameObject Place(string name)
        {
            var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(Prefabs + name + ".prefab");
            Assert.That(prefab, Is.Not.Null, name);
            var instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
            instance.transform.SetPositionAndRotation(new Vector3(3f, 2f, -5f), Quaternion.Euler(0f, 23f, 0f));
            Physics.SyncTransforms();
            return instance;
        }

        private static Transform Node(GameObject instance, string name) =>
            instance.GetComponentsInChildren<Transform>(true).Single(node => node.name == name);

        [TestCaseSource(nameof(Modules))]
        public void ModuleKeepsSolidWaterAndFoamLayers(string name)
        {
            var instance = Place(name);
            var nodes = instance.GetComponentsInChildren<Transform>(true);
            foreach (var node in nodes)
                Assert.That(GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(node.gameObject), Is.Zero, node.name);

            var lodGroup = instance.GetComponent<LODGroup>();
            Assert.That(lodGroup, Is.Not.Null);
            Assert.That(lodGroup.lodCount, Is.EqualTo(3));
            foreach (var level in lodGroup.GetLODs())
                Assert.That(level.renderers, Is.Not.Empty);

            var colliders = instance.GetComponentsInChildren<Collider>(true);
            Assert.That(colliders.Length, Is.EqualTo(1), "Seul le sol porte une collision.");
            Assert.That(colliders[0].name, Does.EndWith("_solide_LOD0"));
            Assert.That(colliders[0].GetComponent<FootstepSurface>(), Is.Not.Null);

            foreach (var renderer in instance.GetComponentsInChildren<MeshRenderer>(true))
            {
                Assert.That(renderer.sharedMaterials, Is.Not.Empty, renderer.name);
                foreach (var material in renderer.sharedMaterials)
                {
                    Assert.That(material, Is.Not.Null, renderer.name);
                    Assert.That(material.shader.name, Is.EqualTo("HDRP/Lit"), material.name);
                }
            }

            var water = nodes.Single(node => node.name.EndsWith("_eau")).GetComponent<MeshRenderer>();
            Assert.That(water.shadowCastingMode, Is.EqualTo(ShadowCastingMode.Off));
            Assert.That(water.sharedMaterials.All(material => material.GetFloat("_SurfaceType") == 1f), Is.True,
                "Toutes les surfaces d'eau sont transparentes.");
            Assert.That(water.sharedMaterials.Any(material => material.GetFloat("_Ior") > 1.33f && material.GetFloat("_Ior") < 1.34f));

            Assert.That(nodes.Count(node => node.name == "raccord_amont"), Is.EqualTo(1));
            Assert.That(nodes.Count(node => node.name == "raccord_aval"), Is.EqualTo(1));
            Assert.That(instance.GetComponent<LocomotionWater>(), Is.Not.Null);
        }

        [TestCase("Water_69_StreamStraight", 8f, 0f)]
        [TestCase("Water_71_StreamRiffle", 8f, .5f)]
        [TestCase("Water_73_Waterfall4m", 14f, 4f)]
        [TestCase("Water_74_WaterfallSteps", 8f, 1.5f)]
        [TestCase("Water_75_PoolCalm", 16f, 0f)]
        [TestCase("Water_76_SectionStreamWaterfallPool", 38f, 4f)]
        public void ConnectorsMatchTheModuleLengthAndRise(string name, float length, float rise)
        {
            var instance = Place(name);
            Vector3 upstream = Node(instance, "raccord_amont").position;
            Vector3 downstream = Node(instance, "raccord_aval").position;
            Assert.That(Vector3.ProjectOnPlane(upstream - downstream, Vector3.up).magnitude, Is.EqualTo(length).Within(.02f));
            Assert.That(upstream.y - downstream.y, Is.EqualTo(rise).Within(.02f));
        }

        [Test]
        public void StreamWaterIsFortyCentimetresBelowTheBank()
        {
            var instance = Place("Water_69_StreamStraight");
            Vector3 upstream = Node(instance, "raccord_amont").position;
            Vector3 downstream = Node(instance, "raccord_aval").position;
            Vector3 middle = (upstream + downstream) * .5f;
            var water = instance.GetComponent<LocomotionWater>();
            Assert.That(water.TryGetHeight(middle, out float height), Is.True);
            Assert.That(middle.y - height, Is.EqualTo(.40f).Within(.03f));
            Assert.That(water.TryGetHeight(middle + instance.transform.right * 4.4f, out _), Is.False, "Pas d'eau sur la berge.");
        }

        [Test]
        public void WaterfallSeparatesPoolAndUpstreamReachAndCarriesItsEffects()
        {
            var instance = Place("Water_73_Waterfall4m");
            var water = instance.GetComponent<LocomotionWater>();
            Transform impact = Node(instance, "emetteur_embruns_impact");
            Assert.That(water.TryGetHeight(impact.position + Vector3.up * .05f, out float pool), Is.True);
            Assert.That(pool, Is.EqualTo(impact.position.y).Within(.03f), "Le pied de chute lit la cuvette, pas le bief amont.");

            Vector3 upstream = Node(instance, "raccord_amont").position;
            Vector3 downstream = Node(instance, "raccord_aval").position;
            Vector3 intoReach = upstream + Vector3.ProjectOnPlane(downstream - upstream, Vector3.up).normalized * 1f;
            Assert.That(water.TryGetHeight(intoReach, out float reach), Is.True);
            Assert.That(upstream.y - reach, Is.EqualTo(.40f).Within(.05f));

            Assert.That(Node(instance, "emetteur_brume_pied").GetComponentInChildren<LocalVolumetricFog>(), Is.Not.Null);
            Assert.That(impact.GetComponentInChildren<ParticleSystem>(), Is.Not.Null);
            var audio = Node(instance, "source_son_cascade").GetComponent<AudioSource>();
            Assert.That(audio, Is.Not.Null);
            Assert.That(audio.clip, Is.Not.Null);
            Assert.That(audio.loop && audio.playOnAwake, Is.True);
            Assert.That(audio.spatialBlend, Is.EqualTo(1f));
        }
    }
}
