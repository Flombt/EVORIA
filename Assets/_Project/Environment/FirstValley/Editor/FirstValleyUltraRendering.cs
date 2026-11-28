using System;
using System.IO;
using System.Linq;
using Evoria.Exploration;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;

namespace Evoria.Environment.Editor
{
    internal static class FirstValleyUltraRendering
    {
        private const string Menu = "EVORIA/First Valley/Apply Ultra rendering";
        private const string ProbeName = "First Valley Basin Reflection";
        private const string UndoLabel = "Apply First Valley Ultra rendering";
        private const string Output = FirstValleySetup.Output;

        [MenuItem(Menu, true)]
        private static bool CanApply()
        {
            return !EditorApplication.isPlayingOrWillChangePlaymode &&
                   SceneManager.GetActiveScene().path == FirstValleySetup.ScenePath;
        }

        [MenuItem(Menu)]
        private static void ApplyToOpenValley()
        {
            var scene = SceneManager.GetActiveScene();
            var roots = scene.GetRootGameObjects();
            var rig = roots.FirstOrDefault(root => root.GetComponent<ExplorationCamera>() != null);
            var camera = rig != null ? rig.GetComponentInChildren<Camera>() : null;
            var sun = RenderSettings.sun;
            var volume = roots.FirstOrDefault(root => root.name == "First Valley HDRP volume")?.GetComponent<Volume>();
            var valley = roots.FirstOrDefault(root => root.name == "First Valley environment");
            if (camera == null || sun == null || volume == null || valley == null)
                throw new InvalidOperationException("Open the generated L_FirstValley scene with its rig, sun and volume.");

            var basin = FirstValleySetup.FindRenderer(valley, "BasinSurface");
            Undo.IncrementCurrentGroup();
            var group = Undo.GetCurrentGroup();
            Undo.SetCurrentGroupName(UndoLabel);
            try
            {
                Apply(scene, camera, sun, volume, valley, basin);
                AssetDatabase.SaveAssetIfDirty(volume.sharedProfile);
                EditorSceneManager.MarkSceneDirty(scene);
            }
            finally
            {
                Undo.CollapseUndoOperations(group);
            }
        }

        internal static void Apply(Scene scene, Camera camera, Light sun, Volume volume,
            GameObject valley, MeshRenderer basin)
        {
            if (volume.sharedProfile == null || basin.sharedMaterial == null)
                throw new InvalidOperationException("First Valley needs a sky profile and the basin material before applying Ultra.");

            var profile = ConfigureVolume(volume);
            ConfigureCamera(camera);
            ConfigureSun(sun);
            if (basin.GetComponent<FirstValleyWaterMotion>()?.IsConfigured != true)
                ConfigureLakeMaterial(basin);
            ConfigureReflection(scene, valley, basin.bounds);
            AssetDatabase.SaveAssetIfDirty(profile);
        }

        private static VolumeProfile ConfigureVolume(Volume volume)
        {
            string path = Output + "/FirstValleyUltraHDRP.asset";
            var profile = AssetDatabase.LoadAssetAtPath<VolumeProfile>(path);
            if (profile == null)
            {
                string source = AssetDatabase.GetAssetPath(volume.sharedProfile);
                if (string.IsNullOrEmpty(source) || !AssetDatabase.CopyAsset(source, path))
                    throw new IOException($"Could not copy the First Valley sky profile to {path}.");
                profile = AssetDatabase.LoadAssetAtPath<VolumeProfile>(path);
            }

            var shadow = FirstValleySetup.GetVolumeOverride<HDShadowSettings>(profile);
            var contact = FirstValleySetup.GetVolumeOverride<ContactShadows>(profile);
            var micro = FirstValleySetup.GetVolumeOverride<MicroShadowing>(profile);
            var bloom = FirstValleySetup.GetVolumeOverride<Bloom>(profile);
            Undo.RecordObjects(new UnityEngine.Object[] { volume, shadow, contact, micro, bloom }, UndoLabel);
            volume.sharedProfile = profile;

            shadow.active = true;
            shadow.maxShadowDistance.Override(135f);
            shadow.cascadeShadowSplitCount.Override(4);
            shadow.cascadeShadowSplit2.Override(.49f);
            shadow.cascadeShadowSplit1.Override(.20f);
            shadow.cascadeShadowSplit0.Override(.065f);

            contact.active = true;
            contact.enable.Override(true);
            contact.directionalOnly.Override(true);
            contact.length.Override(.23f);
            contact.opacity.Override(.72f);
            contact.maxDistance.Override(22f);
            contact.fadeDistance.Override(8f);

            micro.active = true;
            micro.enable.Override(true);
            micro.opacity.Override(.35f);

            bloom.active = true;
            bloom.intensity.Override(.13f);
            bloom.threshold.Override(1.05f);
            bloom.scatter.Override(.55f);
            bloom.anamorphic.Override(false);

            EditorUtility.SetDirty(shadow);
            EditorUtility.SetDirty(contact);
            EditorUtility.SetDirty(micro);
            EditorUtility.SetDirty(bloom);
            EditorUtility.SetDirty(profile);
            return profile;
        }

