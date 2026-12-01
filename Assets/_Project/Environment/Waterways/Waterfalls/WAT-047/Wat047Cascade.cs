using System.Collections.Generic;
using UnityEngine;

namespace Evoria.Waterways
{
    [DisallowMultipleComponent]
    public sealed class Wat047Cascade : MonoBehaviour
    {
        public Wat047Profile profile;
        [SerializeField, Range(0, 1)] private int stateIndex;
        public Transform inlet, outlet, lip, impact;
        public MeshFilter approachFilter, sheetFilter, basinFilter, foamFilter, dropletFilter, mistFilter;
        [SerializeField] private Camera viewCamera;

        private const float Tau = Mathf.PI * 2f;
        private const int FoamCount = 26, DropletCount = 36, MistCount = 9;
        private static readonly int ThicknessMap = Shader.PropertyToID("_ThicknessMap");
        private static readonly int ThicknessRemap = Shader.PropertyToID("_ThicknessRemap");
        private static readonly int AlphaColor = Shader.PropertyToID("_UnlitColor");
        private static readonly int NormalScale = Shader.PropertyToID("_NormalScale");
        private MeshBand approach, sheet, distantSheet, basin;
        private MeshBand foam, droplets, mist;
        private MaterialPropertyBlock waterProperties, mistProperties;
        private Renderer sheetRenderer, foamRenderer, mistRenderer, dropletRenderer;
        private float clock;
        private bool externallyClocked;
        private bool wasMeshOwned;

        public Wat047Profile.State State => profile.hydraulic.states[stateIndex];
        public int CurrentSheetTriangles { get; private set; }
        public int ActiveDroplets { get; private set; }
        public int ActiveMistQuads { get; private set; }
        public float MistWeight { get; private set; }
        public float DropletWeight { get; private set; }
        public float FlightSeconds => profile.FlightTime(State);
        public float FoamOnsetSeconds => profile.hydraulic.firstReleaseS + FlightSeconds + profile.hydraulic.foamDelayS;
        public Vector2 UnconnectableZRange => new(profile.hydraulic.lipZM, profile.ImpactZ(State));
        public bool IsConnectionZone(float localZ) =>
            Mathf.Abs(localZ - inlet.localPosition.z) <= .005f || Mathf.Abs(localZ - outlet.localPosition.z) <= .005f;
        public float TimeSeconds => clock;
        public bool FreezeLod { get; set; }
        public int LayerMask { get; set; } = 7;

        private sealed class MeshBand
        {
            public readonly Mesh Mesh;
            public readonly Vector3[] Points;
            public readonly int[] Indices;
            private readonly Vector2[] uv;
            private bool initialized;

            public MeshBand(string name, int count, int[] indices, Vector2[] texcoords)
            {
                Mesh = new Mesh { name = name };
                Mesh.MarkDynamic();
                Points = new Vector3[count];
                Indices = indices;
                uv = texcoords;
            }

            public void Push(Bounds bounds, bool surfaceNormals)
            {
                Mesh.SetVertices(Points);
                if (!initialized)
                {
                    Mesh.SetUVs(0, uv);
                    Mesh.SetTriangles(Indices, 0, false);
                    initialized = true;
                }
                Mesh.bounds = bounds;
                if (surfaceNormals)
                {
                    Mesh.RecalculateNormals();
                    Mesh.RecalculateTangents();
                }
            }
        }

        private void OnEnable()
        {
            if (!Ready())
                return;
            wasMeshOwned = true;
            Allocate();
            ApplyState(stateIndex);
            Evaluate(0, 0);
        }

        private bool Ready()
        {
            return profile != null && profile.hydraulic != null && profile.hydraulic.states?.Length == 2 &&
                   inlet && outlet && lip && impact && approachFilter && sheetFilter && basinFilter &&
                   foamFilter && dropletFilter && mistFilter;
        }

        private void OnDisable()
        {
            if (!wasMeshOwned)
                return;
            foreach (var band in new[] { approach, sheet, distantSheet, basin, foam, droplets, mist })
                Release(band.Mesh);
            wasMeshOwned = false;
        }

