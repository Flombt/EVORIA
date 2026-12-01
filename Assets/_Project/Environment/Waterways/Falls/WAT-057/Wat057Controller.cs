using System;
using UnityEngine;
using UnityEngine.Rendering;

namespace Evoria.Waterways.Wat057
{
    [Serializable]
    public sealed class Wat057Profile
    {
        public float heightM, nominalQ, lipSpeedMps, gravityMps2, impactS, impactZ, outletHeadM, basinDepthM;
        public float pulseStartS, pulseDurationS, pulseAmplitude, mistLifetimeS;
        public float[] mistCenterM, mistHalfExtentM, windMps, windStressMps, fragmentationM;
        public Lod[] lods;
        public Port[] ports;

        [Serializable] public sealed class Lod
        {
            public float startM, transitionStartM, transitionEndM;
            public int spray, mist;
        }

        [Serializable] public sealed class Port
        {
            public string id, role, connectionClass, crossSectionId;
            public float[] positionM, outwardNormal;
            public float widthM, bedYM, waterYM, depthM, outwardDischargeM3S, outwardMeanSpeedMps;
        }

        public static Vector3 Point(float[] values) => new Vector3(values[0], values[1], values[2]);
    }

    [DisallowMultipleComponent]
    public sealed class Wat057Controller : MonoBehaviour
    {
        public TextAsset profileJson;
        public Renderer[] sheet = new Renderer[3];
        public Renderer approach, pool, tailrace, mist, spray;
        public Material sheetOpaque, sheetAlpha;
        public Transform inlet, lip, impact, outlet;
        public Camera observer;
        [SerializeField] bool playOnLoad = true;
        [Min(0)] public float timeSeconds;
        public bool waterVisible = true, useTransparency = true, mistVisible = true, sprayVisible = true;
        public bool stressWind, allowFarTransparencyForTest;
        public bool ExternallyDriven { get; set; }

        static readonly int TimeId = Shader.PropertyToID("_WatTime");
        static readonly int ImpactId = Shader.PropertyToID("_WatImpact");
        static readonly int FlightId = Shader.PropertyToID("_WatFlight");
        static readonly int SignalId = Shader.PropertyToID("_WatSignal");
        static readonly int QualityId = Shader.PropertyToID("_WatLod");

        Wat057Profile data;
        MaterialPropertyBlock block;
        CardMesh mistMesh, sprayMesh;
        float? pausedAt;

        public Wat057Profile Profile
        {
            get
            {
                if (data == null && profileJson)
                    data = JsonUtility.FromJson<Wat057Profile>(profileJson.text);
                return data;
            }
        }
        public int CurrentLod { get; private set; }
        public int MistCards { get; private set; }
        public int SprayCards { get; private set; }
        public int ClippedMistCards { get; private set; }
        public bool AnyMistVertexOutsideBounds { get; private set; }
        public float PulseAtLip => Pulse(timeSeconds);
        public float PulseAtImpact => Pulse(timeSeconds - Profile.impactS);
        public float CrestDischarge => Profile.nominalQ * (1f + Profile.pulseAmplitude * PulseAtLip);
        public float BasinInflux => Profile.nominalQ * (1f + Profile.pulseAmplitude * PulseAtImpact);

        void Awake()
        {
            if (Profile == null)
            {
                Debug.LogError("WAT-057 nécessite son profil SI.", this);
                enabled = false;
                return;
            }
            if (!playOnLoad)
                pausedAt = timeSeconds;
            block = new MaterialPropertyBlock();
            mistMesh = new CardMesh(mist.GetComponent<MeshFilter>(), Profile.lods[0].mist);
            sprayMesh = new CardMesh(spray.GetComponent<MeshFilter>(), Profile.lods[0].spray);
        }

        void OnDestroy()
        {
            mistMesh?.Release();
            sprayMesh?.Release();
        }

        public void SetTime(float seconds)
        {
            pausedAt = Mathf.Max(0, seconds);
            timeSeconds = pausedAt.Value;
        }

        public void ResumeClock() { pausedAt = null; }

        public float Pulse(float seconds)
        {
            float phase = (seconds - Profile.pulseStartS) / Profile.pulseDurationS;
            if (phase <= 0 || phase >= 1)
                return 0;
            float sine = Mathf.Sin(phase * Mathf.PI);
            return sine * sine;
        }

