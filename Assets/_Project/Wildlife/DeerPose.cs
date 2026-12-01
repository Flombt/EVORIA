using System;
using UnityEngine;

namespace Evoria.Wildlife
{
    [DisallowMultipleComponent]
    public sealed class DeerPose : MonoBehaviour
    {
        [Serializable]
        private sealed class Leg
        {
            public Transform upper;
            public Transform lower;
            public Transform hoof;
            public float upperLength;
            public float lowerLength;
            public bool fore;
            public float phaseOffset;

            [NonSerialized] public Vector3 foot;
            [NonSerialized] public Vector3 planted;
            [NonSerialized] public bool inSwing;
        }

        [SerializeField] private Transform body;
        [SerializeField] private Transform chest;
        [SerializeField] private Transform neck;
        [SerializeField] private Transform head;
        [SerializeField] private Transform jaw;
        [SerializeField] private Transform leftEar;
        [SerializeField] private Transform rightEar;
        [SerializeField] private Transform leftEye;
        [SerializeField] private Transform rightEye;
        [SerializeField] private Transform tail;
        [SerializeField] private Leg[] legs;

        private Vector3 bodyHome;
        private Vector3 leftEyeScale;
        private Vector3 rightEyeScale;
        private float cycle;
        private float time;
        private float crouch;
        private bool ready;

        private void Awake()
        {
            ready = body != null && chest != null && neck != null && head != null && jaw != null &&
                leftEar != null && rightEar != null && leftEye != null && rightEye != null && tail != null && legs?.Length == 4;
            if (!ready)
                return;

            bodyHome = body.localPosition;
            leftEyeScale = leftEye.localScale;
            rightEyeScale = rightEye.localScale;
            foreach (Leg leg in legs)
            {
                if (leg.upper == null || leg.lower == null || leg.hoof == null || leg.upperLength <= 0f || leg.lowerLength <= 0f)
                {
                    ready = false;
                    return;
                }
                leg.planted = leg.foot = leg.hoof.position;
            }
        }

        internal void Apply(DeerActivity activity, float distance, float elapsed, bool watch, Vector3 signal, LayerMask ground)
        {
            if (!ready || elapsed <= 0f)
                return;

            time += elapsed;
            float speed = distance / elapsed;
            float gait = Mathf.InverseLerp(0.15f, 4.3f, speed);
            float stride = Mathf.Lerp(0.72f, 1.25f, gait);
            cycle = Mathf.Repeat(cycle + distance / stride, 1f);
            float bounce = Mathf.Sin(cycle * 4f * Mathf.PI);
            bool running = activity == DeerActivity.Fleeing;
            bool feeding = activity == DeerActivity.Foraging;
            bool drinking = activity == DeerActivity.Drinking;
            bool resting = activity == DeerActivity.Resting;
            crouch = Mathf.MoveTowards(crouch, resting ? 1f : 0f, elapsed * 1.5f);

            float breath = Mathf.Sin(time * (running ? 12f : 3.5f));
            body.localPosition = bodyHome + Vector3.up * (bounce * gait * 0.05f - crouch * 0.36f - (drinking ? 0.035f : 0f));
            body.localRotation = Quaternion.Euler(bounce * gait * 6f, 0f, Mathf.Sin(cycle * 2f * Mathf.PI) * gait * 4f);
            chest.localScale = new Vector3(1f + breath * 0.025f, 1f + breath * 0.025f, 1f);

            Vector3 localSignal = transform.InverseTransformPoint(signal);
            float glance = watch ? Mathf.Clamp(Mathf.Atan2(localSignal.x, localSignal.z) * Mathf.Rad2Deg, -62f, 62f) : Mathf.Sin(time * 1.15f) * 11f;
            float grazeCycle = Mathf.Sin(time * 1.7f);
            float pitch = feeding ? 82f + grazeCycle * 18f : drinking ? 105f : resting ? 21f : watch ? -9f : 9f;
            float facePitch = feeding ? -46f : drinking ? -57f : watch ? 5f : -8f;
            float ease = 1f - Mathf.Exp(-elapsed * (watch ? 14f : 6f));
            Turn(neck, Quaternion.Euler(pitch, glance * 0.65f, 0f), ease);
            Turn(head, Quaternion.Euler(facePitch, glance * 0.35f, 0f), ease);

            float chew = feeding || drinking ? (0.5f + Mathf.Sin(time * 17f) * 0.5f) * 14f : 0f;
            Turn(jaw, Quaternion.Euler(chew, 0f, 0f), ease);
            float listen = watch ? glance * 0.31f : 0f;
            Turn(leftEar, Quaternion.Euler(running ? 28f : 4f, listen, 49f + Mathf.Sin(time * 4.7f) * 9f), ease);
            Turn(rightEar, Quaternion.Euler(running ? 32f : 1f, listen, -49f + Mathf.Sin(time * 3.3f + 1f) * 9f), ease);
            Turn(tail, Quaternion.Euler(running ? -20f : 5f, Mathf.Sin(time * (running ? 12f : 3f)) * 15f, 0f), ease);

            float blink = Mathf.Clamp01(Mathf.Abs(Mathf.Repeat(time + 1f, 4.7f) - 2.35f) * 18f);
            leftEye.localScale = Vector3.Scale(leftEyeScale, new Vector3(1f, Mathf.Lerp(0.12f, 1f, blink), 1f));
            rightEye.localScale = Vector3.Scale(rightEyeScale, new Vector3(1f, Mathf.Lerp(0.12f, 1f, blink), 1f));

            foreach (Leg leg in legs)
                PlaceLeg(leg, speed, gait, stride, elapsed, ground);
        }