        private static void ConfigureCamera(Camera camera)
        {
            var data = camera.GetComponent<HDAdditionalCameraData>() ??
                       Undo.AddComponent<HDAdditionalCameraData>(camera.gameObject);
            Undo.RecordObject(data, UndoLabel);
            data.customRenderingSettings = true;
            ref var settings = ref data.renderingPathCustomFrameSettings;
            ref var mask = ref data.renderingPathCustomFrameSettingsOverrideMask;
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.ShadowMaps, true);
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.ContactShadows, true);
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.ReflectionProbe, true);
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.PlanarProbe, true);
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.TransparentObjects, true);
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.Refraction, true);
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.Postprocess, true);
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.Bloom, true);
            SetFrameSetting(ref settings, ref mask, FrameSettingsField.LensFlareDataDriven, true);
        }

        private static void ConfigureSun(Light sun)
        {
            var light = sun.GetComponent<HDAdditionalLightData>() ??
                        Undo.AddComponent<HDAdditionalLightData>(sun.gameObject);
            Undo.RecordObjects(new UnityEngine.Object[] { sun, light }, UndoLabel);
            sun.shadows = LightShadows.Soft;
            light.angularDiameter = .53f;
            light.SetShadowResolutionOverride(true);
            light.SetShadowResolution(2048);
            light.useContactShadow.useOverride = true;
            light.useContactShadow.@override = true;
            light.rayTraceContactShadow = false;

            var flare = sun.GetComponent<LensFlareComponentSRP>() ??
                        Undo.AddComponent<LensFlareComponentSRP>(sun.gameObject);
            Undo.RecordObject(flare, UndoLabel);
            flare.lensFlareData = LoadOrCreateFlare();
            flare.intensity = .32f;
            flare.useOcclusion = true;
            flare.environmentOcclusion = true;
            flare.occlusionRadius = .18f;
            flare.sampleCount = 24;
            flare.allowOffScreen = false;
            flare.radialScreenAttenuationCurve = AnimationCurve.Linear(.50f, 1f, 1f, 0f);
        }

        private static LensFlareDataSRP LoadOrCreateFlare()
        {
            string path = Output + "/ValleySunFlare.asset";
            var data = AssetDatabase.LoadAssetAtPath<LensFlareDataSRP>(path);
            if (data != null)
                return data;
            data = ScriptableObject.CreateInstance<LensFlareDataSRP>();
            data.elements = new[]
            {
                FlareElement(0f, .26f, .33f, new Color(1f, .73f, .43f)),
                FlareElement(.48f, .084f, .18f, new Color(.94f, .79f, .58f)),
                FlareElement(1.28f, .12f, .10f, new Color(.53f, .76f, .67f)),
            };
            AssetDatabase.CreateAsset(data, path);
            return data;
        }

        private static LensFlareDataElementSRP FlareElement(float position, float scale, float intensity, Color tint)
        {
            return new LensFlareDataElementSRP
            {
                flareType = SRPLensFlareType.Circle,
                blendMode = SRPLensFlareBlendMode.Additive,
                position = position,
                uniformScale = scale,
                localIntensity = intensity,
                tint = tint,
                fallOff = .82f,
                edgeOffset = .14f
            };
        }

        private static void ConfigureLakeMaterial(MeshRenderer basin)
        {
            string path = Output + "/M_ValleyBasinUltra.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material == null)
            {
                material = new Material(basin.sharedMaterial) { name = "M_ValleyBasinUltra" };
                material.SetFloat("_Smoothness", .94f);
                material.SetFloat("_NormalScale", .18f);
                material.SetFloat("_EnableBlendModePreserveSpecularLighting", 1f);
                material.SetInteger("_RefractionModel", 1);
                material.SetFloat("_Ior", 1.333f);
                material.SetFloat("_Thickness", .42f);
                material.SetColor("_TransmittanceColor", new Color(.70f, .88f, .87f));
                material.SetFloat("_ATDistance", 2.5f);
                HDMaterial.ValidateMaterial(material);
                AssetDatabase.CreateAsset(material, path);
            }
            Undo.RecordObject(basin, UndoLabel);
            basin.sharedMaterial = material;
        }

        private static void ConfigureReflection(Scene scene, GameObject valley, Bounds basin)
        {
            var go = scene.GetRootGameObjects().FirstOrDefault(root => root.name == ProbeName);
            if (go == null)
            {
                go = new GameObject(ProbeName);
                if (go.scene != scene)
                    SceneManager.MoveGameObjectToScene(go, scene);
                Undo.RegisterCreatedObjectUndo(go, UndoLabel);
            }
            var probe = go.GetComponent<PlanarReflectionProbe>() ?? Undo.AddComponent<PlanarReflectionProbe>(go);
            Undo.RecordObjects(new UnityEngine.Object[] { go.transform, probe }, UndoLabel);

            go.transform.SetPositionAndRotation(new Vector3(basin.center.x, basin.max.y + .015f, basin.center.z),
                Quaternion.identity);
            probe.mode = ProbeSettings.Mode.Realtime;
            probe.realtimeMode = ProbeSettings.RealtimeMode.EveryFrame;
            probe.fadeDistance = 75f;
            probe.influenceVolume.shape = InfluenceShape.Box;
            probe.influenceVolume.boxSize = new Vector3(basin.size.x + 5f, 6f, basin.size.z + 5f);
            probe.influenceVolume.boxBlendDistancePositive = new Vector3(2f, 1f, 2f);
            probe.influenceVolume.boxBlendDistanceNegative = new Vector3(2f, 1f, 2f);

            ref var settings = ref probe.settingsRaw;
            settings.proxySettings.useInfluenceVolumeAsProxyVolume = false;
            settings.proxySettings.mirrorPositionProxySpace = Vector3.zero;
            settings.proxySettings.mirrorRotationProxySpace = Quaternion.FromToRotation(Vector3.forward, Vector3.up);
            settings.resolutionScalable.useOverride = true;
            settings.resolutionScalable.@override = PlanarReflectionAtlasResolution.Resolution512;
            settings.cameraSettings.frustum.farClipPlaneRaw = 230f;
            settings.cameraSettings.customRenderingSettings = true;
            SetFrameSetting(ref probe.frameSettings, ref probe.frameSettingsOverrideMask,
                FrameSettingsField.TransparentObjects, false);
            SetFrameSetting(ref probe.frameSettings, ref probe.frameSettingsOverrideMask,
                FrameSettingsField.PlanarProbe, false);
            probe.enabled = true;

            int waterLayer = LayerMask.NameToLayer("Water");
            if (waterLayer < 0)
                return;
            foreach (var renderer in valley.GetComponentsInChildren<MeshRenderer>())
            {
                string model = FirstValleySetup.OriginalAssetName(renderer.name);
                if (model != "BasinSurface" && model != "RiverSurface" && model != "StreamFoam")
                    continue;
                Undo.RecordObject(renderer.gameObject, UndoLabel);
                renderer.gameObject.layer = waterLayer;
            }
            settings.cameraSettings.culling.cullingMask &= ~(1 << waterLayer);
        }

        private static void SetFrameSetting(ref FrameSettings settings, ref FrameSettingsOverrideMask mask,
            FrameSettingsField field, bool enabled)
        {
            settings.SetEnabled(field, enabled);
            mask.mask[(uint)field] = true;
        }
    }
}
