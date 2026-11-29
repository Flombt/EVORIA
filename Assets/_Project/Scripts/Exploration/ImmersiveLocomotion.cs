using UnityEngine;

namespace Evoria.Exploration
{
    [DisallowMultipleComponent]
    [RequireComponent(typeof(CharacterController), typeof(LocomotionAudio))]
    public sealed class ImmersiveLocomotion : MonoBehaviour
    {
        private const float SwimEnterDepth = 1.18f;
        private const float SwimExitDepth = .94f;
        private const float WadingDepth = .055f;
        private const float SwimSpeed = 1.85f;

        [SerializeField, Range(0f, 1f)] private float cameraMotion = 1f;
        [SerializeField] private LocomotionWater[] water = System.Array.Empty<LocomotionWater>();
        [SerializeField] private MeshCollider valleyGround;

        private LocomotionAudio audio;
        private Vector3 planarVelocity;
        private Vector3 headOffset;
        private Vector2 headAngles;
        private Camera lastView;
        private float eyeHeight;
        private float basePitch;
        private float verticalSpeed;
        private float previousSpeed;
        private float stridePhase = .72f;
        private float gaitWeight;
        private float swimWeight;
        private float effort;
        private float contactImpact;
        private float landingImpact;
        private int contacts;
        private bool swimming;
        private bool submerged;
        private bool preparingDive;

        private void Awake() => audio = GetComponent<LocomotionAudio>();

        public void Bind(MeshCollider ground, LocomotionWater[] waterSurfaces)
        {
            valleyGround = ground;
            water = waterSurfaces;
        }

