using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.SceneManagement;

namespace Evoria.Wildlife
{
    public sealed class WildlifeLaboratory : MonoBehaviour
    {
        public const string LaboratoryScene = "WildlifeLaboratory";
        public const string ValleyScene = "L_FirstValley";

        [SerializeField] private DeerAgent deer;
        [SerializeField] private Transform observer;

        private AsyncOperation loading;

        private void Update()
        {
            Keyboard keyboard = Keyboard.current;
            if (keyboard == null || !Application.isFocused || loading != null)
                return;

            if (keyboard.f6Key.wasPressedThisFrame)
            {
                string destination = gameObject.scene.name == LaboratoryScene ? ValleyScene : LaboratoryScene;
                loading = SceneManager.LoadSceneAsync(destination);
            }
            else if (deer != null && observer != null && keyboard.spaceKey.wasPressedThisFrame)
                deer.Hear(observer.position, 0.63f);
        }
    }
}
