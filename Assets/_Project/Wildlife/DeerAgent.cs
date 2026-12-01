using UnityEngine;

namespace Evoria.Wildlife
{
    public enum DeerActivity { Foraging, Drinking, Resting, Travelling, Alert, Fleeing, Hiding, Idle }

    [DisallowMultipleComponent]
    [RequireComponent(typeof(CharacterController), typeof(DeerPose))]
    public sealed class DeerAgent : MonoBehaviour
    {
        [SerializeField] private Transform observer;
        [SerializeField] private Transform forage;
        [SerializeField] private Transform water;
        [SerializeField] private Transform bedding;
        [SerializeField] private Transform[] covers = System.Array.Empty<Transform>();
        [SerializeField] private LayerMask obstacles;

        private const float ArrivalRadius = 0.28f;
        private const float SightRange = 14f;
        private const float FlightRange = 6f;
        private const float HearingRange = 20f;
        private const float ObservationInterval = 0.12f;
        private const float ObserverStride = 0.78f;
        private const float FootstepRange = 10f;
        private const float DangerMemoryDuration = 24f;
        private const float DangerMemoryRadius = 5f;
        private static readonly float[] EscapeAngles = { 0f, -50f, 50f };

        private CharacterController movement;
        private DeerPose pose;
        private DeerActivity destinationActivity;
        private Transform destination;
        private Transform waypoint;
        private Vector3 lastSignal;
        private Vector3 previousObserverPosition;
        private Vector3 rememberedDanger;
        private Vector3 fleePoint;
        private bool hasFleePoint;
        private float observationElapsed;
        private float observerTravel;
        private float dangerTimeLeft;
        private float attention;
        private float reactionLock;
        private float activityTime;
        private float speed;
        private float fall;

        public DeerActivity Activity { get; private set; }
        public float Hunger { get; private set; } = 0.67f;
        public float Thirst { get; private set; } = 0.38f;
        public float Fatigue { get; private set; } = 0.20f;

        private void Awake()
        {
            movement = GetComponent<CharacterController>();
            pose = GetComponent<DeerPose>();
            destination = forage;
            if (observer != null)
                previousObserverPosition = observer.position;
            if (IsAvailable(forage) && IsNear(forage.position))
                Begin(DeerActivity.Foraging);
            else
                PickRoutine();
        }

        public void Hear(Vector3 position, float intensity)
        {
            if (intensity <= 0f || (position - transform.position).sqrMagnitude > HearingRange * HearingRange)
                return;

            Notice(position, Mathf.Clamp01(intensity));
        }

        private void Update()
        {
            float elapsed = Time.deltaTime;
            Observe(elapsed);
            activityTime += elapsed;
            dangerTimeLeft = Mathf.Max(0f, dangerTimeLeft - elapsed);
            reactionLock = Mathf.Max(0f, reactionLock - elapsed);
            UpdateNeeds(elapsed);
            Decide();
            Advance(elapsed);
        }

        private void Observe(float elapsed)
        {
            attention = Mathf.MoveTowards(attention, 0f, elapsed * 0.29f);
            if (observer == null)
                return;

            observationElapsed += elapsed;
            if (observationElapsed < ObservationInterval)
                return;

            Vector3 observerPosition = observer.position;
            float travel = Vector3.ProjectOnPlane(observerPosition - previousObserverPosition, Vector3.up).magnitude;
            float observerSpeed = travel / observationElapsed;
            previousObserverPosition = observerPosition;
            observationElapsed = 0f;
            ObserveFootsteps(observerPosition, travel, observerSpeed);

            Vector3 eye = transform.position + transform.up * 0.78f + transform.forward * 0.30f;
            Vector3 offset = observerPosition - eye;
            float distance = offset.magnitude;
            float direction = Vector3.Dot(transform.forward, offset.normalized);
            bool seesObserver = distance <= SightRange && (observerSpeed > 0.3f || distance < FlightRange) &&
                (direction > -0.68f || distance < 3f);
            if (seesObserver && Physics.Linecast(eye, observerPosition, out RaycastHit hit, obstacles, QueryTriggerInteraction.Ignore))
                seesObserver = observer.IsChildOf(hit.transform);
            if (seesObserver)
                Notice(observerPosition, distance < FlightRange ? 0.95f : 0.40f);
        }

        private void ObserveFootsteps(Vector3 position, float travel, float observerSpeed)
        {
            if (observerSpeed < 0.25f || observerSpeed > 6f)
            {
                observerTravel = 0f;
                return;
            }

            observerTravel += travel;
            if (observerTravel < ObserverStride)
                return;

            observerTravel %= ObserverStride;
            float distance = Vector3.Distance(transform.position, position);
            if (distance < FootstepRange)
                Notice(position, Mathf.Lerp(0.58f, 0.16f, Mathf.InverseLerp(2f, FootstepRange, distance)));
        }

