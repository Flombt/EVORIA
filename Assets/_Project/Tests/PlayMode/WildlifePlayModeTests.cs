using System.Collections;
using Evoria.Wildlife;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

namespace Evoria.Tests
{
    public sealed class WildlifePlayModeTests
    {
        private DeerAgent deer;
        private float previousCaptureDelta;

        [UnitySetUp]
        public IEnumerator LoadLaboratory()
        {
            previousCaptureDelta = Time.captureDeltaTime;
            Time.captureDeltaTime = 1f / 60f;
            yield return SceneManager.LoadSceneAsync(WildlifeLaboratory.LaboratoryScene);
            deer = Object.FindAnyObjectByType<DeerAgent>();
            Assert.That(deer, Is.Not.Null);
            Assert.That(deer.GetComponent<DeerPose>(), Is.Not.Null);
            Assert.That(deer.Activity, Is.EqualTo(DeerActivity.Foraging));
        }

        [TearDown]
        public void RestoreTime() => Time.captureDeltaTime = previousCaptureDelta;

        [UnityTest]
        public IEnumerator ListensToDistantNoiseAndResumesForaging()
        {
            float hunger = deer.Hunger;
            deer.Hear(Camera.main.transform.position, 0.63f);
            yield return Reach(DeerActivity.Alert, 0.3f);
            yield return Reach(DeerActivity.Foraging, 2f);
            yield return new WaitForSeconds(1.2f);
            Assert.That(deer.Hunger, Is.LessThan(hunger));
        }

        [UnityTest]
        public IEnumerator VisibleCloseApproachInterruptsForagingAndReachesCover()
        {
            Vector3 start = deer.transform.position;
            Camera.main.transform.parent.position = start + deer.transform.forward * 3.5f + Vector3.up * 0.05f;
            yield return Reach(DeerActivity.Fleeing, 0.5f);
            yield return Reach(DeerActivity.Hiding, 6f);
            Assert.That(Vector3.Distance(deer.transform.position, start), Is.GreaterThan(4f));
        }

        [UnityTest]
        public IEnumerator DrinksAndRestsWithoutPlayerIntervention()
        {
            yield return Reach(DeerActivity.Drinking, 14f);
            Vector3 atWater = deer.transform.position;
            float thirst = deer.Thirst;
            yield return new WaitForSeconds(1.8f);
            Assert.That(deer.Thirst, Is.LessThan(thirst));
            yield return Reach(DeerActivity.Resting, 14f);
            Assert.That(Vector3.Distance(deer.transform.position, atWater), Is.GreaterThan(3f));
            float fatigue = deer.Fatigue;
            yield return new WaitForSeconds(1.8f);
            Assert.That(deer.Fatigue, Is.LessThan(fatigue));
        }

        [UnityTest]
        public IEnumerator HearsFootstepsOutsideItsFieldOfView()
        {
            Transform player = Camera.main.transform.parent;
            player.position = deer.transform.position - deer.transform.forward * 4.5f + Vector3.up * 0.05f;
            yield return new WaitForSeconds(0.35f);
            Assert.That(deer.Activity, Is.EqualTo(DeerActivity.Foraging));

            Vector3 sideways = deer.transform.right;
            for (int i = 0; i < 55 && deer.Activity == DeerActivity.Foraging; i++)
            {
                player.position += sideways * (2.5f * Time.deltaTime);
                yield return null;
            }

            Assert.That(deer.Activity, Is.EqualTo(DeerActivity.Alert));
        }

        [UnityTest]
        public IEnumerator ChoosesADifferentRoutineAfterDangerAtTheForageSite()
        {
            deer.Hear(deer.transform.position + deer.transform.forward * 3.5f, 0.95f);
            yield return Reach(DeerActivity.Fleeing, 0.5f);
            yield return Reach(DeerActivity.Hiding, 6f);
            yield return Reach(DeerActivity.Travelling, 6f);

            float deadline = Time.time + 16f;
            while (deer.Activity == DeerActivity.Travelling && Time.time < deadline)
                yield return null;

            Assert.That(deer.Activity, Is.EqualTo(DeerActivity.Drinking).Or.EqualTo(DeerActivity.Resting));
            Assert.That(deer.Hunger, Is.GreaterThan(0.67f));
        }

        [UnityTest]
        public IEnumerator ReachesWaterByAnotherRouteWhenTheDirectPathIsBlocked()
        {
            GameObject.Find("Bedding").SetActive(false);
            Vector3 water = GameObject.Find("Water Bank").transform.position;
            GameObject blocker = GameObject.CreatePrimitive(PrimitiveType.Cube);
            blocker.transform.position = Vector3.Lerp(deer.transform.position, water, 0.5f) + Vector3.up * 0.65f;
            blocker.transform.localScale = new Vector3(1.2f, 1.3f, 2.1f);

            float highestZ = deer.transform.position.z;
            float deadline = Time.time + 28f;
            while (deer.Activity != DeerActivity.Drinking && Time.time < deadline)
            {
                highestZ = Mathf.Max(highestZ, deer.transform.position.z);
                yield return null;
            }

            Assert.That(deer.Activity, Is.EqualTo(DeerActivity.Drinking));
            Assert.That(highestZ, Is.GreaterThan(5f));
            Assert.That(Vector3.Distance(deer.transform.position, water), Is.LessThan(0.35f));
        }

        [UnityTest]
        public IEnumerator CannotFeedWhenTheForageSiteIsUnavailable()
        {
            GameObject.Find("Forage").SetActive(false);
            float hunger = deer.Hunger;
            yield return Reach(DeerActivity.Travelling, 0.4f);
            yield return new WaitForSeconds(1.5f);

            Assert.That(deer.Hunger, Is.GreaterThan(hunger));
        }

        private IEnumerator Reach(DeerActivity expected, float timeout)
        {
            float deadline = Time.time + timeout;
            while (deer.Activity != expected && Time.time < deadline)
                yield return null;
            Assert.That(deer.Activity, Is.EqualTo(expected));
        }
    }
}
