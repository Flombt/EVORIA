using System.Collections;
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
        private float previousCaptureDelta;
        private InputSettings.UpdateMode previousInputUpdateMode;
        private InputSettings.BackgroundBehavior previousBackgroundBehavior;

        [UnitySetUp]
        public IEnumerator LoadValley()
        {
            previousCaptureDelta = Time.captureDeltaTime;
            Time.captureDeltaTime = 1f / 60f;
            yield return SceneManager.LoadSceneAsync(0);
            previousInputUpdateMode = InputSystem.settings.updateMode;
            previousBackgroundBehavior = InputSystem.settings.backgroundBehavior;
            InputSystem.settings.updateMode = InputSettings.UpdateMode.ProcessEventsManually;
            InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
            keyboard = InputSystem.AddDevice<Keyboard>();
            mouse = InputSystem.AddDevice<Mouse>();
            rig = Object.FindAnyObjectByType<ExplorationCamera>();
            Assert.That(rig, Is.Not.Null);
            yield return Frames(16);
        }

        [TearDown]
        public void ReleaseTestDevices()
        {
            Time.captureDeltaTime = previousCaptureDelta;
            if (keyboard != null)
                InputSystem.RemoveDevice(keyboard);
            if (mouse != null)
                InputSystem.RemoveDevice(mouse);
            InputSystem.settings.updateMode = previousInputUpdateMode;
            InputSystem.settings.backgroundBehavior = previousBackgroundBehavior;
        }

        [UnityTest]
        public IEnumerator StartsAtEyeHeightAndSettlesOnGround()
        {
            Assert.That(SceneManager.GetActiveScene().name, Is.EqualTo("L_PrototypeValley"));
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
}
