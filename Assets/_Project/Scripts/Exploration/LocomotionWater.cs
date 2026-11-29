using UnityEngine;

namespace Evoria.Exploration
{
    public abstract class LocomotionWater : MonoBehaviour
    {
        public abstract bool TryGetHeight(Vector3 position, out float height);
        public abstract void EmitWake(Vector3 position, float strength);
    }
}