        public int SelectLod(float distance)
        {
            if (distance < Profile.lods[1].startM)
                return 0;
            return distance < Profile.lods[2].startM ? 1 : 2;
        }

        void LateUpdate()
        {
            if (ExternallyDriven)
                return;
            timeSeconds = pausedAt ?? (timeSeconds + Time.deltaTime);
            if (!observer)
                observer = Camera.main;
            if (!observer)
                return;
            Refresh(observer);
        }

        public void Refresh(Camera camera)
        {
            Vector3 localCamera = transform.InverseTransformPoint(camera.transform.position);
            float height = Mathf.Clamp(localCamera.y, 0, Profile.heightM);
            float along = Mathf.Sqrt(2 * (Profile.heightM - height) / Profile.gravityMps2) * Profile.lipSpeedMps;
            float distance = Vector3.Distance(localCamera, new Vector3(0, height, along));
            int level = SelectLod(distance);
            CurrentLod = level;
            Wat057Profile.Lod lod = Profile.lods[level];
            bool visible = waterVisible && distance < Profile.lods[2].transitionEndM;
            float lowDetail = level + (level < 2 ? Mathf.InverseLerp(lod.transitionStartM, lod.transitionEndM, distance) : 0);
            float farFade = 1 - Mathf.InverseLerp(Profile.lods[2].transitionStartM, Profile.lods[2].transitionEndM, distance);
            block.Clear();
            block.SetFloat(TimeId, timeSeconds);
            block.SetFloat(ImpactId, Profile.impactZ);
            block.SetFloat(FlightId, Profile.impactS);
            block.SetFloat(SignalId, PulseAtImpact);
            block.SetFloat(QualityId, lowDetail);
            for (int i = 0; i < sheet.Length; i++)
                sheet[i].enabled = visible && i == level;
            if (visible)
            {
                Material wanted = useTransparency && (level < 2 || allowFarTransparencyForTest) ? sheetAlpha : sheetOpaque;
                if (sheet[level].sharedMaterial != wanted)
                    sheet[level].sharedMaterial = wanted;
                sheet[level].SetPropertyBlock(block);
            }
            Apply(approach, visible);
            Apply(pool, visible);
            Apply(tailrace, visible);
            Apply(mist, visible && mistVisible && lod.mist > 0);
            Apply(spray, visible && sprayVisible && lod.spray > 0);
            MistCards = SprayCards = ClippedMistCards = 0;
            AnyMistVertexOutsideBounds = false;
            Vector3 right = transform.InverseTransformDirection(camera.transform.right);
            Vector3 up = transform.InverseTransformDirection(camera.transform.up);
            if (mist.enabled)
                UpdateMist(lod.mist, farFade, right, up);
            if (spray.enabled)
                UpdateSpray(lod.spray, right, up);
        }

        void Apply(Renderer target, bool visible)
        {
            target.enabled = visible;
            if (visible)
                target.SetPropertyBlock(block);
        }

        void UpdateMist(int count, float fade, Vector3 right, Vector3 up)
        {
            Vector3 center = Wat057Profile.Point(Profile.mistCenterM);
            Vector3 half = Wat057Profile.Point(Profile.mistHalfExtentM);
            Vector3 wind = Wat057Profile.Point(stressWind ? Profile.windStressMps : Profile.windMps);
            var box = new Bounds(center, 2 * half);
            for (int i = 0; i < count; i++)
            {
                float phase = Mathf.Repeat(timeSeconds / Profile.mistLifetimeS + i * .618034f, 1);
                float spread = .66f + phase * .94f;
                float angle = i * 2.399963f;
                var p = new Vector3(Mathf.Cos(angle) * spread * 1.63f, .29f + 2.36f * phase,
                                    Profile.impactZ + .63f + Mathf.Sin(angle) * spread);
                p += wind * (phase * Profile.mistLifetimeS);
                float radius = (1.01f + .86f * phase) * (count == 2 ? 1.26f : 1);
                Vector3 edge = p - box.center;
                var envelope = new Vector3(Mathf.Abs(right.x) + Mathf.Abs(up.x),
                                           Mathf.Abs(right.y) + Mathf.Abs(up.y),
                                           Mathf.Abs(right.z) + Mathf.Abs(up.z));
                float legal = radius;
                for (int axis = 0; axis < 3; axis++)
                    if (envelope[axis] > .0001f)
                        legal = Mathf.Min(legal, (half[axis] - Mathf.Abs(edge[axis]) - .025f) / envelope[axis]);
                if (legal < radius - .0001f)
                    ClippedMistCards++;
                if (legal <= .02f)
                    continue;
                float life = Mathf.Sin(Mathf.PI * phase);
                float alpha = life * fade * (count == 2 ? .54f : .30f) * Mathf.Clamp01(legal / radius);
                AnyMistVertexOutsideBounds |= !mistMesh.Add(p, right * legal, up * legal * .90f, alpha, box);
                MistCards++;
            }
            mistMesh.Upload(box);
        }

