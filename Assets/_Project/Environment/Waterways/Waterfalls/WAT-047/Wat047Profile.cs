using System;
using UnityEngine;

namespace Evoria.Waterways
{
    [CreateAssetMenu(menuName = "Evoria/Waterways/WAT-047 Hydraulic Profile")]
    public sealed class Wat047Profile : ScriptableObject
    {
        [Serializable]
        public sealed class State
        {
            public string id;
            public float dischargeM3S, approachStageM, outletStageM, lipStageM;
            public float portWidthM, lipWidthM, lipSpeedMps, basinWidthFactor;
        }

        [Serializable]
        public sealed class Section
        {
            public float zM, widthM;
        }

        [Serializable]
        public sealed class Port
        {
            public string id, direction, connectionClass;
            public float bedM, zM;
            public float[] outward;
        }

        [Serializable]
        public sealed class Data
        {
            public float gravityMps2, pulsePeriodS, firstReleaseS, foamDelayS;
            public float lipZM, basinStartM, outletZM, crestBedM;
            public Port[] ports;
            public State[] states;
            public Section[] basinSections;
        }

        public Data hydraulic;
        public Texture2D nominalThickness;
        public Texture2D lowThickness;

        public float FlightTime(State state)
        {
            return Mathf.Sqrt(2f * (state.lipStageM - state.outletStageM) / hydraulic.gravityMps2);
        }

        public float ImpactZ(State state) => hydraulic.lipZM + state.lipSpeedMps * FlightTime(state);

        public float PortSpeed(State state, int port)
        {
            float stage = port == 0 ? state.approachStageM : state.outletStageM;
            return state.dischargeM3S / (state.portWidthM * (stage - hydraulic.ports[port].bedM));
        }

        public float ApproachTime(State state)
        {
            return 2f * hydraulic.lipZM / (PortSpeed(state, 0) + state.lipSpeedMps);
        }

        public float SectionWidth(State state, float z)
        {
            var sections = hydraulic.basinSections;
            for (int i = 1; i < sections.Length; i++)
            {
                if (z > sections[i].zM)
                    continue;
                float width = i == sections.Length - 1 ? state.portWidthM : sections[i].widthM * state.basinWidthFactor;
                return Mathf.Lerp(sections[i - 1].widthM * state.basinWidthFactor, width,
                    Mathf.InverseLerp(sections[i - 1].zM, sections[i].zM, z));
            }
            return state.portWidthM;
        }

        public float BasinArea(State state, float fromZ)
        {
            float area = 0;
            var sections = hydraulic.basinSections;
            for (int i = 1; i < sections.Length; i++)
            {
                float a = Mathf.Max(fromZ, sections[i - 1].zM);
                float b = sections[i].zM;
                if (b > a)
                    area += (SectionWidth(state, a) + SectionWidth(state, b)) * .5f * (b - a);
            }
            return area;
        }

        public float BasinTime(State state)
        {
            return BasinArea(state, ImpactZ(state)) * (state.outletStageM - hydraulic.ports[1].bedM) / state.dischargeM3S;
        }

        public Vector3 Trace(State state, float elapsed, float xFraction)
        {
            float approach = ApproachTime(state);
            if (elapsed < approach)
            {
                float inletSpeed = PortSpeed(state, 0);
                float z = inletSpeed * elapsed + .5f * (state.lipSpeedMps - inletSpeed) / approach * elapsed * elapsed;
                float s = Mathf.SmoothStep(0, 1, z / hydraulic.lipZM);
                return new Vector3(xFraction * Mathf.Lerp(state.portWidthM, state.lipWidthM, s),
                    Mathf.Lerp(state.approachStageM, state.lipStageM, s), z);
            }
            float t = elapsed - approach;
            float fall = FlightTime(state);
            if (t <= fall)
                return new Vector3(xFraction * state.lipWidthM, state.lipStageM - .5f * hydraulic.gravityMps2 * t * t,
                    hydraulic.lipZM + state.lipSpeedMps * t);

            float left = ImpactZ(state);
            float right = hydraulic.outletZM;
            float area = BasinArea(state, left);
            float target = Mathf.Min(area, (t - fall) * state.dischargeM3S / (state.outletStageM - hydraulic.ports[1].bedM));
            for (int i = 0; i < 16; i++)
            {
                float mid = (left + right) * .5f;
                if (area - BasinArea(state, mid) < target)
                    left = mid;
                else
                    right = mid;
            }
            return new Vector3(xFraction * state.lipWidthM, state.outletStageM, (left + right) * .5f);
        }
    }
}
