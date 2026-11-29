Shader "Hidden/Evoria/First Valley Water Normals"
{
    SubShader
    {
        Tags { "RenderPipeline" = "HDRenderPipeline" }
        Cull Off ZWrite Off ZTest Always

        Pass
        {
            HLSLPROGRAM
            #pragma vertex vert_img
            #pragma fragment Frag
            #pragma target 3.5f
            #include "UnityCG.cginc"

            float4 _WorldRect;
            float4 _Flow;
            float _WaterTime;
            float _Rain;
            float4 _Wakes[10];

            float2 WaveSlope(float2 position, float2 direction, float k, float strength, float velocity, float bend)
            {
                float phase = k * (dot(position, direction) - _WaterTime * velocity) + bend;
                return direction * (strength * cos(phase));
            }

            float2 AmbientSlope(float2 position)
            {
                float2 along = _Flow.xy;
                float2 across = float2(-along.y, along.x);
                float2 p = float2(dot(position, along), dot(position, across));
                float bend = sin(.43f * p.y + .18f * p.x) + .5f * sin(.27f * p.x - .71f * p.y);
                float patch = .72f + .28f * sin(.31f * p.x + .36f * p.y + .7f * sin(.23f * p.y - .29f * p.x));
                float current = _Flow.z;
                float2 slope = WaveSlope(position, along, 4.43f, .083f, .54f + current, bend);
                slope += WaveSlope(position, .41f * along + .912f * across, 7.29f, .067f, .36f + .41f * current, -.6f * bend);
                slope += WaveSlope(position, -.72f * along + .694f * across, 12.34f, .052f, .28f - .72f * current, bend);
                slope += WaveSlope(position, .83f * along - .558f * across, 21.12f, .036f, .24f + .83f * current, -1.2f * bend);
                return slope * patch * lerp(.74f, 1.06f, _Flow.w);
            }

            float2 WakeSlope(float2 position, float4 wake)
            {
                float age = _WaterTime - wake.z;
                if (wake.w <= 0 || age >= 2.15f)
                    return 0;

                float2 delta = position - wake.xy - _Flow.xy * (_Flow.z * age);
                float radius = length(delta);
                float front = .10f + 1.12f * age;
                float offset = radius - front;
                float width = .18f + .16f * age;
                if (abs(offset) > 2.5f * width)
                    return 0;

                float packet = exp2(-3.5f * offset * offset / (width * width));
                float strength = wake.w * smoothstep(0.0f, .085f, age) * (1 - smoothstep(.23f, 2.15f, age));
                return delta / max(radius, .01f) * (strength * packet * sin(16 * offset));
            }

            float2 RainSlope(float2 position)
            {
                // A jittered impact in each metre cell, with room for the ring to expire before the edge.
                float2 cell = floor(position);
                float3 seed = frac(sin(float3(dot(cell, float2(127.1f, 311.7f)),
                    dot(cell, float2(269.5f, 183.3f)), dot(cell, float2(419.2f, 371.9f)))) * 43758.5453f);
                float2 delta = frac(position) - (.29f + .42f * seed.xy);
                float age = frac(_WaterTime * lerp(.72f, 1.38f, seed.x) + seed.z);
                float radius = length(delta);
                float offset = radius - (.02f + .22f * age);
                float pulse = (1 - smoothstep(.33f, .98f, age)) * smoothstep(0.0f, .09f, age);
                float envelope = 1 - smoothstep(.012f, .043f, abs(offset));
                return delta / max(radius, .01f) * (.19f * pulse * envelope * sin(46 * offset) * _Rain);
            }

            float4 Frag(v2f_img input) : SV_Target
            {
                float2 position = _WorldRect.xy + input.uv * _WorldRect.zw;
                float2 slope = AmbientSlope(position);
                [unroll]
                for (int i = 0; i < 10; i++)
                    slope += WakeSlope(position, _Wakes[i]);
                if (_Rain > .002f)
                    slope += RainSlope(position);

                float3 normal = normalize(float3(-slope, 1));
                // HDRP's RG/AG decoder multiplies red by alpha.
                return float4(normal * .5f + .5f, 1);
            }
            ENDHLSL
        }
    }
}