        private static void Release(Mesh mesh)
        {
            if (Application.isPlaying)
                Destroy(mesh);
            else
                DestroyImmediate(mesh);
        }

        private void LateUpdate()
        {
            if (wasMeshOwned && !externallyClocked)
                Evaluate(clock + Time.deltaTime);
        }

        private void Allocate()
        {
            approach = MakeGrid("Approach", 18, 18, false);
            sheet = MakeGrid("Closed water sheet", 32, 24, true);
            distantSheet = MakeGrid("Closed water sheet (distance)", 16, 12, true);
            basin = MakeGrid("Basin / outlet", 34, 24, false);
            foam = MakeFx("Transported foam", FoamCount, true);
            droplets = MakeFx("Ballistic droplet quads", DropletCount, false);
            mist = MakeFx("Fine mist quads", MistCount, false);
            approachFilter.sharedMesh = approach.Mesh;
            basinFilter.sharedMesh = basin.Mesh;
            foamFilter.sharedMesh = foam.Mesh;
            dropletFilter.sharedMesh = droplets.Mesh;
            mistFilter.sharedMesh = mist.Mesh;
            sheetRenderer = sheetFilter.GetComponent<Renderer>();
            foamRenderer = foamFilter.GetComponent<Renderer>();
            mistRenderer = mistFilter.GetComponent<Renderer>();
            dropletRenderer = dropletFilter.GetComponent<Renderer>();
            waterProperties = new MaterialPropertyBlock();
            mistProperties = new MaterialPropertyBlock();
        }

        public void SetState(int index)
        {
            if (wasMeshOwned)
                ApplyState(index);
            else
                stateIndex = Mathf.Clamp(index, 0, 1);
        }

        private void ApplyState(int index)
        {
            stateIndex = Mathf.Clamp(index, 0, 1);
            var data = profile.hydraulic;
            inlet.localPosition = new Vector3(0, State.approachStageM, data.ports[0].zM);
            outlet.localPosition = new Vector3(0, State.outletStageM, data.ports[1].zM);
            lip.localPosition = new Vector3(0, State.lipStageM, data.lipZM);
            impact.localPosition = new Vector3(0, State.outletStageM, profile.ImpactZ(State));
            var map = index == 0 ? profile.nominalThickness : profile.lowThickness;
            if (map != null)
                waterProperties.SetTexture(ThicknessMap, map);
            waterProperties.SetVector(ThicknessRemap,
                new Vector4(0, State.dischargeM3S / (State.lipWidthM * State.lipSpeedMps), 0, 0));
        }

        public void SetManualClock(bool enabled) => externallyClocked = enabled;

        private static MeshBand MakeGrid(string label, int rows, int columns, bool closed)
        {
            int side = (rows + 1) * (columns + 1);
            var uv = new Vector2[side * (closed ? 2 : 1)];
            var indices = new List<int>(rows * columns * (closed ? 12 : 6));
            for (int v = 0; v <= rows; v++)
            for (int u = 0; u <= columns; u++)
            {
                int i = v * (columns + 1) + u;
                uv[i] = new Vector2(u / (float)columns, v / (float)rows);
                if (closed) uv[side + i] = uv[i];
                if (v == rows || u == columns) continue;
                int next = i + columns + 1;
                AddQuad(indices, i, next, next + 1, i + 1);
                if (closed) AddQuad(indices, side + i + 1, side + next + 1, side + next, side + i);
            }
            if (closed)
            {
                var rim = new List<int>(2 * (rows + columns));
                for (int i = columns; i >= 0; i--) rim.Add(i);
                for (int i = 1; i <= rows; i++) rim.Add(i * (columns + 1));
                for (int i = 1; i <= columns; i++) rim.Add(rows * (columns + 1) + i);
                for (int i = rows - 1; i > 0; i--) rim.Add(i * (columns + 1) + columns);
                for (int i = 0; i < rim.Count; i++)
                {
                    int a = rim[i], b = rim[(i + 1) % rim.Count];
                    AddQuad(indices, b, a, side + a, side + b);
                }
            }
            return new MeshBand(label, uv.Length, indices.ToArray(), uv);
        }

