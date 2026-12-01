using System.Collections;
using Evoria.Wildlife;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Evoria.Tests
{
    public sealed class WildlifeValleyLinkTests
    {
        [UnityTest]
        public IEnumerator ValleyAndLaboratoryAreLinkedBothWays()
        {
            foreach (string scene in new[] { WildlifeLaboratory.ValleyScene, WildlifeLaboratory.LaboratoryScene })
            {
                yield return SceneManager.LoadSceneAsync(scene);
                Assert.That(SceneManager.GetActiveScene().name, Is.EqualTo(scene));
                Assert.That(Object.FindAnyObjectByType<WildlifeLaboratory>(), Is.Not.Null, $"{scene} has no F6 link.");
            }
        }
    }
}
