#ifndef EVORIA_ATMOSPHERE_TRANSMITTANCE_INCLUDED
#define EVORIA_ATMOSPHERE_TRANSMITTANCE_INCLUDED

// Computes (1 - exp(-tau)) / tau without cancellation near zero.
float EvoriaAtmosphereSourceFactor(float opticalDepth)
{
    if (opticalDepth < 0.01)
    {
        return 1.0 + opticalDepth * (-0.5 + opticalDepth * (1.0 / 6.0 - opticalDepth / 24.0));
    }

    return (1.0 - exp(-opticalDepth)) / opticalDepth;
}

// sigmaT is extinction in inverse metres. sourcePerM is incident radiance scattered
// into the ray plus emission, per metre. Use finite, nonnegative inputs in linear RGB.
void EvoriaAtmosphereIntegrateSegment_float(
    float3 sigmaT, float3 sourcePerM, float distanceM,
    out float3 transmittance, out float3 addedRadiance)
{
    float3 opticalDepth = sigmaT * distanceM;
    float3 sourceFactor = float3(
        EvoriaAtmosphereSourceFactor(opticalDepth.x),
        EvoriaAtmosphereSourceFactor(opticalDepth.y),
        EvoriaAtmosphereSourceFactor(opticalDepth.z));
    transmittance = exp(-opticalDepth);
    addedRadiance = sourcePerM * (distanceM * sourceFactor);
}

// Integrate from the eye towards the background. Start with radiance 0 and
// remainingTransmittance 1. After marching, add the attenuated background.
void EvoriaAtmosphereCompositeFrontToBack(
    float3 segmentTransmittance, float3 segmentRadiance,
    inout float3 remainingTransmittance, inout float3 radiance)
{
    radiance += remainingTransmittance * segmentRadiance;
    remainingTransmittance *= segmentTransmittance;
}

#endif
