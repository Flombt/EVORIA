using System;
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
    internal static class FirstValleyWaterSetup
    {
        private const string Menu = "EVORIA/First Valley/Apply procedural water";
        private const string UndoLabel = "Set up First Valley water";
        private const string Output = FirstValleySetup.Output;
        private const string EntryClip = "Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/" +
                                         "02_Eau_et_Nage/eau_entrer_plouf.wav";

        [MenuItem(Menu, true)]
        private static bool CanApply() => !EditorApplication.isPlayingOrWillChangePlaymode &&
                                          SceneManager.GetActiveScene().path == FirstValleySetup.ScenePath;

        [MenuItem(Menu)]
        private static void ApplyToOpenScene()
        {
            var scene = SceneManager.GetActiveScene();
            var roots = scene.GetRootGameObjects();
            var rig = roots.FirstOrDefault(root => root.GetComponent<ExplorationCamera>() != null);
            var valley = roots.FirstOrDefault(root => root.name == "First Valley environment");
            var volume = roots.FirstOrDefault(root => root.name == "First Valley HDRP volume")?.GetComponent<Volume>();
            var camera = rig != null ? rig.GetComponentInChildren<Camera>(true) : null;
            if (camera == null || valley == null || volume == null)
                throw new InvalidOperationException("Generate L_FirstValley before setting up its water.");

            Undo.IncrementCurrentGroup();
            int group = Undo.GetCurrentGroup();
            Undo.SetCurrentGroupName(UndoLabel);
            try
            {
                Bind(valley, rig.GetComponent<CharacterController>(), camera, volume);
                EditorSceneManager.MarkSceneDirty(scene);
                AssetDatabase.SaveAssets();
            }
            finally
            {
                Undo.CollapseUndoOperations(group);
            }
        }

        internal static void Bind(GameObject valley, CharacterController player, Camera camera, Volume sky)
        {
            var assembly = AssetDatabase.LoadAssetAtPath<GameObject>(FirstValleySetup.Art + "/FirstValleyAssembly.fbx");
            var normalShader = AssetDatabase.LoadAssetAtPath<Shader>(FirstValleySetup.Art + "/Water/FirstValleyWaterNormals.shader");
            var lit = Shader.Find("HDRP/Lit");
            if (assembly == null || normalShader == null || lit == null || player == null)
                throw new InvalidOperationException("The First Valley water requires its assembly, shaders and exploration rig.");

            var basin = FirstValleySetup.FindRenderer(valley, "BasinSurface");
            var river = FirstValleySetup.FindRenderer(valley, "RiverSurface");
            var slope = basin.bounds.center - river.bounds.center;
            var current = new Vector2(slope.x, slope.z).normalized;
            var neutralNormal = GetNeutralNormal();
            var splash = ConfigureEntryAudio(player.transform);
            ConfigureSurface(basin, FirstValleySetup.FindRenderer(assembly, "BasinSurface"), player,
                camera, splash, sky.gameObject.layer, normalShader, lit, neutralNormal, false, new Vector2(.82f, .57f).normalized);
            ConfigureSurface(river, FirstValleySetup.FindRenderer(assembly, "RiverSurface"), player,
                camera, splash, sky.gameObject.layer, normalShader, lit, neutralNormal, true, current);

            foreach (var renderer in valley.GetComponentsInChildren<MeshRenderer>(true))
            {
                if (FirstValleySetup.OriginalAssetName(renderer.name) != "StreamFoam" || !renderer.enabled)
                    continue;

                Undo.RecordObject(renderer, UndoLabel);
                renderer.enabled = false;
            }
        }

        internal static bool BindEntryAudio(Transform rig, GameObject valley)
        {
            var source = ConfigureEntryAudio(rig);
            if (source == null)
                return false;

            foreach (var motion in valley.GetComponentsInChildren<FirstValleyWaterMotion>())
            {
                Undo.RecordObject(motion, UndoLabel);
                motion.SetEntryAudio(source);
                EditorUtility.SetDirty(motion);
            }
            return true;
        }

        private static AudioSource ConfigureEntryAudio(Transform rig)
        {
            var clip = AssetDatabase.LoadAssetAtPath<AudioClip>(EntryClip);
            if (clip == null)
                return null;

            var existing = rig.Find("Water entry");
            var emitter = existing != null ? existing.gameObject : new GameObject("Water entry");
            if (existing == null)
            {
                if (emitter.scene != rig.gameObject.scene)
                    SceneManager.MoveGameObjectToScene(emitter, rig.gameObject.scene);
                Undo.RegisterCreatedObjectUndo(emitter, UndoLabel);
                Undo.SetTransformParent(emitter.transform, rig, UndoLabel);
                emitter.transform.localPosition = Vector3.zero;
            }

            var audio = emitter.GetComponent<AudioSource>() ?? Undo.AddComponent<AudioSource>(emitter);
            Undo.RecordObject(audio, UndoLabel);
            audio.clip = clip;
            audio.playOnAwake = false;
            audio.loop = false;
            audio.spatialBlend = 0f;
            audio.volume = .34f;
            return audio;
        }

        private static void ConfigureSurface(MeshRenderer renderer, MeshRenderer source, CharacterController player,
            Camera camera, AudioSource splash, int volumeLayer, Shader normalShader, Shader lit, Texture2D neutralNormal,
            bool stream, Vector2 current)
        {
            var filter = renderer.GetComponent<MeshFilter>();
            var mesh = source.GetComponent<MeshFilter>().sharedMesh;
            if (filter == null || mesh == null || renderer.bounds.size.x < .01f || renderer.bounds.size.z < .01f)
                throw new InvalidOperationException($"The {renderer.name} needs a water mesh with horizontal area.");

            string suffix = stream ? "Stream" : "Basin";
            var motion = renderer.GetComponent<FirstValleyWaterMotion>() ??
                         Undo.AddComponent<FirstValleyWaterMotion>(renderer.gameObject);
            Undo.RecordObjects(new UnityEngine.Object[] { filter, renderer, motion }, UndoLabel);
            filter.sharedMesh = CreateWaterMesh(mesh, renderer.transform, renderer.bounds, suffix);
            renderer.sharedMaterial = ConfigureMaterial(lit, neutralNormal, stream, suffix);
            renderer.shadowCastingMode = ShadowCastingMode.Off;
            motion.Bind(normalShader, player, camera, splash, volumeLayer, stream, current);
            EditorUtility.SetDirty(motion);
        }

        private static Mesh CreateWaterMesh(Mesh source, Transform placement, Bounds bounds, string suffix)
        {
            string path = Output + "/Mesh_ValleyWater" + suffix + ".asset";
            var mesh = AssetDatabase.LoadAssetAtPath<Mesh>(path);
            if (mesh == null)
            {
                mesh = new Mesh { name = "ValleyWater" + suffix };
                AssetDatabase.CreateAsset(mesh, path);
            }
            else
            {
                Undo.RegisterCompleteObjectUndo(mesh, UndoLabel);
                mesh.Clear();
            }

            Vector3[] vertices = source.vertices;
            var uv = new Vector2[vertices.Length];
            for (int i = 0; i < vertices.Length; i++)
            {
                Vector3 world = placement.TransformPoint(vertices[i]);
                uv[i] = new Vector2((world.x - bounds.min.x) / bounds.size.x,
                    (world.z - bounds.min.z) / bounds.size.z);
            }

            mesh.indexFormat = source.indexFormat;
            mesh.vertices = vertices;
            mesh.triangles = source.triangles;
            Vector3[] normals = source.normals;
            mesh.uv = uv;
            if (normals.Length == vertices.Length)
                mesh.normals = normals;
            else
                mesh.RecalculateNormals();
            mesh.RecalculateTangents();
            mesh.bounds = source.bounds;
            EditorUtility.SetDirty(mesh);
            return mesh;
        }

        private static Texture2D GetNeutralNormal()
        {
            string path = Output + "/T_ValleyWaterNeutralNormal.asset";
            var texture = AssetDatabase.LoadAssetAtPath<Texture2D>(path);
            if (texture != null)
                return texture;

            texture = new Texture2D(1, 1, TextureFormat.RGBA32, false, true)
            {
                name = "ValleyWaterNeutralNormal",
                wrapMode = TextureWrapMode.Clamp
            };
            texture.SetPixel(0, 0, new Color(.5f, .5f, 1f, 1f));
            texture.Apply();
            AssetDatabase.CreateAsset(texture, path);
            return texture;
        }

        private static Material ConfigureMaterial(Shader lit, Texture2D neutralNormal, bool stream, string suffix)
        {
            string path = Output + "/M_ValleyWater" + suffix + ".mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material == null)
            {
                material = new Material(lit);
                AssetDatabase.CreateAsset(material, path);
            }
            else
            {
                Undo.RecordObject(material, UndoLabel);
            }

            material.SetColor("_BaseColor", new Color(.14f, .28f, .24f, stream ? .32f : .26f));
            material.SetFloat("_SurfaceType", 1f);
            material.SetFloat("_TransparentZWrite", 0f);
            material.SetFloat("_DoubleSidedEnable", 1f);
            material.SetFloat("_EnableBlendModePreserveSpecularLighting", 1f);
            material.SetFloat("_Smoothness", stream ? .91f : .96f);
            material.SetInteger("_RefractionModel", 1);
            material.SetFloat("_Ior", 1.333f);
            material.SetFloat("_Thickness", stream ? .20f : .43f);
            material.SetFloat("_ATDistance", stream ? 1.8f : 2.8f);
            material.SetColor("_TransmittanceColor", new Color(.64f, .87f, .83f));
            material.SetTexture("_NormalMap", neutralNormal);
            material.SetFloat("_NormalScale", 1f);
            HDMaterial.ValidateMaterial(material);
            EditorUtility.SetDirty(material);
            return material;
        }
    }
}