        internal void Tick(CharacterController body, Camera view, ExplorationCameraSettings settings, float pitch,
            Vector2 movement, bool sprint, bool jump, bool rise, bool dive, bool control, float dt)
        {
            if (dt <= 0f)
                return;

            lastView = view;
            eyeHeight = settings.EyeHeight;
            basePitch = pitch;
            Vector3 before = transform.position;
            Vector3 feet = Feet(body.bounds);
            bool hasWater = TryWaterHeight(feet, out float waterHeight, out _);
            float depth = hasWater ? waterHeight - feet.y : 0f;
            bool wasSwimming = swimming;
            swimming = hasWater && depth >= (swimming ? SwimExitDepth : SwimEnterDepth);
            if (swimming != wasSwimming)
            {
                stridePhase = .72f;
                contactImpact = 0f;
            }

            bool wantsRun = sprint && movement.y > .12f && depth <= .16f && !swimming;
            float groundSpeed = settings.WalkSpeed * (wantsRun ? 1.72f : 1f);
            groundSpeed *= Mathf.Lerp(1f, .48f, Mathf.InverseLerp(WadingDepth, SwimEnterDepth, depth));

            Vector3 heading = transform.right * movement.x + transform.forward * movement.y;
            float acceleration = swimming ? 4.5f : movement.sqrMagnitude > .001f ? 14f : 19f;
            planarVelocity = control
                ? Vector3.MoveTowards(planarVelocity, heading * (swimming ? SwimSpeed : groundSpeed), acceleration * dt)
                : Vector3.zero;

            bool wasGrounded = body.isGrounded;
            if (swimming)
            {
                float eyeClearance = rise ? .39f : .18f;
                float surfaceError = waterHeight + eyeClearance - (feet.y + eyeHeight);
                float swimVertical = dive ? -1.45f : Mathf.Clamp(surfaceError * 4f, -1.10f, rise ? 2f : 1.18f);
                verticalSpeed = Mathf.MoveTowards(verticalSpeed, swimVertical, 5.5f * dt);
            }
            else if (jump && wasGrounded)
            {
                float jumpHeight = Mathf.Lerp(.43f, .17f, Mathf.InverseLerp(WadingDepth, .8f, depth));
                verticalSpeed = Mathf.Sqrt(Mathf.Max(0f, -2f * Physics.gravity.y * jumpHeight));
                audio.Jump();
            }
            else
            {
                verticalSpeed = wasGrounded ? -2f : Mathf.Max(-32f, verticalSpeed + Physics.gravity.y * dt);
            }

            float impactSpeed = verticalSpeed;
            var flags = body.Move((planarVelocity + Vector3.up * verticalSpeed) * dt);
            bool grounded = (flags & CollisionFlags.Below) != 0;
            bool hitCeiling = (flags & CollisionFlags.Above) != 0;
            if ((grounded && verticalSpeed < 0f) || (hitCeiling && verticalSpeed > 0f))
                verticalSpeed = 0f;

            Vector3 travelled = transform.position - before;
            float horizontalDistance = new Vector2(travelled.x, travelled.z).magnitude;
            float actualSpeed = horizontalDistance / dt;
            float actualAcceleration = Mathf.Clamp((actualSpeed - previousSpeed) / dt, -8f, 8f);
            previousSpeed = actualSpeed;
            float running = wantsRun && grounded ? Mathf.InverseLerp(3f, 5.35f, actualSpeed) : 0f;
            float effortTarget = swimming && movement.sqrMagnitude > .01f ? .25f : running;
            float previousEffort = effort;
            effort = Mathf.MoveTowards(effort, effortTarget, dt * (effortTarget > effort ? .9f : .34f));
            if (previousEffort >= .52f && effort < .52f && !swimming && !submerged)
                audio.Recover();

            feet = Feet(body.bounds);
            hasWater = TryWaterHeight(feet, out waterHeight, out var waterSurface);
            depth = hasWater ? waterHeight - feet.y : 0f;
            bool landed = !swimming && !wasGrounded && grounded && impactSpeed < -2.7f;
            if (landed)
            {
                landingImpact = Mathf.InverseLerp(2.7f, 8.2f, -impactSpeed);
                audio.Land(SampleGround(feet, depth), landingImpact);
                stridePhase = 0f;
            }

            bool stroking = swimming && (movement.sqrMagnitude > .01f || dive || rise);
            bool stepping = !swimming && grounded && control && actualSpeed > .19f;
            float contactDistance = stroking ? travelled.magnitude : stepping ? horizontalDistance : 0f;
            if (!landed && contactDistance > 0f)
            {
                float stride = swimming ? 1.04f : Mathf.Lerp(.91f, 1.42f, running);
                int crossed = AdvanceCadence(ref stridePhase, contactDistance, stride);
                if (crossed > 0)
                {
                    contacts += crossed;
                    contactImpact = 1f;
                    if (swimming)
                        audio.Stroke(submerged, contacts);
                    else
                        audio.Step(SampleGround(feet, depth), running, contacts);
                    if (depth > WadingDepth)
                    {
                        float wakeStrength = Mathf.Lerp(.44f, .57f, swimWeight);
                        waterSurface.EmitWake(feet, submerged ? .10f : wakeStrength);
                    }
                }
            }

            bool moving = contactDistance > .002f;
            gaitWeight = Mathf.MoveTowards(gaitWeight, stepping ? Mathf.Clamp01(actualSpeed / 2.6f) : 0f, dt * 5.8f);
            swimWeight = Mathf.MoveTowards(swimWeight, stroking && moving ? 1f : 0f, dt * 4.5f);
            if (!moving && gaitWeight < .01f && swimWeight < .01f && !landed)
                stridePhase = .72f;

            bool startsDive = swimming && dive && !submerged;
            if (startsDive && !preparingDive)
                audio.PrepareDive();
            preparingDive = swimming && dive;

            UpdatePose(view, settings.PitchLimit, running, actualAcceleration, dt);
            var eyes = view.transform.position;
            float eyeDepth = TryWaterHeight(eyes, out float eyeWaterHeight, out _) ?
                eyeWaterHeight - eyes.y : float.NegativeInfinity;
            bool nowSubmerged = eyeDepth > (submerged ? .008f : .066f);
            if (nowSubmerged != submerged)
            {
                audio.CrossWaterline(nowSubmerged);
                submerged = nowSubmerged;
            }
            audio.Mix(submerged, swimming, effort, dt);

            contactImpact = Mathf.MoveTowards(contactImpact, 0f, dt * 9f);
            landingImpact = Mathf.MoveTowards(landingImpact, 0f, dt * 4.8f);
        }

