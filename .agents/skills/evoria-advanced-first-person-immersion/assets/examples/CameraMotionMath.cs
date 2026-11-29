using System;

namespace Evoria
{
    public static class CameraMotionMath
    {
        public static float HorizontalToVertical(float horizontalDegrees, float viewportAspect)
        {
            RequirePositive(viewportAspect, nameof(viewportAspect));
            if (!(horizontalDegrees > 0f && horizontalDegrees < 180f))
                throw new ArgumentOutOfRangeException(nameof(horizontalDegrees));

            double horizontalHalfAngle = horizontalDegrees * (Math.PI / 360.0);
            double verticalHalfAngle = Math.Atan2(Math.Tan(horizontalHalfAngle), viewportAspect);
            return (float)(verticalHalfAngle * (360.0 / Math.PI));
        }

        public static float ExponentialBlend(float halfLifeSeconds, float deltaTime)
        {
            RequirePositive(halfLifeSeconds, nameof(halfLifeSeconds));
            RequireTime(deltaTime);
            double exponent = -Math.Log(2.0) * deltaTime / halfLifeSeconds;
            return (float)(1.0 - Math.Exp(exponent));
        }

        // The target is treated as constant over this step. Frequency is in radians per second.
        public static void StepCriticalSpring(
            ref float position, ref float velocity, float target,
            float angularFrequency, float deltaTime)
        {
            RequireFinite(position, nameof(position));
            RequireFinite(velocity, nameof(velocity));
            RequireFinite(target, nameof(target));
            RequirePositive(angularFrequency, nameof(angularFrequency));
            RequireTime(deltaTime);
            if (deltaTime == 0f)
                return;

            double error = (double)position - target;
            double coefficient = velocity + angularFrequency * error;
            double decay = Math.Exp(-(double)angularFrequency * deltaTime);

            float nextPosition = (float)(target + (error + coefficient * deltaTime) * decay);
            float nextVelocity = (float)((velocity - angularFrequency * coefficient * deltaTime) * decay);
            if (float.IsInfinity(nextPosition) || float.IsInfinity(nextVelocity))
                throw new OverflowException("The spring result is outside the range of a float.");

            position = nextPosition;
            velocity = nextVelocity;
        }

        private static void RequireFinite(float value, string name)
        {
            if (float.IsNaN(value) || float.IsInfinity(value))
                throw new ArgumentOutOfRangeException(name);
        }

        private static void RequirePositive(float value, string name)
        {
            RequireFinite(value, name);
            if (value <= 0f)
                throw new ArgumentOutOfRangeException(name);
        }

        private static void RequireTime(float deltaTime)
        {
            RequireFinite(deltaTime, nameof(deltaTime));
            if (deltaTime < 0f)
                throw new ArgumentOutOfRangeException(nameof(deltaTime));
        }
    }
}