        private void Notice(Vector3 position, float strength)
        {
            if (strength < attention)
                return;

            lastSignal = position;
            attention = strength;
        }

        private void UpdateNeeds(float elapsed)
        {
            float exertion = Activity == DeerActivity.Fleeing ? 2.4f : 1f;
            bool settled = activityTime > 0.8f && attention < 0.35f &&
                IsAvailable(destination) && IsNear(destination.position);
            Hunger = Mathf.Clamp01(Hunger + elapsed * (settled && Activity == DeerActivity.Foraging ? -0.11f : 0.012f));
            Thirst = Mathf.Clamp01(Thirst + elapsed * (settled && Activity == DeerActivity.Drinking ? -0.15f : 0.017f * exertion));
            Fatigue = Mathf.Clamp01(Fatigue + elapsed * (settled && Activity == DeerActivity.Resting ? -0.14f : 0.019f * exertion));
        }

        private void Decide()
        {
            if (Activity == DeerActivity.Fleeing)
            {
                if (hasFleePoint && IsNear(fleePoint))
                    Begin(DeerActivity.Hiding);
                else if (!hasFleePoint || !CanCross(transform.position, fleePoint) || activityTime > 5f)
                {
                    hasFleePoint = activityTime < 5f && TryPickCover(out fleePoint);
                    if (!hasFleePoint && activityTime > 0.7f)
                        Begin(DeerActivity.Hiding);
                }
                return;
            }

            if (attention >= 0.75f && reactionLock <= 0f)
            {
                rememberedDanger = transform.position;
                dangerTimeLeft = DangerMemoryDuration;
                hasFleePoint = TryPickCover(out fleePoint);
                Begin(DeerActivity.Fleeing);
                return;
            }

            if (Activity == DeerActivity.Hiding && (activityTime < 2.3f || attention >= 0.25f))
                return;

            if (attention >= 0.35f)
            {
                if (Activity != DeerActivity.Alert)
                    Begin(DeerActivity.Alert);
                return;
            }

            if (Activity == DeerActivity.Idle && activityTime < 0.4f)
                return;

            if (Activity == DeerActivity.Travelling && IsAvailable(destination))
            {
                if (IsNear(destination.position))
                {
                    waypoint = null;
                    Begin(destinationActivity);
                    return;
                }

                if (IsAvailable(waypoint) && IsNear(waypoint.position))
                    waypoint = null;

                if (waypoint == null || IsAvailable(waypoint))
                {
                    Vector3 nextPoint = waypoint == null ? destination.position : waypoint.position;
                    if (CanCross(transform.position, nextPoint))
                        return;
                }
            }

            float need = Activity switch
            {
                DeerActivity.Foraging => Hunger,
                DeerActivity.Drinking => Thirst,
                DeerActivity.Resting => Fatigue,
                _ => 0f
            };
            if (need > 0.15f && IsAvailable(destination) && IsNear(destination.position))
                return;

            PickRoutine();
        }

        private void PickRoutine()
        {
            float best = float.NegativeInfinity;
            Transform selected = null;
            Transform selectedWaypoint = null;
            DeerActivity next = DeerActivity.Idle;
            Consider(forage, DeerActivity.Foraging, Hunger);
            Consider(water, DeerActivity.Drinking, Thirst);
            Consider(bedding, DeerActivity.Resting, Fatigue);

            destination = selected;
            waypoint = selectedWaypoint;
            destinationActivity = next;
            DeerActivity chosen = selected == null || IsNear(selected.position) ? next : DeerActivity.Travelling;
            if (Activity != chosen || chosen == DeerActivity.Idle)
                Begin(chosen);

            void Consider(Transform point, DeerActivity action, float urgency)
            {
                if (!IsAvailable(point) || !TryPlanRoute(point, out Transform via, out float distance))
                    return;

                float risk = (dangerTimeLeft / DangerMemoryDuration) *
                    (1f - Mathf.Clamp01(Vector3.Distance(rememberedDanger, point.position) / DangerMemoryRadius));
                float score = urgency - 0.013f * distance - 0.9f * risk;
                if (score > best)
                {
                    best = score;
                    selected = point;
                    selectedWaypoint = via;
                    next = action;
                }
            }
        }