        internal static int AdvanceCadence(ref float phase, float distance, float stride)
        {
            phase += distance / stride;
            int contacts = Mathf.FloorToInt(phase);
            phase -= contacts;
            return contacts;
        }

        private void UpdatePose(Camera view, float pitchLimit, float running, float acceleration, float dt)
        {
            float cycle = (contacts % 2 + stridePhase) * Mathf.PI;
            float lateral = Mathf.Cos(cycle);
            float lift = Mathf.Sin(stridePhase * Mathf.PI);
            float breath = audio.BreathingMotion * (1f - effort);
            float groundBob = (lift - .47f) * Mathf.Lerp(.023f, .041f, running) * gaitWeight;
            float waterBob = (lift - .45f) * .041f * swimWeight;
            float impact = (.009f * gaitWeight + .007f * swimWeight) * contactImpact + .047f * landingImpact;
            var desiredOffset = new Vector3(lateral * (.018f * gaitWeight + .031f * swimWeight),
                groundBob + waterBob - impact + .0018f * breath,
                .028f * running - .018f * landingImpact - .0014f * acceleration);
            var desiredAngles = new Vector2(1.6f * running + 1.35f * landingImpact - .25f * lift * swimWeight + .08f * acceleration,
                lateral * (.45f * gaitWeight + 1.15f * swimWeight));
            float blend = 1f - Mathf.Exp(-18f * dt);
            headOffset = Vector3.Lerp(headOffset, desiredOffset, blend);
            headAngles = Vector2.Lerp(headAngles, desiredAngles, blend);
            view.transform.localPosition = Vector3.up * eyeHeight + headOffset * cameraMotion;
            float viewPitch = Mathf.Clamp(basePitch + headAngles.x * cameraMotion, -pitchLimit, pitchLimit);
            view.transform.localRotation = Quaternion.Euler(viewPitch, 0f, headAngles.y * cameraMotion);
        }

        private bool TryWaterHeight(Vector3 position, out float height, out LocomotionWater selected)
        {
            height = float.NegativeInfinity;
            selected = null;
            foreach (var surface in water)
            {
                if (surface != null && surface.isActiveAndEnabled && surface.TryGetHeight(position, out float sample) &&
                    sample > height)
                {
                    height = sample;
                    selected = surface;
                }
            }
            return selected != null;
        }

        private FootstepMaterial SampleGround(Vector3 feet, float depth)
        {
            if (depth > WadingDepth)
                return FootstepMaterial.Water;
            if (!Physics.Raycast(feet + Vector3.up * .24f, Vector3.down, out var hit, .64f,
                Physics.DefaultRaycastLayers, QueryTriggerInteraction.Ignore))
                return FootstepMaterial.Grass;
            if (hit.collider.TryGetComponent(out FootstepSurface surface))
                return surface.Material;
            if (hit.collider == valleyGround)
            {
                if (hit.normal.y < .80f)
                    return FootstepMaterial.Stone;
                if (depth > -.15f && depth < 0f)
                    return FootstepMaterial.Gravel;
            }
            return FootstepMaterial.Grass;
        }

        private static Vector3 Feet(Bounds bounds) => new Vector3(bounds.center.x, bounds.min.y, bounds.center.z);

        internal void Suspend()
        {
            if (lastView != null)
            {
                lastView.transform.localPosition = Vector3.up * eyeHeight;
                lastView.transform.localRotation = Quaternion.Euler(basePitch, 0f, 0f);
            }

            if (audio != null)
                audio.Silence();
            planarVelocity = Vector3.zero;
            headOffset = Vector3.zero;
            headAngles = Vector2.zero;
            verticalSpeed = 0f;
            previousSpeed = 0f;
            stridePhase = .72f;
            gaitWeight = 0f;
            swimWeight = 0f;
            effort = 0f;
            contactImpact = 0f;
            landingImpact = 0f;
            swimming = false;
            submerged = false;
            preparingDive = false;
        }

        private void OnDisable() => Suspend();
    }
}
