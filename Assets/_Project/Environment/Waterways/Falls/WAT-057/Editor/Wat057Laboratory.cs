using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using Object = UnityEngine.Object;

namespace Evoria.Waterways.Wat057.Editor
{
    static class Wat057Laboratory
    {
        const string Root = "Assets/_Project/Environment/Waterways/Falls/WAT-057";
        const string LabPath = Root + "/Validation/WAT057-Ravin-laboratoire.unity";
        const string PrefabPath = Root + "/WAT057-Grande-chute.prefab";

        [MenuItem("EVORIA/Waterways/Reconstruire le laboratoire WAT-057")]
        public static void Generate()
        {
            Directory.CreateDirectory(Root + "/Generated");
            Directory.CreateDirectory(Root + "/Validation");
            AssetDatabase.Refresh();
            var profileAsset = AssetDatabase.LoadAssetAtPath<TextAsset>(Root + "/RuntimeProfile.json");
            var profile = JsonUtility.FromJson<Wat057Profile>(profileAsset.text);
            var core = LoadModel("WaterfallMeshes");
            var ravine = LoadModel("RavineFixture");
            var flowShader = AssetDatabase.LoadAssetAtPath<Shader>(Root + "/WAT057Flow.shader");
            if (!flowShader)
                throw new InvalidOperationException("Shader WAT-057 absent");
            if (ShaderUtil.ShaderHasError(flowShader))
                throw new InvalidOperationException(string.Join("\n",ShaderUtil.GetShaderMessages(flowShader)
                    .Select(msg => $"{msg.severity} {msg.platform} {msg.file}:{msg.line} {msg.message} {msg.messageDetails}")));
            var sheetAlpha = Flow(flowShader, "WaterSheet_alpha", 0, true, 3012);
            var sheetOpaque = Flow(flowShader, "WaterSheet_opaque", 0, false, 2462);
            var approachMat = Flow(flowShader, "CrestWater", 1, false, 2458);
            var poolMat = Flow(flowShader, "BasinWater", 2, false, 2460);
            var tailMat = Flow(flowShader, "TailraceWater", 1, false, 2458);
            var mistMat = Flow(flowShader, "ImpactMist_cards", 3, true, 3072);
            var sprayMat = Flow(flowShader, "Spray_cards", 4, true, 3050);
            var weatherMat = Flow(flowShader, "Weather_cards_lab", 3, true, 3020);
            var stone = LitMaterials();

            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            var source = Object.Instantiate(core);
            var terrainSource = Object.Instantiate(ravine);
            Vector3 origin = source.transform.position;
            Vector3 downstream = (Node(source, "AXIS_1m").position - origin).normalized;
            Vector3 up = (Node(source, "PORT_Lip").position - origin).normalized;
            Vector3 cross = Vector3.Cross(up, downstream).normalized;
            Matrix4x4 toCanonical = Matrix4x4.TRS(origin, Quaternion.LookRotation(downstream, up),
                                                   Vector3.one).inverse;
            Debug.Log(FormattableString.Invariant($"[WAT057] FBX axes right={cross:F3} up={up:F3} flow={downstream:F3}"));

            var root = new GameObject("WAT057_Grande_chute");
            var support = Child(root.transform, "Support de laboratoire").transform;
            var water = Child(root.transform, "Lames éditables importées").transform;
            var ports = Child(root.transform, "Ports SI").transform;
            var effects = Child(root.transform, "Impact et brume bornés").transform;
            var ctl = root.AddComponent<Wat057Controller>();
            ctl.profileJson = profileAsset;
            ctl.sheetAlpha = sheetAlpha;
            ctl.sheetOpaque = sheetOpaque;
            foreach (var piece in source.GetComponentsInChildren<MeshFilter>(true))
            {
                string label = piece.name;
                bool isSheet = label.StartsWith("WaterSheet_L", StringComparison.Ordinal);
                bool isWater = isSheet || label == "ApproachWater" || label == "BasinWater" || label == "Tailrace";
                var canonical = BakeMesh(piece, toCanonical, "Module");
                var result = Renderer(isWater ? water : support, label, canonical);
                if (isSheet)
                {
                    int level = label[^1] - '0';
                    result.sharedMaterial = level == 0 ? sheetAlpha : sheetOpaque;
                    result.enabled = level == 0;
                    ctl.sheet[level] = result;
                }
                else if (label == "ApproachWater")
                {
                    result.sharedMaterial = approachMat; ctl.approach = result;
                }
                else if (label == "BasinWater")
                {
                    result.sharedMaterial = poolMat; ctl.pool = result;
                }
                else if (label == "Tailrace")
                {
                    result.sharedMaterial = tailMat; ctl.tailrace = result;
                }
                else
                {
                    AssignMaterial(result, piece.GetComponent<MeshRenderer>(), stone);
                    result.gameObject.AddComponent<MeshCollider>().sharedMesh = canonical;
                }
                result.shadowCastingMode = isWater ? ShadowCastingMode.Off : ShadowCastingMode.On;
            }
            if (ctl.sheet.Any(r => !r) || !ctl.approach || !ctl.pool || !ctl.tailrace)
                throw new InvalidDataException("Le FBX ne contient pas les lames attendues.");
            ctl.inlet = CopyPort(source, ports, toCanonical, "PORT_In", new Vector3(0, 30, -12), Vector3.back);
            ctl.lip = CopyPort(source, ports, toCanonical, "PORT_Lip", new Vector3(0, 30, 0), Vector3.forward);
            ctl.impact = CopyPort(source, ports, toCanonical, "PORT_Impact", new Vector3(0, 0, profile.impactZ), Vector3.forward);
            ctl.outlet = CopyPort(source, ports, toCanonical, "PORT_Out", new Vector3(0, 0, 23), Vector3.forward);
            ctl.mist = Renderer(effects, "Brume locale, 13.2 × 5.3 × 8.7 m", null);
            ctl.mist.sharedMaterial = mistMat;
            ctl.spray = Renderer(effects, "Éclaboussures et gouttes", null);
            ctl.spray.sharedMaterial = sprayMat;
            ctl.mist.enabled = ctl.spray.enabled = false;
            ctl.mist.shadowCastingMode = ctl.spray.shadowCastingMode = ShadowCastingMode.Off;
            var prefab = PrefabUtility.SaveAsPrefabAsset(root, PrefabPath);
            Object.DestroyImmediate(root);
            Object.DestroyImmediate(source);

            var forest = new GameObject("Forêt · modèle original de laboratoire");
            var terrain = new GameObject("Ravin · modèle original de laboratoire");
            foreach (var piece in terrainSource.GetComponentsInChildren<MeshFilter>(true))
            {
                bool tree = piece.name.StartsWith("Trunks", StringComparison.Ordinal) || piece.name.StartsWith("Needle", StringComparison.Ordinal);
                var instance = Renderer(tree ? forest.transform : terrain.transform, piece.name, piece.sharedMesh);
                Matrix4x4 pose = toCanonical * piece.transform.localToWorldMatrix;
                instance.transform.SetLocalPositionAndRotation(pose.GetColumn(3),pose.rotation);
                instance.transform.localScale = pose.lossyScale;
                AssignMaterial(instance, piece.GetComponent<MeshRenderer>(), stone);
            }
            Object.DestroyImmediate(terrainSource);

            var preview = new GameObject("Caméra de validation");
            preview.tag = "MainCamera";
            var camera = preview.AddComponent<Camera>();
            camera.nearClipPlane = .25f; camera.farClipPlane = 500;
            camera.fieldOfView = 50;
            camera.transform.SetPositionAndRotation(new Vector3(-26,23,68),
                Quaternion.LookRotation(new Vector3(25.3f,-8.6f,-64.2f),Vector3.up));
            var hdCamera = preview.AddComponent<HDAdditionalCameraData>();
            hdCamera.clearColorMode = HDAdditionalCameraData.ClearColorMode.Color;
            hdCamera.backgroundColorHDR = new Color(.21f,.31f,.40f,1);
            hdCamera.antialiasing = HDAdditionalCameraData.AntialiasingMode.FastApproximateAntialiasing;
            var main = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            var mainCtl = main.GetComponent<Wat057Controller>();
            var copies = new Wat057Controller[2];
            for (int i = 0; i < copies.Length; i++)
            {
                var copy = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
                copy.name = $"WAT057_Lointaine_{i + 1}";
                copy.transform.position = new Vector3(i == 0 ? -54 : 54, 0, -22);
                copies[i] = copy.GetComponent<Wat057Controller>();
                copy.SetActive(false);
            }
            var key = Sun("Soleil indépendant", new Vector3(35, -32, 0), 16300, new Color(1,.89f,.75f), true);
            var fill = Sun("Retour ciel indépendant", new Vector3(16, 141, 0), 5600, new Color(.71f,.82f,1), false);
            var weather = Renderer(null, "Météo · 3 voiles locaux d'essai", WeatherMesh());
            weather.sharedMaterial = weatherMat;
            weather.shadowCastingMode = ShadowCastingMode.Off;
            var trial = new GameObject("Validation instrumentée").AddComponent<Wat057Trial>();
            trial.main = mainCtl;
            trial.farPair = copies;
            trial.cameraUnderTest = camera;
            trial.forest = forest;
            trial.terrain = terrain;
            trial.weather = weather.gameObject;
            trial.keyLight = key;
            trial.fillLight = fill;
            trial.atmosphere = new VolumeSkySwitch { cameraData = hdCamera };
            Selection.activeGameObject = main;
            if (SceneView.lastActiveSceneView)
                SceneView.lastActiveSceneView.LookAt(new Vector3(0,14,4), camera.transform.rotation,46);
            EditorSceneManager.SaveScene(scene, LabPath);
            AssetDatabase.SaveAssets();
        }