        private bool TryPlanRoute(Transform goal, out Transform via, out float distance)
        {
            Vector3 start = transform.position;
            Vector3 end = goal.position;
            via = null;
            if (CanCross(start, end))
            {
                distance = Vector3.Distance(start, end);
                return true;
            }

            distance = float.PositiveInfinity;
            foreach (Transform cover in covers)
            {
                if (!IsAvailable(cover) || IsNear(cover.position) || !CanCross(start, cover.position) || !CanCross(cover.position, end))
                    continue;

                float length = Vector3.Distance(start, cover.position) + Vector3.Distance(cover.position, end);
                if (length < distance)
                {
                    via = cover;
                    distance = length;
                }
            }

            return via != null;
        }

        private bool TryPickCover(out Vector3 point)
        {
            point = transform.position;
            float best = float.NegativeInfinity;
            float presentDistance = Vector3.Distance(transform.position, lastSignal);
            foreach (Transform cover in covers)
            {
                if (!IsAvailable(cover) || IsNear(cover.position) || !CanCross(transform.position, cover.position))
                    continue;

                float safeDistance = Vector3.Distance(cover.position, lastSignal);
                if (safeDistance <= presentDistance + 0.4f)
                    continue;

                bool concealed = Physics.Linecast(lastSignal, cover.position + Vector3.up * 0.75f, obstacles, QueryTriggerInteraction.Ignore);
                float score = safeDistance + (concealed ? 6f : 0f) - 0.5f * Vector3.Distance(transform.position, cover.position);
                if (score > best)
                {
                    best = score;
                    point = cover.position;
                }
            }
            if (!float.IsNegativeInfinity(best))
                return true;

            Vector3 away = Vector3.ProjectOnPlane(transform.position - lastSignal, Vector3.up).normalized;
            if (away == Vector3.zero)
                away = -transform.forward;
            foreach (float yaw in EscapeAngles)
            {
                Vector3 end = transform.position + Quaternion.Euler(0f, yaw, 0f) * away * 3f;
                if (CanCross(transform.position, end))
                {
                    point = end;
                    return true;
                }
            }
            return false;
        }

        private bool CanCross(Vector3 from, Vector3 to)
        {
            Vector3 offset = Vector3.ProjectOnPlane(to - from, Vector3.up);
            return offset.sqrMagnitude < ArrivalRadius * ArrivalRadius ||
                !Physics.SphereCast(from + Vector3.up * 0.52f, movement.radius, offset.normalized, out _, offset.magnitude, obstacles, QueryTriggerInteraction.Ignore);
        }

        private static bool IsAvailable(Transform point) => point != null && point.gameObject.activeInHierarchy;

        private bool IsNear(Vector3 point) =>
            Vector3.ProjectOnPlane(point - transform.position, Vector3.up).sqrMagnitude < ArrivalRadius * ArrivalRadius;

        private void Begin(DeerActivity next)
        {
            Activity = next;
            activityTime = 0f;
            if (next == DeerActivity.Hiding)
                reactionLock = 2.3f;
        }

        private void Advance(float elapsed)
        {
            Vector3 heading = transform.forward;
            float targetSpeed = 0f;
            if (Activity == DeerActivity.Fleeing && hasFleePoint)
            {
                heading = fleePoint - transform.position;
                targetSpeed = 4.3f;
            }
            else if (Activity == DeerActivity.Travelling && destination != null)
            {
                Transform nextPoint = waypoint != null ? waypoint : destination;
                heading = nextPoint.position - transform.position;
                targetSpeed = 1.65f;
            }
            else if (destination != null && (Activity == DeerActivity.Foraging || Activity == DeerActivity.Drinking))
                heading = destination.forward;

            heading.y = 0f;
            if (heading.sqrMagnitude > 0.01f)
            {
                Quaternion facing = Quaternion.LookRotation(heading);
                transform.rotation = Quaternion.RotateTowards(transform.rotation, facing, (Activity == DeerActivity.Fleeing ? 410f : 155f) * elapsed);
                targetSpeed *= Mathf.InverseLerp(0f, 0.92f, Vector3.Dot(transform.forward, heading.normalized));
            }

            speed = Mathf.MoveTowards(speed, targetSpeed, (targetSpeed > speed ? 6f : 11f) * elapsed);
            Vector3 before = transform.position;
            fall = movement.isGrounded ? -1f : Mathf.Max(-6f, fall + Physics.gravity.y * elapsed);
            movement.Move((transform.forward * speed + Vector3.up * fall) * elapsed);
            float distance = Vector3.ProjectOnPlane(transform.position - before, Vector3.up).magnitude;
            bool watch = Activity is DeerActivity.Alert or DeerActivity.Fleeing or DeerActivity.Hiding;
            pose.Apply(Activity, distance, elapsed, watch, lastSignal, obstacles);
        }
    }
}
