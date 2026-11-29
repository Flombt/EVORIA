using UnityEngine;

namespace Evoria.Trees
{
    [DisallowMultipleComponent]
    public sealed class BanyanLabSurface : MonoBehaviour
    {
        [SerializeField] private TreeLaboratoryLighting lighting;
        [SerializeField] private BanyanEnvironment tree;

        public void Configure(TreeLaboratoryLighting conditions, BanyanEnvironment subject)
        {
            lighting = conditions;
            tree = subject;
        }

        private void OnEnable()
        {
            lighting.ConditionChanged += Apply;
            Apply(lighting.CurrentCondition);
        }

        private void OnDisable() => lighting.ConditionChanged -= Apply;

        private void Apply(TreeLabCondition condition) =>
            tree.SetSurfaceWetness(condition == TreeLabCondition.WetSurfaces ? 1f : 0f);
    }
}
