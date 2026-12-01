#ifndef EVORIA_THIN_MEDIUM_TRANSMITTANCE_INCLUDED
#define EVORIA_THIN_MEDIUM_TRANSMITTANCE_INCLUDED

// Transmittance for a homogeneous medium along a prescribed optical path.
// Coefficients are linear RGB in inverse meters. The path is in meters.
void ThinMediumTransmittance_float(float3 extinctionPerMeter, float pathMeters, out float3 transmittance)
{
    float3 opticalDepth = max(extinctionPerMeter, 0.0) * max(pathMeters, 0.0);
    transmittance = exp(-opticalDepth);
}

#endif
