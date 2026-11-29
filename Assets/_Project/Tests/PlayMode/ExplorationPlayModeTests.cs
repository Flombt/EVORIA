using System.Collections;
using System.Linq;
using Evoria.Exploration;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Evoria.Tests
{
    public sealed class ExplorationPlayModeTests
    {
        private Keyboard keyboard;
        private Mouse mouse;
        private ExplorationCamera rig;
        private Scene previousScene;
        private Scene fixture;
        private float previousCaptureDelta;
        private InputSettings.UpdateMode previousInputUpdateMode;
        private InputSettings.BackgroundBehavior previousBackgroundBehavior;

        [UnitySetUp]
        public IEnumerator CreateTraversalFixture()
        {
            previousCaptureDelta = Time.captureDeltaTime;
            Time.captureDeltaTime = 1f / 60f;
            previousInputUpdateMode = InputSystem.settings.updateMode;
            previousBackgroundBehavior = InputSystem.settings.backgroundBehavior;
            InputSystem.settings.updateMode = InputSettings.UpdateMode.ProcessEventsManually;
            InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
            keyboard = InputSystem.AddDevice<Keyboard>();
            mouse = InputSystem.AddDevice<Mouse>();
            previousScene = SceneManager.GetActiveScene();
            fixture = SceneManager.CreateScene("Exploration traversal fixture");
            SceneManager.SetActiveScene(fixture);
            AddCollider("Ground", new Vector3(0f, -0.5f, 0f), new Vector3(48f, 1f, 48f));
            AddCollider("Center Obstacle", new Vector3(0f, 1.05f, 0f), new Vector3(3f, 2.1f, 2f));
            AddCollider("East Boundary", new Vector3(24f, 2f, 0f), new Vector3(0.5f, 5f, 48.5f));
            AddCollider("Ramp", new Vector3(8f, 0.2f, 1.08f), new Vector3(4f, 0.34f, 5f), -12f);
            AddCollider("Platform", new Vector3(8f, 0.45f, 6.4f), new Vector3(5f, 0.9f, 6f));

            var prefab = Resources.Load<GameObject>("ExplorationRig");
            Assert.That(prefab, Is.Not.Null);
            rig = Object.Instantiate(prefab, new Vector3(0f, 0.05f, -12f), Quaternion.identity)
                .GetComponent<ExplorationCamera>();
            Physics.SyncTransforms();
            yield return Frames(16);
        }

        [UnityTearDown]
        public IEnumerator ReleaseTraversalFixture()
        {
            Time.captureDeltaTime = previousCaptureDelta;
            if (keyboard != null)
                InputSystem.RemoveDevice(keyboard);
            if (mouse != null)
                InputSystem.RemoveDevice(mouse);
            InputSystem.settings.updateMode = previousInputUpdateMode;
            InputSystem.settings.backgroundBehavior = previousBackgroundBehavior;
            if (previousScene.IsValid() && previousScene.isLoaded)
                SceneManager.SetActiveScene(previousScene);
            if (fixture.IsValid() && fixture.isLoaded)
                yield return SceneManager.UnloadSceneAsync(fixture);
        }

        [UnityTest]
        public IEnumerator StartsAtEyeHeightAndSettlesOnGround()
        {
            Assert.That(Camera.allCamerasCount, Is.EqualTo(1));
            Assert.That(rig.GetComponentsInChildren<Renderer>(), Is.Empty);
            Assert.That(rig.transform.position.z, Is.EqualTo(-12f).Within(0.01f));
            Assert.That(rig.GetComponent<CharacterController>().isGrounded, Is.True);
            Assert.That(Camera.main.transform.localPosition.y, Is.EqualTo(1.65f).Within(0.001f));
            Assert.That(Camera.main.transform.position.y, Is.EqualTo(1.65f).Within(0.08f));

            Camera.main.aspect = 16f / 10f;
            yield return null;
            float horizontalFov = Camera.VerticalToHorizontalFieldOfView(Camera.main.fieldOfView, Camera.main.aspect);
            Assert.That(horizontalFov, Is.EqualTo(90f).Within(0.01f));
            Camera.main.ResetAspect();
        }

        [UnityTest]
        public IEnumerator MovesWithTheFourPhysicalKeyPositions()
        {
            rig.enabled = false;
            Vector3 spawn = rig.transform.position;
            SetKeys(Key.W);
            yield return DriveFrames(15);
            Assert.That(rig.transform.position.z, Is.GreaterThan(spawn.z + 0.6f));

            SetKeys(Key.S);
            yield return DriveFrames(15);
            Assert.That(rig.transform.position.z, Is.EqualTo(spawn.z).Within(0.15f));

            SetKeys(Key.D);
            yield return DriveFrames(15);
            Assert.That(rig.transform.position.x, Is.GreaterThan(spawn.x + 0.6f));

            SetKeys(Key.A);
            yield return DriveFrames(15);
            Assert.That(rig.transform.position.x, Is.EqualTo(spawn.x).Within(0.15f));

            SetKeys(Key.W, Key.D);
            yield return DriveFrames(15);
            Vector3 diagonal = rig.transform.position - spawn;
            Assert.That(diagonal.magnitude, Is.EqualTo(0.8f).Within(0.2f));
            Assert.That(diagonal.x, Is.GreaterThan(0.45f));
            Assert.That(diagonal.z, Is.GreaterThan(0.45f));
        }

        [UnityTest]
        public IEnumerator StopsAtTheCenterObstacleAndTheBoundary()
        {
            rig.enabled = false;
            SetKeys(Key.W);
            yield return DriveFrames(225);
            Assert.That(rig.transform.position.z, Is.InRange(-1.4f, -1.2f));
            Assert.That(rig.GetComponent<CharacterController>().isGrounded, Is.True);

            SetKeys();
            PlaceRig(new Vector3(20f, 0.05f, -6f));
            SetKeys(Key.D);
            yield return DriveFrames(85);
            Assert.That(rig.transform.position.x, Is.InRange(23.3f, 23.6f));
            Assert.That(rig.GetComponent<CharacterController>().isGrounded, Is.True);
        }

        [UnityTest]
        public IEnumerator ImmersiveCameraSettlesWhileSprintInputContinuesAgainstAWall()
        {
            rig.enabled = false;
            rig.BindLocomotion(rig.gameObject.AddComponent<ImmersiveLocomotion>());
            SetKeys(Key.W, Key.LeftShift);
            yield return DriveFrames(45);
            Assert.That(Camera.main.transform.localPosition.z, Is.GreaterThan(.012f));

            yield return DriveFrames(175);
            Assert.That(rig.transform.position.z, Is.InRange(-1.4f, -1.2f));
            Assert.That(Camera.main.transform.localPosition.x, Is.EqualTo(0f).Within(.003f));
            Assert.That(Camera.main.transform.localPosition.y, Is.EqualTo(1.65f).Within(.004f));
            Assert.That(Camera.main.transform.localPosition.z, Is.EqualTo(0f).Within(.003f));
        }

        [UnityTest]
        public IEnumerator WalksUpAndDownTheRampWithoutLosingTheGround()
        {
            rig.enabled = false;
            PlaceRig(new Vector3(8f, 0.05f, -2f));
            SetKeys(Key.W);
            yield return DriveFrames(125);
            Assert.That(rig.transform.position.y, Is.EqualTo(0.9f).Within(0.1f));
            Assert.That(rig.GetComponent<CharacterController>().isGrounded, Is.True);

            SetKeys(Key.S);
            yield return DriveFrames(125);
            Assert.That(rig.transform.position.y, Is.EqualTo(0f).Within(0.08f));
            Assert.That(rig.GetComponent<CharacterController>().isGrounded, Is.True);
        }

        [UnityTest]
        public IEnumerator ClampsMousePitchAndIgnoresInputWhenReleased()
        {
            rig.enabled = false;
            yield return null;
            InputState.Change(mouse.delta, new Vector2(200f, 2000f), InputUpdateType.Manual);
            rig.Drive(keyboard, mouse, true);
            Assert.That(rig.transform.eulerAngles.y, Is.EqualTo(20f).Within(0.25f));
            Assert.That(Camera.main.transform.localEulerAngles.x, Is.EqualTo(280f).Within(0.25f));

            yield return null;
            InputState.Change(mouse.delta, new Vector2(0f, -2000f), InputUpdateType.Manual);
            rig.Drive(keyboard, mouse, true);
            Assert.That(Camera.main.transform.localEulerAngles.x, Is.EqualTo(80f).Within(0.25f));

            Vector3 releasedPosition = rig.transform.position;
            SetKeys(Key.W);
            yield return null;
            InputSystem.Update();
            InputState.Change(mouse.delta, new Vector2(250f, 0f), InputUpdateType.Manual);
            rig.Drive(keyboard, mouse, false);
            yield return DriveFrames(14, false);
            Assert.That(rig.transform.position.x, Is.EqualTo(releasedPosition.x).Within(0.01f));
            Assert.That(rig.transform.position.z, Is.EqualTo(releasedPosition.z).Within(0.01f));
            Assert.That(rig.transform.eulerAngles.y, Is.EqualTo(20f).Within(0.25f));
        }

        private static void AddCollider(string name, Vector3 position, Vector3 size, float pitch = 0f)
        {
            var obstacle = new GameObject(name);
            obstacle.transform.SetPositionAndRotation(position, Quaternion.Euler(pitch, 0f, 0f));
            obstacle.AddComponent<BoxCollider>().size = size;
        }

        private static IEnumerator Frames(int count)
        {
            for (int frame = 0; frame < count; frame++)
                yield return null;
        }

        // Batch mode has no foreground game window. Drive the same motor with virtual devices.
        private IEnumerator DriveFrames(int count, bool captured = true)
        {
            for (int frame = 0; frame < count; frame++)
            {
                yield return null;
                InputSystem.Update();
                rig.Drive(keyboard, mouse, captured);
            }
        }

        private void PlaceRig(Vector3 position)
        {
            var body = rig.GetComponent<CharacterController>();
            body.enabled = false;
            rig.transform.position = position;
            body.enabled = true;
        }

        private void SetKeys(params Key[] keys)
        {
            InputSystem.QueueStateEvent(keyboard, new KeyboardState(keys));
        }
    }

    public sealed class FirstValleyStartupPlayModeTests
    {
        private Scene previous;
        private Scene valley;

        [UnityTest]
        public IEnumerator LoadsTheFirstValleyFromBuildIndexZero()
        {
            previous = SceneManager.GetActiveScene();
            yield return SceneManager.LoadSceneAsync(0, LoadSceneMode.Additive);
            valley = SceneManager.GetSceneByBuildIndex(0);
            Assert.That(valley.name, Is.EqualTo("L_FirstValley"));
            SceneManager.SetActiveScene(valley);

            var rig = valley.GetRootGameObjects().Select(root => root.GetComponent<ExplorationCamera>())
                .Single(component => component != null);
            Assert.That(rig.HasLocomotion, Is.True);
            for (int frame = 0; frame < 30; frame++)
                yield return null;
            Assert.That(rig.GetComponent<CharacterController>().isGrounded, Is.True);
            Assert.That(Camera.main, Is.SameAs(rig.GetComponentInChildren<Camera>()));
        }

        [UnityTearDown]
        public IEnumerator UnloadValley()
        {
            if (previous.IsValid() && previous.isLoaded)
                SceneManager.SetActiveScene(previous);
            if (valley.IsValid() && valley.isLoaded)
                yield return SceneManager.UnloadSceneAsync(valley);
        }
    }
}
