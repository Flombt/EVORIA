using System;

namespace Evoria.Atmosphere.Examples
{
    /// <summary>Projects equatorial coordinates to a local east-up-north frame.</summary>
    public static class SolarHorizontalMath
    {
        private const double DegreesToRadians = Math.PI / 180.0;
        private const double RadiansToDegrees = 180.0 / Math.PI;

        /// <summary>
        /// Uses a geodetic latitude and the declination and hour angle of the body
        /// in the same equatorial frame. The hour angle increases towards the west.
        /// Supply topocentric input when comparing with topocentric observations.
        /// </summary>
        public static HorizontalDirection FromHourAngleDegrees(
            double latitudeDeg, double declinationDeg, double hourAngleDeg)
        {
            ValidateLatitudeOrDeclination(latitudeDeg, nameof(latitudeDeg));
            ValidateLatitudeOrDeclination(declinationDeg, nameof(declinationDeg));
            if (double.IsNaN(hourAngleDeg) || double.IsInfinity(hourAngleDeg))
            {
                throw new ArgumentOutOfRangeException(nameof(hourAngleDeg));
            }

            double latitude = latitudeDeg * DegreesToRadians;
            double declination = declinationDeg * DegreesToRadians;
            double hourAngle = Math.IEEERemainder(hourAngleDeg, 360.0) * DegreesToRadians;
            double sinLatitude = Math.Sin(latitude);
            double cosLatitude = Math.Cos(latitude);
            double sinDeclination = Math.Sin(declination);
            double cosDeclination = Math.Cos(declination);
            double meridianComponent = cosDeclination * Math.Cos(hourAngle);
            double east = -cosDeclination * Math.Sin(hourAngle);
            double up = sinLatitude * sinDeclination + cosLatitude * meridianComponent;
            double north = cosLatitude * sinDeclination - sinLatitude * meridianComponent;
            return new HorizontalDirection(east, up, north);
        }

        public readonly struct HorizontalDirection
        {
            public double East { get; }
            public double Up { get; }
            public double North { get; }
            public double ElevationDeg { get; }
            public double? AzimuthDeg { get; }

            internal HorizontalDirection(double east, double up, double north)
            {
                East = east;
                Up = up;
                North = north;
                double horizontalLength = Math.Sqrt(east * east + north * north);
                ElevationDeg = Math.Atan2(up, horizontalLength) * RadiansToDegrees;
                if (horizontalLength <= 1e-12)
                {
                    AzimuthDeg = null;
                    return;
                }

                double azimuth = Math.Atan2(east, north) * RadiansToDegrees;
                AzimuthDeg = (azimuth + 360.0) % 360.0;
            }
        }

        private static void ValidateLatitudeOrDeclination(double angleDeg, string parameterName)
        {
            if (double.IsNaN(angleDeg) || angleDeg < -90.0 || angleDeg > 90.0)
            {
                throw new ArgumentOutOfRangeException(parameterName);
            }
        }
    }
}