        void UpdateSpray(int count, Vector3 right, Vector3 up)
        {
            var box = new Bounds(new Vector3(0, 3.3f, Profile.impactZ - .65f), new Vector3(12, 14, 14));
            for (int i = 0; i < count; i++)
            {
                float jitter = Mathf.Repeat(i * .7548777f, 1);
                float phase = Mathf.Repeat(timeSeconds * (.75f + .24f * jitter) + i * .618034f, 1);
                float angle = i * 2.399963f;
                float height = phase * (4.2f + jitter * 2.1f - 6.2f * phase);
                float extent = (.85f + 3.6f * jitter) * phase;
                Vector3 p = new Vector3(extent * Mathf.Cos(angle) + .43f * phase, height,
                                        Profile.impactZ + extent * Mathf.Sin(angle));
                if (i % 3 == 0)
                {
                    float first = Mathf.Sqrt(2 * Profile.fragmentationM[1] / Profile.gravityMps2);
                    float t = Mathf.Lerp(first, Profile.impactS, phase);
                    p = new Vector3(Mathf.Cos(angle) * (2 + 1.05f * phase),
                                    Profile.heightM - .5f * Profile.gravityMps2 * t * t,
                                    Profile.lipSpeedMps * t + jitter * .35f);
                }
                if (p.y < .015f)
                    continue;
                float scale = (.025f + .051f * jitter) * (1 + .26f * PulseAtImpact);
                sprayMesh.Add(p, right * scale, up * scale * 1.8f, .66f * (1 - phase * .64f), box);
                SprayCards++;
            }
            sprayMesh.Upload(box);
        }

        sealed class CardMesh
        {
            readonly Mesh mesh;
            readonly Vector3[] vertices;
            readonly Vector2[] uv;
            readonly Color32[] colors;
            readonly int[] indices;
            int filled;

            public CardMesh(MeshFilter owner, int max)
            {
                mesh = new Mesh { name = "WAT-057 · transient cards" };
                mesh.MarkDynamic();
                owner.sharedMesh = mesh;
                vertices = new Vector3[max * 4];
                uv = new Vector2[max * 4];
                colors = new Color32[max * 4];
                indices = new int[max * 6];
                for (int i = 0; i < max; i++)
                {
                    int n = i * 4;
                    uv[n] = Vector2.zero; uv[n + 1] = Vector2.right;
                    uv[n + 2] = Vector2.one; uv[n + 3] = Vector2.up;
                    int t = i * 6;
                    indices[t] = n; indices[t + 1] = n + 2; indices[t + 2] = n + 1;
                    indices[t + 3] = n; indices[t + 4] = n + 3; indices[t + 5] = n + 2;
                }
            }

            public bool Add(Vector3 p, Vector3 right, Vector3 up, float alpha, Bounds legal)
            {
                int n = filled++ * 4;
                vertices[n] = p - right - up;
                vertices[n + 1] = p + right - up;
                vertices[n + 2] = p + right + up;
                vertices[n + 3] = p - right + up;
                byte a = (byte)Mathf.RoundToInt(Mathf.Clamp01(alpha) * 255);
                bool inside = true;
                for (int j = n; j < n + 4; j++)
                {
                    colors[j] = new Color32(255,255,255,a);
                    inside &= legal.Contains(vertices[j]);
                }
                return inside;
            }

            public void Upload(Bounds bounds)
            {
                mesh.Clear();
                int size = 4 * filled;
                mesh.SetVertices(vertices, 0, size);
                mesh.SetUVs(0, uv, 0, size);
                mesh.SetColors(colors, 0, size);
                mesh.SetIndices(indices, 0, 6 * filled, MeshTopology.Triangles, 0, false);
                mesh.bounds = bounds;
                filled = 0;
            }

            public void Release() => UnityEngine.Object.Destroy(mesh);
        }
    }
}
