using System;
using UnityEngine;

namespace Evoria.Environment
{
    [DisallowMultipleComponent]
    [RequireComponent(typeof(CharacterController))]
    public sealed class FirstValleyGrassMotion : MonoBehaviour
    {
        // Keep the capacity in sync with FirstValleyGrass.hlsl.
        private const int ContactCapacity = 24;
        private const float Spacing = .30f;
        private const float RecoveryTime = 1.15f;
        private const float Radius = .72f;
        private const float MaxContinuousMove = 1.5f;

        private static readonly int Contacts = Shader.PropertyToID("_EvoriaGrassContacts");
        private static readonly int Area = Shader.PropertyToID("_EvoriaGrassArea");
        private static readonly int PreviousContacts = Shader.PropertyToID("_EvoriaPreviousGrassContacts");
        private static readonly int PreviousArea = Shader.PropertyToID("_EvoriaPreviousGrassArea");
        private static readonly int Wind = Shader.PropertyToID("_EvoriaGrassWind");

        [SerializeField] private FirstValleyEnvironmentCycle weather;

        private readonly Vector4[] history = new Vector4[ContactCapacity - 1];
        private readonly Vector4[] samples = new Vector4[ContactCapacity];
        private readonly Vector4[] previous = new Vector4[ContactCapacity];
        private CharacterController body;
        private Vector3 lastFeet;
        private Vector4 previousArea;
        private float unmarkedDistance;
        private bool wasGrounded;
        private int nextContact;

        public bool Bind(FirstValleyEnvironmentCycle value)
        {
            if (weather == value)
                return false;

            weather = value;
            return true;
        }

        private void Awake() => body = GetComponent<CharacterController>();

        private void LateUpdate()
        {
            if (body == null || !body.enabled)
            {
                ClearContacts();
                return;
            }

            Bounds bounds = body.bounds;
            Vector3 feet = new Vector3(bounds.center.x, bounds.min.y, bounds.center.z);
            bool grounded = body.isGrounded;
            float now = Time.time;
            Vector2 travel = new Vector2(feet.x - lastFeet.x, feet.z - lastFeet.z);
            float distance = travel.magnitude;
            if ((grounded || wasGrounded) && (distance > MaxContinuousMove || Mathf.Abs(feet.y - lastFeet.y) > MaxContinuousMove))
            {
                ClearContacts();
            }
            else if (grounded && wasGrounded && distance > .0001f)
            {
                float next = Spacing - unmarkedDistance;
                for (; next <= distance; next += Spacing)
                    Record(Vector3.Lerp(lastFeet, feet, next / distance), now);
                unmarkedDistance = Spacing - (next - distance);
            }
            else if (grounded != wasGrounded)
            {
                Record(grounded ? feet : lastFeet, now);
                unmarkedDistance = 0f;
            }

            Publish(feet, grounded, now);
            lastFeet = feet;
            wasGrounded = grounded;
        }

        private void Record(Vector3 feet, float time)
        {
            history[nextContact] = new Vector4(feet.x, feet.y, feet.z, time);
            nextContact = (nextContact + 1) % history.Length;
        }

        private void Publish(Vector3 feet, bool grounded, float now)
        {
            Vector4 area = new Vector4(1f, 1f, -1f, -1f);
            samples[0] = new Vector4(feet.x, feet.y, feet.z, grounded ? 1f : 0f);

            for (int i = 0; i < samples.Length; i++)
            {
                if (i > 0)
                {
                    Vector4 contact = history[i - 1];
                    float remaining = Mathf.Clamp01(1f - (now - contact.w) / RecoveryTime);
                    contact.w = contact.w > 0f ? remaining * remaining * (3f - 2f * remaining) : 0f;
                    samples[i] = contact;
                }

                Vector4 sample = samples[i];
                if (sample.w == 0f)
                    continue;
                if (area.x > area.z)
                    area = new Vector4(sample.x, sample.z, sample.x, sample.z);
                area.x = Mathf.Min(area.x, sample.x - Radius);
                area.y = Mathf.Min(area.y, sample.z - Radius);
                area.z = Mathf.Max(area.z, sample.x + Radius);
                area.w = Mathf.Max(area.w, sample.z + Radius);
            }

            Shader.SetGlobalVectorArray(PreviousContacts, previous);
            Shader.SetGlobalVector(PreviousArea, previousArea);
            Shader.SetGlobalVectorArray(Contacts, samples);
            Shader.SetGlobalVector(Area, area);
            Array.Copy(samples, previous, samples.Length);
            previousArea = area;

            Vector2 wind = weather != null && weather.isActiveAndEnabled ? weather.WindVelocity : new Vector2(1f, .6f);
            Shader.SetGlobalVector(Wind, new Vector4(wind.x, wind.y, 0f, 0f));
        }

        private void OnDisable()
        {
            ClearContacts();
            Shader.SetGlobalVector(Wind, Vector4.zero);
        }

        private void ClearContacts()
        {
            Array.Clear(history, 0, history.Length);
            Array.Clear(previous, 0, previous.Length);
            previousArea = new Vector4(1f, 1f, -1f, -1f);
            Shader.SetGlobalVector(Area, previousArea);
            Shader.SetGlobalVector(PreviousArea, previousArea);
            nextContact = 0;
            unmarkedDistance = 0f;
            wasGrounded = false;
        }
    }
}