        private static void AddQuad(List<int> t, int a, int b, int c, int d)
        {
            t.Add(a); t.Add(b); t.Add(c);
            t.Add(a); t.Add(c); t.Add(d);
        }

        private static MeshBand MakeFx(string name, int count, bool ribbons)
        {
            int segments = ribbons ? 5 : 1;
            var uv = new Vector2[count * (segments + 1) * 2];
            var indices = new List<int>(count * segments * 6);
            for (int i = 0; i < count; i++)
            for (int j = 0; j <= segments; j++)
            {
                int o = i * (segments + 1) * 2 + j * 2;
                uv[o] = new Vector2(0, j / (float)segments);
                uv[o + 1] = new Vector2(1, j / (float)segments);
                if (j < segments) AddQuad(indices, o, o + 2, o + 3, o + 1);
            }
            return new MeshBand(name, uv.Length, indices.ToArray(), uv);
        }

        public void Evaluate(float seconds, float distance = -1)
        {
            if (!wasMeshOwned)
                return;
            clock = seconds;
            Camera cam = viewCamera != null ? viewCamera : Camera.main;
            if (distance < 0)
                distance = cam == null ? 0 : Vector3.Distance(cam.transform.position, impact.position);
            if (FreezeLod)
                distance = 0;
            var viewer = cam ? transform.InverseTransformDirection(cam.transform.forward) : Vector3.forward;
            var right = cam ? transform.InverseTransformDirection(cam.transform.right) : Vector3.right;
            var up = cam ? transform.InverseTransformDirection(cam.transform.up) : Vector3.up;
            MistWeight = 1 - Mathf.SmoothStep(0, 1, (distance - 4f) / 1.5f);
            DropletWeight = 1 - Mathf.SmoothStep(0, 1, (distance - 9f) / 3f);

            float phase = Mathf.Repeat(clock / .8f, 1f);
            FillWaterPlane(approach, 18, 18, true, phase);
            FillWaterPlane(basin, 34, 24, false, phase);
            MeshBand geometry = distance < 18 ? sheet : distantSheet;
            FillSheet(geometry, geometry == sheet ? 32 : 16, geometry == sheet ? 24 : 12, phase);
            sheetFilter.sharedMesh = geometry.Mesh;
            CurrentSheetTriangles = geometry.Indices.Length / 3;
            waterProperties.SetFloat(NormalScale, .88f + .12f * Mathf.Cos(Tau * phase));
            sheetRenderer.SetPropertyBlock(waterProperties);

            float afterImpact = Mathf.Repeat(clock - FoamOnsetSeconds, profile.hydraulic.pulsePeriodS);
            FillFoam(afterImpact);
            FillAir(afterImpact, viewer, right, up);
        }

        private void FillSheet(MeshBand band, int rows, int cols, float phase)
        {
            var data = profile.hydraulic;
            float time = FlightSeconds;
            int side = (rows + 1) * (cols + 1);
            for (int row = 0; row <= rows; row++)
            {
                float v = row / (float)rows;
                float t = v * time;
                float vz = data.gravityMps2 * t;
                float speed = Mathf.Sqrt(State.lipSpeedMps * State.lipSpeedMps + vz * vz);
                float depth = State.dischargeM3S / (State.lipWidthM * speed);
                var normal = new Vector3(0, State.lipSpeedMps / speed, vz / speed);
                var origin = new Vector3(0, State.lipStageM - .5f * data.gravityMps2 * t * t,
                    data.lipZM + State.lipSpeedMps * t);
                float env = Mathf.Max(0, Mathf.Sin(Mathf.PI * v));
                float width = State.lipWidthM * (1f + env * (.008f * Mathf.Cos(17.6f * v - Tau * phase) - .012f * v));
                for (int col = 0; col <= cols; col++)
                {
                    float u = col / (float)cols;
                    float broad = Mathf.Sin(Tau * (u * 7.7f + v * .85f) + .42f * Mathf.Sin(27 * u + 9 * v));
                    float motion = Mathf.Sin(Tau * (3 * v - phase) + 5 * u) + .39f * Mathf.Sin(Tau * (6 * v - 2 * phase) - 27 * u);
                    float offset = env * (.00165f * broad + .0013f * motion);
                    int i = row * (cols + 1) + col;
                    band.Points[i] = origin + new Vector3((u - .5f) * width, 0, 0) + normal * offset;
                    band.Points[side + i] = band.Points[i] - normal * depth;
                }
            }
            band.Push(new Bounds(new Vector3(0, -.28f, .66f), new Vector3(.76f, .68f, .76f)), true);
        }

