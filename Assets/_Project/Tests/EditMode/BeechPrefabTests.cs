using System;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace Evoria.Tests
{
    public sealed class BeechPrefabTests
    {
        private const string PrefabPath =
            "Assets/_Project/Environment/Trees/Fagaceae/Fagus/sylvatica/TREE_BEECH_HERO_01.prefab";

        [Test]
        public void BeechPlacesWithMaterialsAndCollisionInAnEmptyScene()
        {
            var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(PrefabPath);
            Assert.That(prefab, Is.Not.Null);
            Assert.That(AssetDatabase.GetDependencies(PrefabPath)
                .Any(path => path.EndsWith(".unity", StringComparison.OrdinalIgnoreCase)), Is.False);

            var scene = EditorSceneManager.NewPreviewScene();
            try
            {
                var instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                Assert.That(instance, Is.Not.Null);
                instance.transform.SetPositionAndRotation(new Vector3(3f, 4f, 5f), Quaternion.Euler(0f, 37f, 0f));
                Assert.That(scene.GetRootGameObjects(), Is.EqualTo(new[] { instance }));
                Assert.That(PrefabUtility.GetPrefabInstanceStatus(instance), Is.EqualTo(PrefabInstanceStatus.Connected));

                var transforms = instance.GetComponentsInChildren<Transform>(true);
                var pivot = transforms.Single(item => item.name == "Anchor_Ground");
                Assert.That(Vector3.Distance(instance.transform.position, pivot.position), Is.LessThan(0.002f));
                foreach (var item in transforms)
                    Assert.That(GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(item.gameObject), Is.Zero, item.name);

                var lodGroup = instance.GetComponent<LODGroup>();
                Assert.That(lodGroup, Is.Not.Null);
                Assert.That(lodGroup.lodCount, Is.EqualTo(4));
                Assert.That(lodGroup.size, Is.InRange(28f, 35f));
                foreach (var level in lodGroup.GetLODs())
                {
                    Assert.That(level.renderers, Is.Not.Empty);
                    foreach (var renderer in level.renderers)
                    {
                        Assert.That(renderer.sharedMaterials, Is.Not.Empty, renderer.name);
                        foreach (var material in renderer.sharedMaterials)
                        {
                            Assert.That(material, Is.Not.Null, renderer.name);
                            Assert.That(material.shader.name, Is.EqualTo("HDRP/Lit"), material.name);
                        }
                    }
                }

                var wood = instance.GetComponentInChildren<MeshCollider>();
                Assert.That(wood, Is.Not.Null);
                Physics.SyncTransforms();
                Vector3 origin = instance.transform.TransformPoint(new Vector3(0f, 1.3f, 3f));
                Assert.That(wood.Raycast(new Ray(origin, -instance.transform.forward), out var hit, 4f), Is.True);
                Assert.That(hit.collider, Is.SameAs(wood));
            }
            finally
            {
                EditorSceneManager.ClosePreviewScene(scene);
            }
        }
    }
}
