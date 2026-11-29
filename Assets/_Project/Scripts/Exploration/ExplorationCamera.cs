using System.Runtime.CompilerServices;
using UnityEngine;
using UnityEngine.InputSystem;

[assembly: InternalsVisibleTo("Evoria.PlayModeTests")]

namespace Evoria.Exploration
{
    [DisallowMultipleComponent]
    [RequireComponent(typeof(CharacterController))]
    public sealed class ExplorationCamera : MonoBehaviour
    {
        [SerializeField] private Camera view;
        [SerializeField] private ExplorationCameraSettings settings;
        [SerializeField] private ImmersiveLocomotion locomotion;

        private const float GroundingSpeed = -2f;

        private CharacterController body;
        private float pitch;
        private float verticalSpeed;
        public bool HasLocomotion => locomotion != null;

        private void Awake()
        {
            if (settings == null || view == null || view.transform.parent != transform)
            {
                Debug.LogError("ExplorationCamera requires a child Camera and an ExplorationCameraSettings asset.", this);
                enabled = false;
                return;
            }

            body = GetComponent<CharacterController>();
            view.transform.localPosition = Vector3.up * settings.EyeHeight;
            pitch = Mathf.Clamp(Mathf.DeltaAngle(0f, view.transform.localEulerAngles.x), -settings.PitchLimit, settings.PitchLimit);
            view.transform.localRotation = Quaternion.Euler(pitch, 0f, 0f);
            UpdateFieldOfView();
        }

        private void Update()
        {
            UpdateFieldOfView();
            Keyboard keyboard = Keyboard.current;
            Mouse mouse = Mouse.current;
            bool captured = Cursor.lockState == CursorLockMode.Locked;

            if (keyboard != null && keyboard.escapeKey.wasPressedThisFrame)
            {
                SetCursorCapture(false);
                captured = false;
            }
            else if (!captured && Application.isFocused && mouse != null && mouse.leftButton.wasPressedThisFrame)
            {
                SetCursorCapture(true);
            }

            Drive(keyboard, mouse, captured);
        }

        internal void Drive(Keyboard keyboard, Mouse mouse, bool captured)
        {
            if (captured && mouse != null)
                RotateView(mouse.delta.ReadValue());

            Vector2 movement = captured ? ReadMovement(keyboard) : Vector2.zero;
            if (locomotion != null && locomotion.isActiveAndEnabled)
            {
                bool activeKeyboard = captured && keyboard != null;
                locomotion.Tick(body, view, settings, pitch, movement,
                    activeKeyboard && (keyboard.leftShiftKey.isPressed || keyboard.rightShiftKey.isPressed),
                    activeKeyboard && keyboard.spaceKey.wasPressedThisFrame,
                    activeKeyboard && keyboard.spaceKey.isPressed,
                    activeKeyboard && (keyboard.leftCtrlKey.isPressed || keyboard.rightCtrlKey.isPressed),
                    captured, Time.deltaTime);
                return;
            }

            Move(movement);
        }

        public void BindLocomotion(ImmersiveLocomotion controller) => locomotion = controller;

        private void OnApplicationFocus(bool focused)
        {
            if (!focused)
                SetCursorCapture(false);
        }

        private void OnDisable()
        {
            if (locomotion != null)
                locomotion.Suspend();
            SetCursorCapture(false);
        }

        private void UpdateFieldOfView()
        {
            float verticalFieldOfView = Camera.HorizontalToVerticalFieldOfView(settings.HorizontalFieldOfView, view.aspect);
            if (!Mathf.Approximately(view.fieldOfView, verticalFieldOfView))
                view.fieldOfView = verticalFieldOfView;
        }

        private static void SetCursorCapture(bool captured)
        {
            Cursor.lockState = captured ? CursorLockMode.Locked : CursorLockMode.None;
            Cursor.visible = !captured;
        }

        private static Vector2 ReadMovement(Keyboard keyboard)
        {
            if (keyboard == null)
                return Vector2.zero;

            // Input System key names follow physical US positions, giving ZQSD on French AZERTY.
            float horizontal = (keyboard.dKey.isPressed ? 1f : 0f) - (keyboard.aKey.isPressed ? 1f : 0f);
            float forward = (keyboard.wKey.isPressed ? 1f : 0f) - (keyboard.sKey.isPressed ? 1f : 0f);
            return Vector2.ClampMagnitude(new Vector2(horizontal, forward), 1f);
        }

        private void RotateView(Vector2 delta)
        {
            transform.Rotate(Vector3.up, delta.x * settings.MouseSensitivity, Space.World);
            pitch = Mathf.Clamp(pitch - delta.y * settings.MouseSensitivity, -settings.PitchLimit, settings.PitchLimit);
            view.transform.localRotation = Quaternion.Euler(pitch, 0f, 0f);
        }

        private void Move(Vector2 input)
        {
            float deltaTime = Time.deltaTime;
            verticalSpeed = body.isGrounded ? GroundingSpeed : verticalSpeed + Physics.gravity.y * deltaTime;
            Vector3 velocity = (transform.right * input.x + transform.forward * input.y) * settings.WalkSpeed;
            velocity.y = verticalSpeed;
            body.Move(velocity * deltaTime);
        }
    }
}
