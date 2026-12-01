Shader "Evoria/Waterways/WAT057/OpaqueAndAlpha"
{
    Properties
    {
        _WatKind("Surface (0 sheet, 1 approach, 2 pool, 3 mist, 4 spray)", Float) = 0
        _WatTime("Flow time (s)", Float) = 0
        _WatFlight("Core delay (s)", Float) = 2.4731
        _WatImpact("Impact Z (m)", Float) = 7.4193
        _WatSignal("Impact response", Float) = 0
        _WatLod("LOD", Float) = 0
        _WatOpacity("Opacity", Range(0,1)) = 1
        _WatMotion("Displacement", Range(0,1)) = 1
        [Enum(UnityEngine.Rendering.BlendMode)] _SrcBlend("Source blend", Float) = 5
        [Enum(UnityEngine.Rendering.BlendMode)] _DstBlend("Destination blend", Float) = 10
        [Toggle] _WriteDepth("Write depth", Float) = 0
        [Enum(UnityEngine.Rendering.CullMode)] _CullMode("Cull", Float) = 2
    }

    SubShader
    {
        Tags { "RenderPipeline"="HDRenderPipeline" "RenderType"="Transparent" "Queue"="Transparent" }
        Pass
        {
            Name "WAT057Flow"
            Tags { "LightMode"="ForwardOnly" }
            Blend [_SrcBlend] [_DstBlend]
            ZWrite [_WriteDepth]
            ZTest LEqual
            Cull [_CullMode]
            HLSLPROGRAM
            #pragma target 4.5
            #pragma vertex Vert
            #pragma fragment Frag
            #pragma multi_compile_instancing
            #include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Common.hlsl"
            #include "Packages/com.unity.render-pipelines.high-definition/Runtime/ShaderLibrary/ShaderVariables.hlsl"

            CBUFFER_START(UnityPerMaterial)
                float _WatKind, _WatTime, _WatFlight, _WatImpact, _WatSignal, _WatLod, _WatOpacity, _WatMotion;
            CBUFFER_END

            struct Attributes
            {
                float3 positionOS : POSITION;
                float3 normalOS : NORMAL;
                float2 uv : TEXCOORD0;
                float4 color : COLOR;
                UNITY_VERTEX_INPUT_INSTANCE_ID
            };
            struct Varyings
            {
                float4 positionCS : SV_POSITION;
                float2 uv : TEXCOORD0;
                float4 color : COLOR;
                float3 positionWS : TEXCOORD1;
                float3 normalWS : TEXCOORD2;
                float3 positionOS : TEXCOORD3;
                UNITY_VERTEX_OUTPUT_STEREO
            };

            Varyings Vert(Attributes input)
            {
                UNITY_SETUP_INSTANCE_ID(input);
                Varyings output = (Varyings)0;
                UNITY_INITIALIZE_VERTEX_OUTPUT_STEREO(output);
                float3 p = input.positionOS;
                if (_WatKind < .5 && _WatMotion > 0)
                {
                    float edge = saturate(sin(input.uv.y * PI));
                    float clock = _WatTime * 3.1 - input.uv.y * 14;
                    p.x += sin(clock + input.uv.x * 7) * .048 * edge;
                    p.z += sin(clock + 2 * input.uv.x) * .078 * edge;
                }
                output.positionWS = TransformObjectToWorld(p);
                output.positionCS = TransformWorldToHClip(output.positionWS);
                output.normalWS = TransformObjectToWorldNormal(input.normalOS);
                output.positionOS = p;
                output.uv = input.uv;
                output.color = input.color;
                return output;
            }

            float Hash21(float2 p)
            {
                p = frac(p * float2(123.31, 456.17));
                p += dot(p, p + 37.61);
                return frac(p.x * p.y);
            }

            float Noise(float2 p)
            {
                float2 cell = floor(p);
                float2 f = frac(p);
                f = f * f * (3 - 2 * f);
                return lerp(lerp(Hash21(cell), Hash21(cell + float2(1,0)), f.x),
                            lerp(Hash21(cell + float2(0,1)), Hash21(cell + 1), f.x), f.y);
            }

            float Pulse(float t)
            {
                float window = saturate((t - .8) / .65);
                float envelope = sin(window * PI);
                return envelope * envelope;
            }

            float4 Frag(Varyings input) : SV_Target
            {
                UNITY_SETUP_STEREO_EYE_INDEX_POST_VERTEX(input);
                float2 uv = input.uv;
                if (_WatKind > 2.5)
                {
                    float2 xy = 2 * uv - 1;
                    float edge = saturate(1 - dot(xy, xy));
                    float structure = .61 + .39 * Noise(5.5 * uv + float2(_WatTime * .4, -_WatTime * .33));
                    float alpha = _WatKind < 3.5 ? edge * edge * structure * input.color.a
                                                  : edge * input.color.a;
                    return float4(float3(.79, .89, .93) * (1 + _WatSignal * .17), alpha * _WatOpacity);
                }

                float3 n = normalize(input.normalWS);
                float3 view = normalize(GetPrimaryCameraPosition() - input.positionWS);
                float fresnel = pow(saturate(1 - abs(dot(n, view))), 4);
                if (_WatKind < .5)
                {
                    float t = uv.y * _WatFlight;
                    float2 p = float2(uv.x * 30 + .55 * sin(uv.y * 23), (t - _WatTime) * 4.9);
                    float broad = Noise(p);
                    float detail = Noise(p * float2(3.2, 1.8)) * (1 - .30 * _WatLod);
                    float density = saturate(.30 + .65 * broad + .40 * detail +
                                             .18 * smoothstep(.49, .85, uv.y) + .21 * Pulse(_WatTime - t));
                    float3 col = lerp(float3(.09,.28,.32),float3(.88,.96,.96),
                                      saturate(density * 1.22));
                    return float4(col * (1 + .21 * fresnel), lerp(1, .56 + .42 * density, _WatOpacity));
                }

                float2 pos = input.positionOS.xz;
                float2 flow = float2(pos.x * .6, pos.y * .9 - _WatTime * 2.7);
                float fine = Noise(flow * 3.2);
                float waves = Noise(flow);
                float3 water = lerp(float3(.021, .100, .096), float3(.19, .40, .37), waves);
                float foam = 0;
                if (_WatKind > 1.5)
                {
                    float radius = length((pos - float2(0, _WatImpact)) * float2(.63,1));
                    float ring = .5 + .5 * sin(radius * 6.0 - _WatTime * 7.2 + waves * 3);
                    foam = saturate(1 - radius / 5.2) * saturate((fine * .52 + ring * .51 - .39) * 2.5);
                    foam *= 1 + .48 * _WatSignal;
                }
                water += .14 * fresnel * float3(.65, .88, 1);
                water += smoothstep(.73, 1, fine) * .23;
                return float4(lerp(water,float3(.84,.91,.89),saturate(foam)),lerp(1,.82,_WatOpacity));
            }
            ENDHLSL
        }
    }
}
