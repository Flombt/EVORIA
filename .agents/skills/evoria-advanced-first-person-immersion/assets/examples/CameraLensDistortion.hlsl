#ifndef EVORIA_CAMERA_LENS_DISTORTION_INCLUDED
#define EVORIA_CAMERA_LENS_DISTORTION_INCLUDED

// Coordinates are local to the active viewport. The caller maps them to the source allocation.
float2 CameraLensViewportUV(
    float2 viewportUV, float2 lensGradient, float coverage, float strength,
    float maxOffsetPixels, float2 viewportPixels)
{
    float2 pixels = max(viewportPixels, float2(1.0, 1.0));
    float2 reciprocalPixels = rcp(pixels);
    float2 halfTexel = reciprocalPixels * 0.5;

    float2 boundedGradient = lensGradient * rsqrt(max(1.0, dot(lensGradient, lensGradient)));
    float amplitude = max(0.0, maxOffsetPixels) * saturate(coverage) * saturate(strength);
    float2 distortedUV = viewportUV + boundedGradient * amplitude * reciprocalPixels;

    return clamp(distortedUV, halfTexel, 1.0 - halfTexel);
}

#endif