        public static void BuildPlayer()
        {
            Generate();
            string[] args = System.Environment.GetCommandLineArgs();
            int flag = Array.IndexOf(args, "-wat057Player");
            if (flag < 0 || flag + 1 >= args.Length)
                throw new ArgumentException("Indiquer -wat057Player <exe>");
            if (AssetImporter.GetAtPath("Assets/Plugins/x86_64/Wat057Timestamps.dll") is PluginImporter gpuProbe &&
                !gpuProbe.isPreloaded)
            {
                gpuProbe.isPreloaded = true;
                gpuProbe.SaveAndReimport();
            }
            PlayerSettings.enableFrameTimingStats = true;
            PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64,false);
            PlayerSettings.SetGraphicsAPIs(BuildTarget.StandaloneWindows64,new[] {GraphicsDeviceType.Direct3D12});
            PlayerSettings.defaultScreenWidth = 1920;
            PlayerSettings.defaultScreenHeight = 1080;
            PlayerSettings.fullScreenMode = FullScreenMode.Windowed;
            PlayerSettings.runInBackground = true;
            var result = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = new[] { LabPath },
                target = BuildTarget.StandaloneWindows64,
                locationPathName = args[flag + 1],
                options = BuildOptions.Development,
            });
            if (result.summary.result != BuildResult.Succeeded)
                throw new Exception($"WAT-057 standalone : {result.summary.result}");
            Debug.Log($"[WAT057] Player Win64 : {result.summary.totalSize} octets");
        }

        static GameObject LoadModel(string name)
        {
            string path = Root + "/" + name + ".fbx";
            var import = (ModelImporter)AssetImporter.GetAtPath(path);
            if (!import.isReadable || import.importCameras || import.importLights || !import.bakeAxisConversion)
            {
                import.isReadable = true;
                import.importCameras = false;
                import.importLights = false;
                import.bakeAxisConversion = true;
                import.SaveAndReimport();
            }
            return AssetDatabase.LoadAssetAtPath<GameObject>(path);
        }

        static Transform Node(GameObject source, string name) =>
            source.GetComponentsInChildren<Transform>(true).Single(t => t.name == name);

        static Transform CopyPort(GameObject source, Transform parent, Matrix4x4 convert,
                                  string id, Vector3 expected, Vector3 direction)
        {
            Vector3 p = convert.MultiplyPoint3x4(Node(source,id).position);
            float delta = Vector3.Distance(p,expected);
            Debug.Log(FormattableString.Invariant($"[WAT057] {id} {p:F5} écart={delta:F6} m"));
            if (delta > .02f)
                throw new InvalidDataException(id + " : conversion de coordonnées invalide");
            var node = Child(parent,id).transform;
            node.SetLocalPositionAndRotation(p, Quaternion.LookRotation(direction,Vector3.up));
            return node;
        }

        static GameObject Child(Transform parent, string name)
        {
            var o = new GameObject(name);
            o.transform.SetParent(parent,false);
            return o;
        }

        static MeshRenderer Renderer(Transform parent, string name, Mesh mesh)
        {
            var o = Child(parent,name);
            o.AddComponent<MeshFilter>().sharedMesh = mesh;
            return o.AddComponent<MeshRenderer>();
        }

        static Mesh BakeMesh(MeshFilter node, Matrix4x4 convert, string group)
        {
            Matrix4x4 m = convert * node.transform.localToWorldMatrix;
            Mesh mesh = Object.Instantiate(node.sharedMesh);
            mesh.name = node.name;
            var vertices = mesh.vertices;
            var normals = mesh.normals;
            var tangent = mesh.tangents;
            for (int i = 0; i < vertices.Length; i++)
                vertices[i] = m.MultiplyPoint3x4(vertices[i]);
            for (int i = 0; i < normals.Length; i++)
                normals[i] = m.MultiplyVector(normals[i]).normalized;
            for (int i = 0; i < tangent.Length; i++)
            {
                Vector3 t = m.MultiplyVector(tangent[i]).normalized;
                tangent[i] = new Vector4(t.x,t.y,t.z,tangent[i].w);
            }
            mesh.vertices = vertices;
            if (normals.Length > 0) mesh.normals = normals;
            if (tangent.Length > 0) mesh.tangents = tangent;
            mesh.RecalculateBounds();
            return Save(mesh,group+"_"+node.name+".asset");
        }

        static T Save<T>(T obj, string name) where T : Object
        {
            string sanitized = name.Replace(' ', '_').Replace('·','_');
            string path = $"{Root}/Generated/{sanitized}";
            var previous = AssetDatabase.LoadAssetAtPath<T>(path);
            if (!previous)
            {
                AssetDatabase.CreateAsset(obj,path);
                return obj;
            }
            EditorUtility.CopySerialized(obj,previous);
            Object.DestroyImmediate(obj);
            return previous;
        }

        static Material Flow(Shader shader, string name, int kind, bool blend, int queue)
        {
            var m = new Material(shader) {name = name, renderQueue = queue};
            m.SetFloat("_WatKind",kind);
            m.SetFloat("_WatOpacity",blend ? 1 : 0);
            m.SetFloat("_WriteDepth",blend ? 0 : 1);
            m.SetFloat("_SrcBlend",(float)(blend ? BlendMode.SrcAlpha : BlendMode.One));
            m.SetFloat("_DstBlend",(float)(blend ? BlendMode.OneMinusSrcAlpha : BlendMode.Zero));
            m.SetFloat("_CullMode",kind >= 3 ? 0 : 2);
            return Save(m,name+".mat");
        }

        static Dictionary<string,Material> LitMaterials()
        {
            var names = new Dictionary<string,string> {
                {"StoneGrey","#5C6361"},{"StoneBand","#696659"},{"StoneWet","#364944"},
                {"StoneLichen","#697959"},{"Ground","#596450"},{"Ridge","#4E5C55"},
                {"Trunk","#51473A"},{"NeedlesDark","#374C30"},{"NeedlesLight","#526642"},{"NeedlesWarm","#68754D"}
            };
            var shader = Shader.Find("HDRP/Lit");
            var result = new Dictionary<string,Material>();
            foreach (var pair in names)
            {
                ColorUtility.TryParseHtmlString(pair.Value,out Color color);
                var m = new Material(shader) {name = pair.Key};
                m.SetColor("_BaseColor",color);
                m.SetColor("_EmissiveColor", color * .25f);
                m.SetFloat("_Smoothness",pair.Key == "StoneWet" ? .42f : .16f);
                HDMaterial.ValidateMaterial(m);
                result.Add(pair.Key,Save(m,pair.Key+".mat"));
            }
            return result;
        }

        static void AssignMaterial(Renderer to, Renderer from, Dictionary<string,Material> available)
        {
            var mats = from.sharedMaterials.Select(m => m && available.ContainsKey(m.name)
                                                          ? available[m.name] : available["StoneGrey"]);
            to.sharedMaterials = mats.ToArray();
        }

        static GameObject Sun(string name, Vector3 euler, float power, Color color, bool shadows)
        {
            var o = new GameObject(name);
            o.transform.rotation = Quaternion.Euler(euler);
            var light = o.AddComponent<Light>();
            light.type = LightType.Directional;
            light.color = color;
            light.intensity = power;
            light.shadows = shadows ? LightShadows.Soft : LightShadows.None;
            o.AddComponent<HDAdditionalLightData>();
            return o;
        }

        static Mesh WeatherMesh()
        {
            var positions = new List<Vector3>();
            var colors = new List<Color>();
            var coordinates = new List<Vector2>();
            var tris = new List<int>();
            for (int i = 0; i < 3; i++)
            {
                Vector3 p = new Vector3(-64 + 49*i, 33 + 6*i, -53 + 11*i);
                positions.AddRange(new[] {p + new Vector3(-29,-4,0),p + new Vector3(29,-4,0),
                                          p + new Vector3(29,4,0),p + new Vector3(-29,4,0)});
                colors.AddRange(Enumerable.Repeat(new Color(1,1,1,.28f),4));
                coordinates.AddRange(new[] {Vector2.zero, Vector2.right, Vector2.one, Vector2.up});
                int n = i * 4;
                tris.AddRange(new[] {n,n+2,n+1,n,n+3,n+2});
            }
            var m = new Mesh {name = "Meteo_3_voiles"};
            m.SetVertices(positions); m.SetUVs(0,coordinates);
            m.SetColors(colors); m.SetTriangles(tris,0);
            m.RecalculateNormals();
            return Save(m,"Meteo_3_voiles.asset");
        }
    }
}
