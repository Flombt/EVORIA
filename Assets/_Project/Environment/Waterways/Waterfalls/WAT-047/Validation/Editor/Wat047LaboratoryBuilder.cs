using System;
using System.IO;
using System.Linq;
using System.Reflection;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using Object = UnityEngine.Object;

namespace Evoria.Waterways.Editor
{
    internal static class Wat047LaboratoryBuilder
    {
        private const string Root = "Assets/_Project/Environment/Waterways/Waterfalls/WAT-047";
        private const string Lab = Root + "/Validation";
        private const string ScenePath = Lab + "/WAT-047-Laboratory.unity";

        public static void BuildLocalPlayer()
        {
            string work = System.Environment.GetEnvironmentVariable("EVORIA_WAT047_WORK");
            string source = System.Environment.GetEnvironmentVariable("EVORIA_WAT047_SOURCE");
            if (string.IsNullOrEmpty(work) || string.IsNullOrEmpty(source))
                throw new InvalidOperationException("Set EVORIA_WAT047_WORK and EVORIA_WAT047_SOURCE for the isolated Player build.");
            string projectPath = Path.GetFullPath(".");
            if (Path.GetFullPath(Path.Combine(work, "Project")) != projectPath)
                throw new InvalidOperationException("Use the disposable Unity lab project to prepare this Player.");

            PreparePipeline();
            Generate(Path.Combine(source, "WAT-047.hydraulics.json"));
            PlayerSettings.productName = "EVORIA WAT-047 Laboratory";
            PlayerSettings.SetUseDefaultGraphicsAPIs(BuildTarget.StandaloneWindows64, false);
            PlayerSettings.SetGraphicsAPIs(BuildTarget.StandaloneWindows64, new[] { GraphicsDeviceType.Direct3D12 });
            PlayerSettings.colorSpace = ColorSpace.Linear;
            PlayerSettings.enableFrameTimingStats = true;
            EditorUserBuildSettings.SwitchActiveBuildTarget(BuildTargetGroup.Standalone, BuildTarget.StandaloneWindows64);
            string output = Path.Combine(work, "Player");
            Directory.CreateDirectory(output);
            BuildReport report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = new[] { ScenePath },
                locationPathName = Path.Combine(output, "WAT047.exe"),
                target = BuildTarget.StandaloneWindows64,
                options = BuildOptions.Development,
            });
            Debug.Log($"WAT047_BUILD {report.summary.result} {report.summary.totalErrors} errors, {report.summary.totalWarnings} warnings");
            if (report.summary.result != BuildResult.Succeeded)
                throw new InvalidOperationException("WAT-047 Player build failed.");
        }

        private static void PreparePipeline()
        {
            var pipeline = LoadOrCreate<HDRenderPipelineAsset>(Lab + "/WAT-047-HDRP.asset");
            var so = new SerializedObject(pipeline);
            var settings = so.FindProperty("m_RenderPipelineSettings");
            foreach (string feature in new[] { "supportSSR", "supportSSRTransparent", "supportTransparentDepthPrepass" })
                settings.FindPropertyRelative(feature).boolValue = true;
            settings.FindPropertyRelative("supportRayTracing").boolValue = false;
            so.ApplyModifiedPropertiesWithoutUndo();
            EditorUtility.SetDirty(pipeline);

            var globalType = typeof(HDRenderPipeline).Assembly.GetType("UnityEngine.Rendering.HighDefinition.HDRenderPipelineGlobalSettings");
            var ensure = globalType.GetMethod("Ensure", BindingFlags.Static | BindingFlags.NonPublic);
            ensure.Invoke(null, new object[] { true });
            PlayerSettings.colorSpace = ColorSpace.Linear;
            GraphicsSettings.defaultRenderPipeline = pipeline;
            QualitySettings.renderPipeline = pipeline;
            QualitySettings.vSyncCount = 0;
            AssetDatabase.SaveAssets();
        }

        private static void Generate(string profileJson)
        {
            var profile = LoadOrCreate<Wat047Profile>(Root + "/WAT-047-Profile.asset");
            profile.hydraulic = JsonUtility.FromJson<Wat047Profile.Data>(File.ReadAllText(profileJson));
            EditorUtility.SetDirty(profile);
            var normal = WriteTexture("FlowNormal", true, false, 128, 128, (u, v) =>
            {
                float a = Mathf.Sin(2 * Mathf.PI * (u * 16 + v)) * .055f
                    + Mathf.Sin(2 * Mathf.PI * (u * 24 - v)) * .041f
                    + Mathf.Sin(2 * Mathf.PI * (u * 8 + v * 3)) * .031f;
                float b = Mathf.Cos(2 * Mathf.PI * (u * 7 - v * 9)) * .056f;
                Vector3 n = new Vector3(a, b, 1).normalized;
                return new Color(n.x * .5f + .5f, n.y * .5f + .5f, n.z * .5f + .5f, 1);
            });
            Texture2D ThicknessTexture(string name, Wat047Profile.State state) => WriteTexture(name, false, true, 12, 256, (u, v) =>
            {
                float speed = state.lipSpeedMps;
                float vz = v * profile.FlightTime(state) * profile.hydraulic.gravityMps2;
                float h = speed / Mathf.Sqrt(speed * speed + vz * vz);
                return new Color(h, h, h, 1);
            });
            profile.nominalThickness = ThicknessTexture("Thickness", profile.hydraulic.states[0]);
            profile.lowThickness = ThicknessTexture("ThicknessLow", profile.hydraulic.states[1]);
            var cloud = WriteTexture("MistMask", false, true, 48, 48, (u, v) =>
            {
                float x = 2 * u - 1, y = 2 * v - 1;
                float falloff = Mathf.Clamp01(1 - x * x - y * y);
                float flecks = Mathf.Lerp(.42f, 1, Mathf.PerlinNoise(u * 7.3f, v * 7.1f));
                return new Color(1, 1, 1, falloff * falloff * flecks);
            });
            var sheetMaterial = Water("ClosedSheet", new Color(.73f, .90f, .88f, .19f), normal, profile.nominalThickness, .06452f);
            var poolMaterial = Water("Pool", new Color(.81f, .91f, .89f, .13f), normal, null, .20f);
            var foamMaterial = Lit("ImpactFoam", new Color(.79f, .89f, .88f), .23f);
            foamMaterial.SetFloat("_DoubleSidedEnable", 1);
            HDMaterial.ValidateMaterial(foamMaterial);
            var droplets = Unlit("Droplets", new Color(.79f, .92f, .94f, .65f), true);
            droplets.SetTexture("_UnlitColorMap", cloud);
            var mist = Unlit("FineMist", new Color(.86f, .96f, .95f, .16f), true);
            mist.SetTexture("_UnlitColorMap", cloud);

            EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            var root = new GameObject("WAT-047 Cascade (0 m datum)");
            var fall = root.AddComponent<Wat047Cascade>();
            fall.profile = profile;
            fall.inlet = Child(root.transform, "IN");
            fall.inlet.localRotation = Quaternion.Euler(0, 180, 0);
            fall.outlet = Child(root.transform, "OUT");
            fall.lip = Child(root.transform, "Lip / detachment");
            fall.impact = Child(root.transform, "Basin / impact anchor");
            fall.approachFilter = Surface(root.transform, "Approach", poolMaterial);
            fall.sheetFilter = Surface(root.transform, "Closed falling sheet", sheetMaterial);
            fall.basinFilter = Surface(root.transform, "Receiving surface and outlet", poolMaterial);
            fall.foamFilter = Surface(root.transform, "Impact foam and ribbons", foamMaterial);
            fall.dropletFilter = Surface(root.transform, "Local ballistic droplets", droplets);
            fall.mistFilter = Surface(root.transform, "Local fine mist", mist);
            BakeRestPose(fall);
            string prefabPath = Root + "/WAT-047.prefab";
            PrefabUtility.SaveAsPrefabAsset(root, prefabPath);
            Object.DestroyImmediate(root);

            var actor = (GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(prefabPath));
            actor.name = "WAT-047";
            var ctx = new GameObject("Validation only");
            var lab = ctx.AddComponent<Wat047Laboratory>();
            lab.cascade = actor.GetComponent<Wat047Cascade>();
            lab.fixture = CreateFixture(poolMaterial);
            lab.stage = GameObject.CreatePrimitive(PrimitiveType.Plane);
            lab.stage.name = "Matte test stage";
            lab.stage.transform.position = new Vector3(0, -.81f, .85f);
            lab.stage.transform.localScale = Vector3.one * 22;
            var matte = Lit("LabPlate", new Color(.23f, .247f, .243f), .09f, true);
            lab.stage.GetComponent<Renderer>().sharedMaterial = matte;

            var cameraObject = new GameObject("WAT-047 inspection camera");
            cameraObject.tag = "MainCamera";
            lab.inspection = cameraObject.AddComponent<Camera>();
            lab.inspection.nearClipPlane = .03f;
            lab.inspection.farClipPlane = 110f;
            lab.inspection.fieldOfView = 38;
            AIM(lab.inspection.transform, new Vector3(2.42f, 1.48f, 3.18f), new Vector3(0, -.31f, .89f));
            var cameraData = cameraObject.AddComponent<HDAdditionalCameraData>();
            cameraData.clearColorMode = HDAdditionalCameraData.ClearColorMode.Color;
            cameraData.backgroundColorHDR = Color.white;
            cameraData.antialiasing = HDAdditionalCameraData.AntialiasingMode.SubpixelMorphologicalAntiAliasing;

            lab.sun = Directional("Lab key / sun", new Vector3(1.6f, 3, 1.65f), new Color(1, .95f, .86f), 15000, true);
            lab.moon = Directional("Night only", new Vector3(-2, 1.6f, -.7f), new Color(.48f, .62f, 1), 32, false);
            lab.fill = Directional("Lab fill", new Vector3(-1.3f, 2.4f, 1f), new Color(.77f, .87f, 1), 3200, false);
            lab.moon.enabled = false;
            var volume = new GameObject("Fixed exposure and SSR").AddComponent<Volume>();
            volume.isGlobal = true;
            var config = AssetDatabase.LoadAssetAtPath<VolumeProfile>(Lab + "/WAT-047-Lighting.asset");
            if (config == null)
            {
                config = ScriptableObject.CreateInstance<VolumeProfile>();
                AssetDatabase.CreateAsset(config, Lab + "/WAT-047-Lighting.asset");
                var exp = config.Add<Exposure>(true);
                exp.mode.Override(ExposureMode.Fixed);
                exp.fixedExposure.Override(9.3f);
                var ssr = config.Add<ScreenSpaceReflection>(true);
                ssr.enabled.Override(true);
                ssr.enabledTransparent.Override(true);
                var env = config.Add<VisualEnvironment>(true);
                env.skyType.Override((int)SkyType.Gradient);
                var sky = config.Add<GradientSky>(true);
                sky.top.Override(new Color(.37f, .44f, .51f));
                sky.middle.Override(new Color(.65f, .67f, .69f));
                sky.bottom.Override(new Color(.19f, .20f, .16f));
                foreach (var component in config.components) AssetDatabase.AddObjectToAsset(component,config);
            }
            lab.volume = volume;
            volume.sharedProfile = config;

            var probeObject = new GameObject("Local reflection probe");
            probeObject.transform.position = new Vector3(0, -.26f, 1.15f);
            lab.reflection = probeObject.AddComponent<ReflectionProbe>();
            lab.reflection.mode = ReflectionProbeMode.Realtime;
            lab.reflection.refreshMode = ReflectionProbeRefreshMode.OnAwake;
            lab.reflection.resolution = 128;
            lab.reflection.size = new Vector3(4, 3, 5);
            var hdProbe = probeObject.AddComponent<HDAdditionalReflectionData>();
            hdProbe.mode = ProbeSettings.Mode.Realtime;
            hdProbe.realtimeMode = ProbeSettings.RealtimeMode.OnDemand;
            hdProbe.influenceVolume.boxSize = new Vector3(4,3,5);
            lab.marker = GameObject.CreatePrimitive(PrimitiveType.Cube);
            lab.marker.name = "SSR test reflection target";
            lab.marker.transform.position = new Vector3(-.72f, -.09f, 1.44f);
            lab.marker.transform.localScale = new Vector3(.075f, .76f, .26f);
            lab.marker.GetComponent<Renderer>().sharedMaterial = Lit("LabReflectionMarker", new Color(.97f, .18f, .045f), .46f, true);
            lab.marker.SetActive(false);

            EditorSceneManager.MarkSceneDirty(actor.scene);
            EditorSceneManager.SaveScene(actor.scene, ScenePath);
            AssetDatabase.SaveAssets();
            AssetDatabase.Refresh();
            Debug.Log("WAT047_GENERATED " + prefabPath + " | HDRP " +
                UnityEditor.PackageManager.PackageInfo.FindForAssembly(typeof(HDRenderPipeline).Assembly).version);
        }

        private static GameObject CreateFixture(Material poolMaterial)
        {
            const string modelPath = Lab + "/WAT-047-fixture.fbx";
            var importer = (ModelImporter)AssetImporter.GetAtPath(modelPath);
            importer.materialImportMode = ModelImporterMaterialImportMode.None;
            importer.importCameras = false;
            importer.importLights = false;
            importer.importAnimation = false;
            importer.isReadable = true;
            importer.bakeAxisConversion = true;
            importer.SaveAndReimport();
            var model = (GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(modelPath));
            model.name = "Original station supports (validation)";
            var strata = Lit("LabStrata", new Color(.26f, .225f, .184f), .52f, true);
            var wet = Lit("LabWetStone", new Color(.124f, .132f, .119f), .66f, true);
            var land = Lit("LabBank", new Color(.187f, .169f, .112f), .11f, true);
            var moss = Lit("LabMoss", new Color(.113f, .171f, .067f), .18f, true);
            moss.SetFloat("_DoubleSidedEnable", 1);
            HDMaterial.ValidateMaterial(moss);
            foreach (var renderer in model.GetComponentsInChildren<MeshRenderer>())
            {
                string name = renderer.gameObject.name;
                Material[] materials = renderer.sharedMaterials;
                for (int i = 0; i < materials.Length; i++)
                    materials[i] = name.StartsWith("Témoin", StringComparison.Ordinal) || name.StartsWith("Contexte", StringComparison.Ordinal)
                        ? poolMaterial : name.StartsWith("Touffe", StringComparison.Ordinal) || name.StartsWith("LAB · coussinets", StringComparison.Ordinal) ? moss
                        : name.StartsWith("Rive", StringComparison.Ordinal) ? land : i % 2 == 0 ? wet : strata;
                renderer.sharedMaterials = materials;
            }
            // The FBX exporter/Unity importer pair reports Blender +Y as Unity +Z with the bake preset.
            var bounds = model.GetComponentsInChildren<Renderer>().Select(r => r.bounds).ToArray();
            Debug.Log("WAT047_FIXTURE_RANGES " + string.Join(" | ", model.GetComponentsInChildren<Renderer>()
                .Where(r => r.name.StartsWith("LAB_")).Select(r => r.name + " " + r.bounds)));
            if (!bounds.Any(b => b.center.z > 1f))
                throw new InvalidOperationException("Fixture downstream axis failed import verification.");
            return model;
        }

        private static void BakeRestPose(Wat047Cascade fall)
        {
            MeshFilter[] filters = { fall.approachFilter, fall.sheetFilter, fall.basinFilter, fall.foamFilter, fall.dropletFilter, fall.mistFilter };
            Mesh[] rest = fall.CopyRestMeshes();
            for (int i = 0; i < rest.Length; i++)
            {
                string path = Root + "/Rest-" + (i + 1) + ".asset";
                var old = AssetDatabase.LoadAssetAtPath<Mesh>(path);
                if (old != null)
                {
                    EditorUtility.CopySerialized(rest[i],old);
                    Object.DestroyImmediate(rest[i]);
                    rest[i] = old;
                    EditorUtility.SetDirty(old);
                }
                else AssetDatabase.CreateAsset(rest[i],path);
                filters[i].sharedMesh = rest[i];
                filters[i].GetComponent<Renderer>().SetPropertyBlock(null);
            }
        }

        private static T LoadOrCreate<T>(string path) where T : ScriptableObject
        {
            var item = AssetDatabase.LoadAssetAtPath<T>(path);
            if (item != null) return item;
            item = ScriptableObject.CreateInstance<T>();
            AssetDatabase.CreateAsset(item, path);
            return item;
        }

        private static Material NewMaterial(string label, string shaderName, bool validation)
        {
            string path = (validation ? Lab : Root) + "/" + label + ".mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material == null)
            {
                material = new Material(Shader.Find(shaderName)) { name = label };
                AssetDatabase.CreateAsset(material,path);
            }
            EditorUtility.SetDirty(material);
            return material;
        }

        private static Material Lit(string label, Color color, float smooth, bool validation = false)
        {
            var material = NewMaterial(label, "HDRP/Lit", validation);
            material.SetColor("_BaseColor", color);
            material.SetFloat("_Smoothness", smooth);
            HDMaterial.ValidateMaterial(material);
            return material;
        }

        private static Material Unlit(string label, Color color, bool transparent)
        {
            var material = NewMaterial(label,"HDRP/Unlit",false);
            material.SetColor("_UnlitColor",color);
            material.SetFloat("_DoubleSidedEnable",1);
            HDMaterial.SetSurfaceType(material,transparent);
            return material;
        }

        private static Material Water(string label, Color color, Texture2D normal, Texture2D thickness, float meters)
        {
            var material = Lit(label, color, .90f);
            material.SetFloat("_SurfaceType", 1);
            material.SetFloat("_RefractionModel", 1);
            material.SetFloat("_Ior", 1.333f);
            material.SetColor("_TransmittanceColor", new Color(.68f,.91f,.875f));
            material.SetFloat("_ATDistance", .52f);
            material.SetFloat("_Thickness", meters);
            if (thickness != null)
            {
                material.SetTexture("_ThicknessMap", thickness);
                material.SetVector("_ThicknessRemap",new Vector4(0,meters,0,0));
            }
            material.SetTexture("_NormalMap",normal);
            material.SetFloat("_NormalScale", .9f);
            material.SetFloat("_ReceivesSSRTransparent", 1);
            material.SetFloat("_TransparentDepthPrepassEnable", 1);
            material.SetFloat("_EnableFogOnTransparent",1);
            HDMaterial.ValidateMaterial(material);
            HDMaterial.SetRenderingPass(material,HDMaterial.RenderingPass.Default);
            return material;
        }

        private static Texture2D WriteTexture(string name, bool normal, bool clamp, int w, int h, Func<float,float,Color> make)
        {
            string path = Root + "/" + name + ".png";
            var image = new Texture2D(w,h,TextureFormat.RGBA32,false,true);
            var pixels = new Color[w*h];
            for (int y=0;y<h;y++)
            for (int x=0;x<w;x++)
                pixels[y*w+x]=make(x/(float)(w-1),y/(float)(h-1));
            image.SetPixels(pixels);
            image.Apply();
            File.WriteAllBytes(path,image.EncodeToPNG());
            Object.DestroyImmediate(image);
            AssetDatabase.ImportAsset(path,ImportAssetOptions.ForceSynchronousImport);
            var importer = (TextureImporter)AssetImporter.GetAtPath(path);
            importer.textureType = normal ? TextureImporterType.NormalMap : TextureImporterType.Default;
            importer.sRGBTexture = false;
            importer.wrapMode = clamp ? TextureWrapMode.Clamp : TextureWrapMode.Repeat;
            importer.textureCompression = TextureImporterCompression.Uncompressed;
            importer.SaveAndReimport();
            return AssetDatabase.LoadAssetAtPath<Texture2D>(path);
        }

        private static Transform Child(Transform root, string name)
        {
            var node = new GameObject(name).transform;
            node.SetParent(root,false);
            return node;
        }

        private static MeshFilter Surface(Transform root, string title, Material mat)
        {
            var obj = Child(root,title).gameObject;
            var filter = obj.AddComponent<MeshFilter>();
            var renderer = obj.AddComponent<MeshRenderer>();
            renderer.sharedMaterial=mat;
            renderer.shadowCastingMode=ShadowCastingMode.Off;
            return filter;
        }

        private static Light Directional(string name, Vector3 position, Color color, float lux, bool shadow)
        {
            var obj=new GameObject(name);
            var light=obj.AddComponent<Light>();
            light.type=LightType.Directional;
            AIM(obj.transform,position,new Vector3(0,-.4f,.9f));
            light.color=color;
            light.lightUnit=LightUnit.Lux;
            light.intensity=lux;
            light.shadows=shadow? LightShadows.Soft : LightShadows.None;
            obj.AddComponent<HDAdditionalLightData>();
            return light;
        }

        private static void AIM(Transform node, Vector3 from, Vector3 toward)
        {
            node.SetPositionAndRotation(from,Quaternion.LookRotation(toward-from,Vector3.up));
        }
    }
}
