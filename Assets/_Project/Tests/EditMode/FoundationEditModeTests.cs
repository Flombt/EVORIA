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
    public sealed class FoundationEditModeTests
    {
        private const string ScenePath = "Assets/_Project/Scenes/L_FirstValley.unity";

        [Test]
        public void UsesHdrpAndReproducibleProjectSettings()
        {
            var hdrp = GraphicsSettings.defaultRenderPipeline as HDRenderPipelineAsset;
            Assert.That(hdrp, Is.Not.Null);
            Assert.That(hdrp.currentPlatformRenderPipelineSettings.supportRayTracing, Is.False);
            Assert.That(hdrp.currentPlatformRenderPipelineSettings.supportVolumetrics, Is.True);
            Assert.That(GraphicsSettings.currentRenderPipeline, Is.SameAs(hdrp));
            Assert.That(PlayerSettings.colorSpace, Is.EqualTo(ColorSpace.Linear));
            Assert.That(EditorSettings.serializationMode, Is.EqualTo(SerializationMode.ForceText));
            Assert.That(PlayerSettings.GetGraphicsAPIs(BuildTarget.StandaloneWindows64), Is.EqualTo(new[] { GraphicsDeviceType.Direct3D12 }));
        }

        [Test]
        public void OpensTheStartupSceneWithIntactReferences()
        {
            Assert.That(EditorBuildSettings.scenes.Where(entry => entry.enabled).Select(entry => entry.path), Is.EqualTo(new[] { ScenePath }));
            Assert.That(AssetDatabase.LoadAssetAtPath<SceneAsset>(ScenePath), Is.Not.Null);
            var scene = SceneManager.GetSceneByPath(ScenePath);
            bool openedForTest = !scene.IsValid() || !scene.isLoaded;
            if (openedForTest)
                scene = EditorSceneManager.OpenScene(ScenePath, OpenSceneMode.Additive);

            try
            {
                GameObject[] roots = scene.GetRootGameObjects();
                foreach (var transform in roots.SelectMany(root => root.GetComponentsInChildren<Transform>(true)))
                    Assert.That(GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(transform.gameObject), Is.Zero, transform.name);

                var rig = roots.SelectMany(root => root.GetComponentsInChildren<ExplorationCamera>()).Single();
                Assert.That(rig.HasLocomotion, Is.True);
                var camera = rig.GetComponentInChildren<Camera>();
                var controller = new SerializedObject(rig);
                Assert.That(controller.FindProperty("view").objectReferenceValue, Is.SameAs(camera));
                Assert.That(controller.FindProperty("settings").objectReferenceValue, Is.TypeOf<ExplorationCameraSettings>());
                Assert.That(camera.GetComponent<HDAdditionalCameraData>().antialiasing, Is.EqualTo(HDAdditionalCameraData.AntialiasingMode.TemporalAntialiasing));

                var environment = roots.Single(root => root.name == "First Valley environment");
                Assert.That(environment.GetComponentsInChildren<MeshCollider>(), Is.Not.Empty);
                var meadow = environment.GetComponentsInChildren<Transform>().Single(child => child.name == "Meadow ground cover");
                Assert.That(meadow.GetComponentsInChildren<MeshRenderer>(), Is.Not.Empty);

                var sun = roots.SelectMany(root => root.GetComponentsInChildren<Light>())
                    .Single(light => light.type == LightType.Directional && light.name == "Sun");
                Assert.That(sun.shadows, Is.EqualTo(LightShadows.Soft));
                var volume = roots.Single(root => root.name == "First Valley HDRP volume").GetComponent<Volume>();
                Assert.That(volume.isGlobal, Is.True);
                Assert.That(volume.sharedProfile.TryGet(out VisualEnvironment sky), Is.True);
                Assert.That(sky.skyType.value, Is.EqualTo(SkySettings.GetUniqueID<HDRISky>()));
                Assert.That(sky.skyAmbientMode.value, Is.EqualTo(SkyAmbientMode.Dynamic));
                Assert.That(volume.sharedProfile.TryGet(out Fog fog), Is.True);
                Assert.That(fog.enableVolumetricFog.value, Is.True);
                Assert.That(volume.sharedProfile.TryGet(out Tonemapping tonemapping), Is.True);
                Assert.That(tonemapping.mode.value, Is.EqualTo(TonemappingMode.ACES));
            }
            finally
            {
                if (openedForTest)
                    EditorSceneManager.CloseScene(scene, true);
            }
        }
    }
}
