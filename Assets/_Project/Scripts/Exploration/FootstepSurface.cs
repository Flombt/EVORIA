using UnityEngine;

namespace Evoria.Exploration
{
    public enum FootstepMaterial
    {
        Grass,
        Wood,
        Stone,
        Gravel,
        Water
    }

    [DisallowMultipleComponent]
    public sealed class FootstepSurface : MonoBehaviour
    {
        [SerializeField] private FootstepMaterial material;

        public FootstepMaterial Material => material;

        public void Bind(FootstepMaterial value) => material = value;
    }
}
