using UnityEngine;

namespace Evoria.Exploration
{
    [CreateAssetMenu(fileName = "ExplorationCameraSettings", menuName = "Evoria/Exploration Camera Settings")]
    public sealed class ExplorationCameraSettings : ScriptableObject
    {
        [SerializeField, Min(0.1f)] private float eyeHeight = 1.65f;
        [SerializeField, Min(0.1f)] private float walkSpeed = 3.2f;
        [SerializeField, Min(0.01f)] private float mouseSensitivity = 0.10f;
        [SerializeField, Range(1f, 89f)] private float pitchLimit = 80f;
        [SerializeField, Range(40f, 120f)] private float horizontalFieldOfView = 90f;

        public float EyeHeight => eyeHeight;
        public float WalkSpeed => walkSpeed;
        public float MouseSensitivity => mouseSensitivity;
        public float PitchLimit => pitchLimit;
        public float HorizontalFieldOfView => horizontalFieldOfView;
    }
}