        private void FillWaterPlane(MeshBand band, int rows, int cols, bool up, float phase)
        {
            var data = profile.hydraulic;
            for (int j = 0; j <= rows; j++)
            {
                float v = j / (float)rows;
                float z = up ? data.lipZM * v : Mathf.Lerp(data.basinStartM, data.outletZM, v);
                float width = up ? Mathf.Lerp(State.portWidthM, State.lipWidthM, Mathf.SmoothStep(0, 1, v)) : profile.SectionWidth(State, z);
                float impactZ = impact.localPosition.z;
                float height = up ? Mathf.Lerp(State.approachStageM, State.lipStageM, Mathf.SmoothStep(0, 1, v)) : State.outletStageM;
                for (int i = 0; i <= cols; i++)
                {
                    float u = i / (float)cols;
                    float x = (u - .5f) * width;
                    float env = up ? Mathf.Pow(Mathf.Sin(Mathf.PI * v), 2) : Mathf.Min(1, Mathf.Min(v * 19, (1 - v) * 8));
                    float r = Mathf.Sqrt(.72f * x * x + 1.4f * (z - impactZ) * (z - impactZ));
                    float wave = up
                        ? .0028f * Mathf.Sin(Tau * (z * 8 - phase) + u * 8)
                        : .0042f * Mathf.Exp(-3.2f * r) * Mathf.Sin(Tau * (r * 11.4f - phase)) + .0019f * Mathf.Sin(Tau * (z * 4.9f - phase) + u * 13);
                    band.Points[j * (cols + 1) + i] = new Vector3(x, height + env * wave, z);
                }
            }
            band.Push(new Bounds(new Vector3(0, -.25f, .9f), new Vector3(1.1f, 1f, 2f)), true);
        }

        private void FillFoam(float pulseAge)
        {
            for (int i = 0; i < FoamCount; i++)
            {
                float early = i < 9 ? .035f * Hash(i + 33) : .15f + 1.1f * Hash(i + 33);
                float t = Mathf.Repeat(pulseAge - early, profile.hydraulic.pulsePeriodS);
                float strength = Mathf.SmoothStep(.25f, 1, t / .13f) * (1 - Mathf.SmoothStep(0, 1, (t - .56f) / .64f));
                float cross = (Hash(i * 3 + 10) - .5f) * State.lipWidthM * (.79f + .14f * t);
                float centerZ = impact.localPosition.z + .017f + .09f * Hash(i * 3 + 11) + t * .23f;
                float span = Mathf.Lerp(.025f, .125f, Hash(i * 3 + 12)) * strength;
                for (int j = 0; j <= 5; j++)
                {
                    float fraction = j / 5f;
                    float x = cross + .009f * Mathf.Sin(j * .76f + i);
                    float w = strength * Mathf.Lerp(.004f, .014f, Hash(i + 543)) * Mathf.Sin(Mathf.PI * (.06f + .88f * fraction));
                    var p = new Vector3(x, State.outletStageM + .008f + .002f * Mathf.Cos(Tau * fraction + i), centerZ + span * fraction);
                    int offset = (i * 6 + j) * 2;
                    foam.Points[offset] = p - Vector3.right * w;
                    foam.Points[offset + 1] = p + Vector3.right * w;
                }
            }
            foam.Push(new Bounds(new Vector3(0, -.5f, 1.1f), new Vector3(.92f, .12f, .97f)), false);
            foamRenderer.enabled = (LayerMask & 1) != 0;
        }