        private void PlaceLeg(Leg leg, float speed, float gait, float stride, float elapsed, LayerMask ground)
        {
            Vector3 anchor = leg.upper.position;
            Vector3 neutral = transform.InverseTransformPoint(anchor);
            neutral.y = 0f;
            neutral.z += (leg.fore ? 0.045f : -0.07f) + crouch * (leg.fore ? -0.12f : 0.13f);
            Vector3 baseFoot = transform.TransformPoint(neutral);
            float phase = Mathf.Repeat(cycle + leg.phaseOffset, 1f);
            bool walking = speed > 0.07f;
            bool swing = walking && phase >= 0.58f;

            if (swing)
            {
                float progress = Mathf.InverseLerp(0.58f, 1f, phase);
                Vector3 nextFoot = FootOnGround(baseFoot + transform.forward * stride * 0.46f, ground);
                leg.foot = Vector3.Lerp(leg.planted, nextFoot, Mathf.SmoothStep(0f, 1f, progress));
                leg.foot += Vector3.up * (Mathf.Sin(progress * Mathf.PI) * (0.11f + gait * 0.12f));
            }
            else
            {
                if (leg.inSwing)
                    leg.planted = FootOnGround(leg.foot, ground);
                if (!walking || (leg.planted - baseFoot).sqrMagnitude > 0.28f)
                    leg.planted = Vector3.MoveTowards(leg.planted, FootOnGround(baseFoot, ground), elapsed * 1.8f);
                leg.foot = leg.planted;
            }
            leg.inSwing = swing;

            Vector3 toFoot = leg.foot - anchor;
            Vector3 axis = toFoot.sqrMagnitude > 0.0001f ? toFoot.normalized : Vector3.down;
            float reach = Mathf.Clamp(toFoot.magnitude, Mathf.Abs(leg.upperLength - leg.lowerLength) + 0.008f, leg.upperLength + leg.lowerLength - 0.008f);
            float projected = (leg.upperLength * leg.upperLength + reach * reach - leg.lowerLength * leg.lowerLength) / (2f * reach);
            float bend = Mathf.Sqrt(Mathf.Max(0f, leg.upperLength * leg.upperLength - projected * projected));
            Vector3 kneeDirection = Vector3.ProjectOnPlane((leg.fore ? -1f : 1f) * transform.forward, axis).normalized;
            Vector3 knee = anchor + axis * projected + kneeDirection * bend;
            AimDown(leg.upper, knee - anchor);
            AimDown(leg.lower, anchor + axis * reach - knee);
            leg.hoof.rotation = transform.rotation * Quaternion.Euler(swing ? -18f : 0f, 0f, 0f);
        }

        private Vector3 FootOnGround(Vector3 position, LayerMask ground)
        {
            if (Physics.Raycast(position + Vector3.up * 0.55f, Vector3.down, out RaycastHit hit, 1.05f, ground, QueryTriggerInteraction.Ignore))
                return hit.point + Vector3.up * 0.035f;
            return position + Vector3.up * 0.035f;
        }

        private static void AimDown(Transform joint, Vector3 direction)
        {
            joint.localRotation = Quaternion.FromToRotation(Vector3.down, joint.parent.InverseTransformDirection(direction));
        }

        private static void Turn(Transform joint, Quaternion target, float ease)
        {
            joint.localRotation = Quaternion.Slerp(joint.localRotation, target, ease);
        }
    }
}
