#ifndef EVORIA_TREE_WIND_SEGMENT_INCLUDED
#define EVORIA_TREE_WIND_SEGMENT_INCLUDED

float3 RotateTreeAxis(float3 vectorOS, float3 unitAxisOS, float sine, float cosine)
{
    return vectorOS * cosine
        + cross(unitAxisOS, vectorOS) * sine
        + unitAxisOS * dot(unitAxisOS, vectorOS) * (1.0 - cosine);
}

// Use the same object-space pivot and unit axis for the vertex and its normal.
void BendTreeSegment(
    inout float3 positionOS,
    inout float3 normalOS,
    float3 pivotOS,
    float3 unitAxisOS,
    float bendRadians,
    float weight)
{
    float sine, cosine;
    sincos(bendRadians * saturate(weight), sine, cosine);
    positionOS = pivotOS + RotateTreeAxis(positionOS - pivotOS, unitAxisOS, sine, cosine);
    normalOS = RotateTreeAxis(normalOS, unitAxisOS, sine, cosine);
}

#endif