        private void FillAir(float afterImpact, Vector3 viewer, Vector3 right, Vector3 up)
        {
            ActiveDroplets = 0;
            ActiveMistQuads = 0;
            bool fine = (LayerMask & 2) != 0 && DropletWeight > 0;
            bool haze = (LayerMask & 4) != 0 && MistWeight > 0;
            dropletRenderer.enabled = fine;
            mistRenderer.enabled = haze;
            if (fine)
            {
                for (int i = 0; i < DropletCount; i++)
                {
                    float t = afterImpact - Hash(i + 9) * .10f;
                    float h = (.64f + .53f * Hash(i + 84)) * t - 2.4f * t * t;
                    float alive = t >= 0 && t < .44f && h >= -.01f ? (1f - t * 1.55f) : 0f;
                    if (alive > 0) ActiveDroplets++;
                    float x = (Hash(i + 32) - .5f) * State.lipWidthM * .92f + (Hash(i + 26) - .5f) * t * .52f;
                    var p = impact.localPosition + new Vector3(x, h + .006f, .023f + t * (.22f + .33f * Hash(i + 37)));
                    float radius = (.004f + .0059f * Hash(i * 3 + 51)) * alive * DropletWeight;
                    Billboard(droplets, i, p - viewer * .002f, right * radius, up * radius * 1.35f);
                }
                droplets.Push(new Bounds(new Vector3(0, -.34f, 1f), new Vector3(1, .52f, 1)), false);
            }
            if (haze)
            {
                for (int i = 0; i < MistCount; i++)
                {
                    float age = Mathf.Repeat(afterImpact - .10f - .063f * i, profile.hydraulic.pulsePeriodS);
                    float s = Mathf.SmoothStep(0, 1, age / .16f) * (1 - Mathf.SmoothStep(0, 1, (age - .25f) / .46f));
                    if (s > 0) ActiveMistQuads++;
                    var p = impact.localPosition + new Vector3(State.lipWidthM * (Hash(i + 119) - .5f), .023f + .082f * age, .055f + .16f * age);
                    Billboard(mist, i, p, right * (.067f + .02f * age) * s, up * (.03f + .029f * age) * s);
                }
                mist.Push(new Bounds(new Vector3(0, -.39f, 1.1f), new Vector3(1, .52f, 1)), false);
                mistProperties.SetColor(AlphaColor, new Color(.86f, .96f, .95f, .16f * MistWeight));
                mistRenderer.SetPropertyBlock(mistProperties);
            }
        }

        private static void Billboard(MeshBand band, int i, Vector3 p, Vector3 right, Vector3 up)
        {
            int n = i * 4;
            band.Points[n] = p - right - up;
            band.Points[n + 1] = p + right - up;
            band.Points[n + 2] = p - right + up;
            band.Points[n + 3] = p + right + up;
        }

        // Serializes a rest pose for the prefab's editor preview.
        public Mesh[] CopyRestMeshes()
        {
            if (Application.isPlaying || wasMeshOwned || !Ready())
                throw new System.InvalidOperationException("The rest pose can only be baked on a configured authoring object.");
            Allocate();
            wasMeshOwned = true;
            ApplyState(stateIndex);
            Evaluate(1.10f, 0);
            var copies = new[] { Instantiate(approach.Mesh), Instantiate(sheet.Mesh), Instantiate(basin.Mesh),
                Instantiate(foam.Mesh), Instantiate(droplets.Mesh), Instantiate(mist.Mesh) };
            OnDisable();
            return copies;
        }

        private static float Hash(int index)
        {
            uint x = unchecked((uint)index * 747796405u + 2891336453u);
            x = ((x >> ((int)(x >> 28) + 4)) ^ x) * 277803737u;
            return ((x >> 22) ^ x) / (float)uint.MaxValue;
        }
    }
}
