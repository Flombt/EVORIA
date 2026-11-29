//UNITY_SHADER_NO_UPGRADE
#ifndef EVORIA_FIRST_VALLEY_GRASS
#define EVORIA_FIRST_VALLEY_GRASS

#define EVORIA_GRASS_CONTACT_CAPACITY 24
float4 _EvoriaGrassContacts[EVORIA_GRASS_CONTACT_CAPACITY];
float4 _EvoriaPreviousGrassContacts[EVORIA_GRASS_CONTACT_CAPACITY];
float4 _EvoriaGrassArea;
float4 _EvoriaPreviousGrassArea;
float4 _EvoriaGrassWind;
float4 _EvoriaMeadowView;
float4 _EvoriaMeadowDistances;

float GrassLodScale(float3 root, float phase)
{
    if (phase < 8)
        return 1;

    float distance = length(root.xz - _EvoriaMeadowView.xz);
    float fade = 1 - smoothstep(_EvoriaMeadowDistances.z, _EvoriaMeadowDistances.w, distance);
    if (phase >= 16)
        fade *= 1 - smoothstep(_EvoriaMeadowDistances.x, _EvoriaMeadowDistances.y, distance);
    return fade;
}

float GrassWindPhase(float phase)
{
    return phase >= 16 ? phase - 16 : phase >= 8 ? phase - 8 : phase;
}

float2 GrassContact(float3 root, float2 fallback, bool previous)
{
    float4 area = previous ? _EvoriaPreviousGrassArea : _EvoriaGrassArea;
    if (any(root.xz < area.xy) || any(root.xz > area.zw))
        return 0;

    float peak = 0;
    float2 direction = fallback;
    [loop]
    for (int i = 0; i < EVORIA_GRASS_CONTACT_CAPACITY; i++)
    {
        float4 contact = previous ? _EvoriaPreviousGrassContacts[i] : _EvoriaGrassContacts[i];
        float2 away = root.xz - contact.xz;
        float distance = length(away);
        float pressure = contact.w * (1 - smoothstep(.16, .72, distance));
        pressure *= 1 - smoothstep(.22, .68, abs(root.y - contact.y));
        if (pressure > peak)
        {
            peak = pressure;
            direction = away + fallback * (.07 * (1 - smoothstep(0, .19, distance)));
        }
    }

    return direction * rsqrt(max(dot(direction, direction), .001)) * peak;
}

float3 GrassPress(float3 root, float4 blade, float phase, bool previous)
{
    float2 fallback = float2(cos(phase), sin(phase));
    float2 contact = GrassContact(root, fallback, previous) * lerp(.76, 1.03, blade.w);
    return float3(contact.x, -.48 * dot(contact, contact), contact.y);
}

float3 GrassUp(float signedHeight)
{
    return signedHeight < 0 ? float3(0, 0, 1) : float3(0, 1, 0);
}

// UV0 packs width, progress, signed height (negative for the assembly's Z-up mesh) and hue.
// UV2 packs the root in mesh space and the wind phase, plus 8 or 16 for meadow LOD.
void GrassVertex_float(float3 Position, float3 Normal, float3 Tangent, float4 Blade, float4 Root, float Time,
                       out float3 BentPosition, out float3 BentNormal, out float3 BentTangent)
{
    BentPosition = Position;
    BentNormal = Normal;
    BentTangent = Tangent;
    #ifndef SHADERGRAPH_PREVIEW
    float3 root = GetAbsolutePositionWS(TransformObjectToWorld(Root.xyz));
    float phase = GrassWindPhase(Root.w);
    float2 wind = _EvoriaGrassWind.xy;
    float pulse = dot(root.xz, float2(.34, .21));
    float wave = .015 + .012 * sin(pulse - Time * 1.9)
                      + .005 * sin(phase + pulse * 2 - Time * 4.1);
    float2 sway = wind * wave * lerp(1.12, .62, Blade.w);
    float3 press = GrassPress(root, Blade, phase, false);
    float3 offsetWS = press + float3(sway.x, 0, sway.y);
    float3 up = GrassUp(Blade.z);
    float height = abs(Blade.z) * length(TransformObjectToWorldDir(up, false));
    float3 offsetOS = TransformWorldToObjectDir(offsetWS * height, false);
    float t = saturate(Blade.y);
    BentPosition += offsetOS * (t * t);
    BentPosition = lerp(Root.xyz, BentPosition, GrassLodScale(root, Root.w));

    // Transform the frame by the derivative of the progressive displacement.
    float3 slope = offsetOS * (2 * t / max(abs(Blade.z), .001));
    BentTangent = normalize(Tangent + slope * dot(Tangent, up));
    BentNormal = normalize(Normal - up * (dot(slope, Normal) / max(1 + dot(slope, up), .2)));
    #endif
}

void GrassVelocity_float(float4 Blade, float4 Root, out float3 Velocity)
{
    Velocity = 0;
    #if !defined(SHADERGRAPH_PREVIEW) && SHADERPASS == SHADERPASS_MOTION_VECTORS
    float3 root = GetAbsolutePositionWS(TransformObjectToWorld(Root.xyz));
    float height = abs(Blade.z) * length(TransformObjectToWorldDir(GrassUp(Blade.z), false));
    float phase = GrassWindPhase(Root.w);
    float3 delta = GrassPress(root, Blade, phase, false) - GrassPress(root, Blade, phase, true);
    Velocity = TransformWorldToObjectDir(delta * (height * Blade.y * Blade.y * GrassLodScale(root, Root.w)), false);
    #endif
}

void GrassSurface_float(float4 Blade, out float3 Albedo, out float Smoothness,
                        out float Occlusion, out float3 Transmission)
{
    float t = saturate(Blade.y);
    float hue = saturate(Blade.w);
    float3 green = lerp(float3(.070, .116, .029), float3(.20, .245, .060), hue);
    float dry = smoothstep(.70, 1, hue) * (.55 + .45 * t);
    float3 straw = float3(.30, .225, .101);
    float rib = 1 - smoothstep(0, .20, abs(Blade.x * 2 - 1));
    float fibre = .97 + .03 * cos(Blade.x * 36);
    Albedo = lerp(green, straw, dry) * lerp(.48, 1.08, smoothstep(0, .90, t)) * (fibre + .09 * rib);
    Smoothness = lerp(.30, .22, dry) + .07 * rib;
    Occlusion = lerp(.66, 1, smoothstep(0, .68, t));
    Transmission = lerp(float3(.17, .24, .06), float3(.25, .19, .08), dry) * lerp(.32, .82, t);
}
#endif
