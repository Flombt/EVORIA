using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using Evoria.Exploration;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.Environment.Editor
{
    /// <summary>Réglages d'import des modules d'eau : mètres, axes cuits, maillages lisibles pour la hauteur d'eau.</summary>
    internal sealed class WaterModuleImporter : AssetPostprocessor
    {
        private void OnPreprocessModel()
        {
            if (!assetPath.StartsWith(WaterModules.Models + "/", StringComparison.Ordinal))
                return;

            var importer = (ModelImporter)assetImporter;
            importer.globalScale = 1f;
            importer.useFileUnits = true;
            importer.bakeAxisConversion = true;
            importer.importCameras = false;
            importer.importLights = false;
            importer.importVisibility = false;
            importer.importAnimation = false;
            importer.animationType = ModelImporterAnimationType.None;
            importer.addCollider = false;
            importer.isReadable = true;
            importer.materialImportMode = ModelImporterMaterialImportMode.ImportViaMaterialDescription;
        }
    }

    /// <summary>
    /// Intègre les ruisseaux, rivières et cascades du pack 3D (assets 69 à 76) dans HDRP : copie des sources,
    /// textures et matériaux d'eau, prefabs avec LOD, colliders, courant animé, brume, embruns et son.
    /// </summary>
    internal static class WaterModules
    {
        internal const string Root = "Assets/_Project/Environment/Water";
        internal const string Models = Root + "/Models";
        internal const string Prefabs = Root + "/Prefabs";
        internal const string LaboratoryPath = "Assets/_Project/Scenes/WaterLaboratory.unity";
        private const string MaterialsFolder = Root + "/Materials";
        private const string TexturesFolder = Root + "/Textures";
        private const string AudioFolder = "Assets/_Project/Audio/Water";
        private const string SourcePack = "ArtSource/EVORIA_Assets_3D_LOD0_68/06_Eau_Rivieres_et_Cascades";
        private const string FirstValleyUnity = "Assets/_Project/Environment/FirstValley/Unity";
        private const string FirstValleyMaterials = "Assets/_Project/Environment/FirstValley/Materials";
        private const string StreamAmbience = "Assets/_Project/Audio/FirstValley/ShallowStream.wav";
        private const string SunPrefab = "Assets/_Project/Settings/ValleySun.prefab";
        private const string RigPrefab = "Assets/_Project/Resources/ExplorationRig.prefab";
        private const string LaboratoryProfile = FirstValleyUnity + "/FirstValleyHDRP.asset";
        private const string CaptureFolder = "docs/images";

        internal readonly struct Module
        {
            public readonly string Id;
            public readonly string Source;
            public readonly string Name;
            public readonly float StreamSpeed;

            public Module(string id, string source, string name, float streamSpeed)
            {
                Id = id;
                Source = source;
                Name = name;
                StreamSpeed = streamSpeed;
            }

            public string ModelPath => $"{Models}/{Id}_{Source}.fbx";
            public string PrefabPath => $"{Prefabs}/Water_{Id}_{Name}.prefab";
        }

        // Vitesse moyenne du courant U = Q/A (river-hydrodynamics.md) : 0,30 m3/s sur ~0,60 m2 -> 0,5 m/s.
        internal static readonly Module[] All =
        {
            new("69", "ruisseau_troncon_droit", "StreamStraight", .5f),
            new("70", "ruisseau_troncon_courbe", "StreamBend45", .5f),
            new("71", "ruisseau_rapide_galets", "StreamRiffle", .85f),
            new("72", "ruisseau_remous_bloc", "StreamBoulderEddy", .5f),
            new("73", "cascade_haute_4m", "Waterfall4m", .55f),
            new("74", "cascade_en_gradins", "WaterfallSteps", .6f),
            new("75", "bassin_calme_reception", "PoolCalm", .45f),
            new("76", "section_ruisseau_cascade_bassin", "SectionStreamWaterfallPool", .55f)
        };

        private sealed class Palette
        {
            public Material Stream, Pool, Sheet, Aerated, Foam, Spray;
            public Texture3D MistMask;
            public readonly Dictionary<string, Material> Remap = new(StringComparer.Ordinal);
        }

        private static Shader lit;

        [MenuItem("EVORIA/Water/Build stream and waterfall modules")]
        private static void BuildMenu()
        {
            Build();
            EditorUtility.DisplayDialog("EVORIA", $"{All.Length} modules d'eau construits dans {Prefabs}.", "OK");
        }

        [MenuItem("EVORIA/Water/Create water laboratory")]
        private static void LaboratoryMenu()
        {
            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
                return;
            Build();
            CreateLaboratory();
        }

        /// <summary>Point d'entrée en ligne de commande : modules, laboratoire et captures du moteur.</summary>
        public static void BuildFromCommandLine()
        {
            Build();
            CreateLaboratory();
            CaptureLaboratory();
        }

        internal static void Build()
        {
            lit = Shader.Find("HDRP/Lit");
            if (lit == null)
                throw new InvalidOperationException("HDRP/Lit est requis pour construire les modules d'eau.");

            foreach (string folder in new[] { Models, MaterialsFolder, TexturesFolder, Prefabs, AudioFolder })
                EnsureFolder(folder);

            CopySources();
            var palette = CreatePalette();
            foreach (var module in All)
                ApplyRemap(module, palette);
            foreach (var module in All)
                BuildPrefab(module, palette);
            AssetDatabase.SaveAssets();
            Debug.Log($"[EVORIA] {All.Length} modules d'eau construits dans {Prefabs}.");
        }

        // ------------------------------------------------------------------------------------------------
        // Sources
        // ------------------------------------------------------------------------------------------------
        private static string ProjectRoot => Path.GetDirectoryName(Application.dataPath);

        private static string SystemPath(string assetPath) => Path.Combine(ProjectRoot, assetPath);

        private static void EnsureFolder(string path)
        {
            if (AssetDatabase.IsValidFolder(path))
                return;
            string parent = Path.GetDirectoryName(path)?.Replace('\\', '/');
            if (!string.IsNullOrEmpty(parent))
                EnsureFolder(parent);
            AssetDatabase.CreateFolder(parent, Path.GetFileName(path));
        }

        private static void CopySources()
        {
            string pack = SystemPath(SourcePack);
            if (!Directory.Exists(pack))
                throw new InvalidOperationException($"Le dossier source {SourcePack} est introuvable.");

            bool copied = false;
            foreach (var module in All)
            {
                string folder = Path.Combine(pack, $"{module.Id}_{module.Source}");
                copied |= CopyIfChanged(Path.Combine(folder, module.Source + ".fbx"), SystemPath(module.ModelPath));
                foreach (string wav in Directory.GetFiles(folder, "*.wav"))
                    copied |= CopyIfChanged(wav, SystemPath($"{AudioFolder}/{Path.GetFileName(wav)}"));
            }
            if (copied)
                AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
        }

        private static bool CopyIfChanged(string from, string to)
        {
            if (!File.Exists(from))
                throw new InvalidOperationException($"Fichier source manquant : {from}.");
            var info = new FileInfo(from);
            if (info.Length < 1024 && File.ReadAllText(from).StartsWith("version https://git-lfs", StringComparison.Ordinal))
                throw new InvalidOperationException($"{from} est un pointeur Git LFS. Lancez git lfs pull.");
            if (File.Exists(to) && new FileInfo(to).Length == info.Length &&
                File.ReadAllBytes(to).AsSpan().SequenceEqual(File.ReadAllBytes(from)))
                return false;
            File.Copy(from, to, true);
            return true;
        }

        // ------------------------------------------------------------------------------------------------
        // Textures et matériaux
        // ------------------------------------------------------------------------------------------------
        private static Palette CreatePalette()
        {
            var flowNormal = FlowNormalTexture();
            var flowDetail = FlowDetailTexture();
            var foamTexture = FoamTexture();
            var droplet = DropletTexture();
            var palette = new Palette { MistMask = MistMaskTexture() };

            // Valeurs de The First Valley (FirstValleyWaterSetup) : HDRP/Lit transparent réfractif, IOR 1,333.
            palette.Stream = WaterMaterial("M_Water_Stream", new Color(.14f, .28f, .24f, .32f), .91f, 1, .20f, 1.8f,
                flowNormal, .9f, flowDetail, .55f);
            palette.Pool = WaterMaterial("M_Water_Pool", new Color(.13f, .26f, .24f, .26f), .96f, 1, .43f, 2.8f,
                flowNormal, .35f, flowDetail, .25f);
            palette.Sheet = WaterMaterial("M_Water_FallSheet", new Color(.55f, .68f, .66f, .42f), .88f, 3, .05f, 1f,
                flowNormal, 1.2f, flowDetail, .7f);
            palette.Aerated = WaterMaterial("M_Water_FallAerated", new Color(.88f, .93f, .92f, .84f), .5f, 0, .05f, 1f,
                flowNormal, .8f, flowDetail, .5f);
            palette.Aerated.SetTexture("_BaseColorMap", foamTexture);
            Finish(palette.Aerated);

            palette.Foam = LitMaterial("M_Water_Foam");
            Transparent(palette.Foam, new Color(.92f, .96f, .95f, .92f), .32f, 2f);
            palette.Foam.SetTexture("_BaseColorMap", foamTexture);
            palette.Foam.SetFloat("_UVBase", 4f);            // projection planaire en espace monde
            palette.Foam.SetFloat("_TexWorldScale", 1.3f);
            Finish(palette.Foam);

            palette.Spray = LitMaterial("M_Water_Spray");
            palette.Spray.SetFloat("_SurfaceType", 0f);
            palette.Spray.SetFloat("_AlphaCutoffEnable", 1f);
            palette.Spray.SetFloat("_AlphaCutoff", .5f);
            palette.Spray.SetColor("_BaseColor", new Color(.86f, .92f, .95f, 1f));
            palette.Spray.SetTexture("_BaseColorMap", droplet);
            palette.Spray.SetFloat("_Smoothness", .9f);
            Finish(palette.Spray);

            var granite = AssetDatabase.LoadAssetAtPath<Material>(FirstValleyUnity + "/M_Granite.mat");
            var shale = AssetDatabase.LoadAssetAtPath<Material>(FirstValleyUnity + "/M_Shale.mat");
            var gravel = AssetDatabase.LoadAssetAtPath<Material>(FirstValleyUnity + "/M_Gravel.mat");
            var moss = AssetDatabase.LoadAssetAtPath<Material>(FirstValleyUnity + "/M_Moss.mat");
            var rush = AssetDatabase.LoadAssetAtPath<Material>(FirstValleyUnity + "/M_Rush.mat");
            var rock = Triplanar("M_Water_Rock", granite, Color.white, 0f, 1f, .55f);
            var wetRock = Triplanar("M_Water_RockWet", granite, new Color(.52f, .53f, .52f), .42f, .78f, .55f);
            var slate = Triplanar("M_Water_Slate", shale, new Color(.8f, .82f, .84f), .1f, .55f, .9f);
            var soil = SoilMaterial("M_Water_BankSoil", new Color(.95f, .92f, .88f), 0f, .45f);
            var wetSoil = SoilMaterial("M_Water_BankSoilWet", new Color(.55f, .5f, .46f), .35f, .75f);
            var humus = SoilMaterial("M_Water_Humus", new Color(.72f, .64f, .56f), 0f, .35f);
            var sand = SoilMaterial("M_Water_BedSand", new Color(1f, .95f, .82f), .1f, .5f);

            void Map(string source, Material target)
            {
                if (target != null)
                    palette.Remap[source] = target;
            }

            Map("eau_ruisseau", palette.Stream);
            Map("eau_bassin_calme", palette.Pool);
            Map("eau_lame_cascade", palette.Sheet);
            Map("ecume_lame_aeree", palette.Aerated);
            Map("ecume_blanche", palette.Foam);
            Map("roche_grise", rock);
            Map("roche_humide", wetRock);
            Map("galet_gris", rock);
            Map("galet_ardoise", slate);
            Map("gravier_lit", gravel);
            Map("sable_lit", sand);
            Map("terre_berge", soil);
            Map("terre_berge_humide", wetSoil);
            Map("sol_humus_berge", humus);
            Map("mousse_verte", moss);
            Map("jonc_vert", rush);
            return palette;
        }

        private static Material LitMaterial(string name)
        {
            string path = $"{MaterialsFolder}/{name}.mat";
            var material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material == null)
            {
                material = new Material(lit) { name = name };
                AssetDatabase.CreateAsset(material, path);
            }
            else if (material.shader != lit)
            {
                material.shader = lit;
            }
            return material;
        }

        private static void Finish(Material material)
        {
            HDMaterial.ValidateMaterial(material);
            EditorUtility.SetDirty(material);
        }

        private static void Transparent(Material material, Color color, float smoothness, float sortPriority)
        {
            material.SetColor("_BaseColor", color);
            material.SetFloat("_SurfaceType", 1f);
            material.SetFloat("_BlendMode", 0f);
            material.SetFloat("_TransparentZWrite", 0f);
            material.SetFloat("_DoubleSidedEnable", 0f);
            material.SetFloat("_EnableBlendModePreserveSpecularLighting", 1f);
            material.SetFloat("_Smoothness", smoothness);
            material.SetFloat("_Metallic", 0f);
            material.SetFloat("_TransparentSortPriority", sortPriority);
            material.SetInteger("_RefractionModel", 0);
        }

        private static Material WaterMaterial(string name, Color color, float smoothness, int refraction, float thickness,
            float distance, Texture2D normal, float normalScale, Texture2D detail, float detailScale)
        {
            var material = LitMaterial(name);
            Transparent(material, color, smoothness, 0f);
            material.SetInteger("_RefractionModel", refraction);    // 0 aucune, 1 planaire, 3 mince
            material.SetFloat("_Ior", 1.333f);
            material.SetFloat("_Thickness", thickness);
            material.SetFloat("_ATDistance", distance);
            material.SetColor("_TransmittanceColor", new Color(.64f, .87f, .83f));
            material.SetTexture("_NormalMap", normal);
            material.SetFloat("_NormalScale", normalScale);
            material.SetTexture("_DetailMap", detail);
            material.SetFloat("_DetailNormalScale", detailScale);
            material.SetFloat("_LinkDetailsWithBase", 0f);
            material.SetTextureScale("_BaseColorMap", new Vector2(.5f, .35f));
            material.SetTextureScale("_DetailMap", new Vector2(1.6f, 1.1f));
            Finish(material);
            return material;
        }

        private static Material Triplanar(string name, Material source, Color tint, float smoothMin, float smoothMax, float scale)
        {
            if (source == null)
                return null;
            var material = LitMaterial(name);
            material.CopyPropertiesFromMaterial(source);
            material.SetFloat("_UVBase", 5f);                    // triplanaire : pas de dépendance aux UV des roches
            material.SetFloat("_TexWorldScale", scale);
            material.SetColor("_BaseColor", tint);
            material.SetFloat("_SmoothnessRemapMin", smoothMin);
            material.SetFloat("_SmoothnessRemapMax", smoothMax);
            Finish(material);
            return material;
        }

        private static Material SoilMaterial(string name, Color tint, float smoothMin, float smoothMax)
        {
            var baseColor = AssetDatabase.LoadAssetAtPath<Texture2D>(FirstValleyMaterials + "/Soil_BaseColor.png");
            var normal = AssetDatabase.LoadAssetAtPath<Texture2D>(FirstValleyMaterials + "/Soil_Normal.png");
            var mask = AssetDatabase.LoadAssetAtPath<Texture2D>(FirstValleyMaterials + "/Soil_Mask.png");
            if (baseColor == null || normal == null || mask == null)
                return null;
            var material = LitMaterial(name);
            material.SetFloat("_SurfaceType", 0f);
            material.SetColor("_BaseColor", tint);
            material.SetTexture("_BaseColorMap", baseColor);
            material.SetTexture("_NormalMap", normal);
            material.SetTexture("_MaskMap", mask);
            material.SetFloat("_SmoothnessRemapMin", smoothMin);
            material.SetFloat("_SmoothnessRemapMax", smoothMax);
            Finish(material);
            return material;
        }

        private static void ApplyRemap(Module module, Palette palette)
        {
            var importer = AssetImporter.GetAtPath(module.ModelPath) as ModelImporter;
            if (importer == null)
                throw new InvalidOperationException($"Impossible d'importer {module.ModelPath}.");

            var names = new HashSet<string>(AssetDatabase.LoadAllAssetsAtPath(module.ModelPath).OfType<Material>()
                .Select(material => material.name), StringComparer.Ordinal);
            var map = importer.GetExternalObjectMap();
            foreach (var key in map.Keys.Where(key => key.type == typeof(Material)))
                names.Add(key.name);

            bool changed = false;
            foreach (string name in names)
            {
                if (!palette.Remap.TryGetValue(name, out var target))
                    continue;
                var id = new AssetImporter.SourceAssetIdentifier(typeof(Material), name);
                if (map.TryGetValue(id, out var current) && current == target)
                    continue;
                importer.AddRemap(id, target);
                changed = true;
            }
            if (changed)
                importer.SaveAndReimport();
        }

        // ------------------------------------------------------------------------------------------------
        // Prefabs
        // ------------------------------------------------------------------------------------------------
        private static void BuildPrefab(Module module, Palette palette)
        {
            var model = AssetDatabase.LoadAssetAtPath<GameObject>(module.ModelPath);
            if (model == null)
                throw new InvalidOperationException($"{module.ModelPath} est introuvable.");

            var instance = (GameObject)PrefabUtility.InstantiatePrefab(model);
            try
            {
                instance.name = Path.GetFileNameWithoutExtension(module.PrefabPath);
                var nodes = instance.GetComponentsInChildren<Transform>(true);
                Transform Node(string suffix) => nodes.FirstOrDefault(node => node.name == module.Source + suffix);
                Transform Empty(string name) => nodes.FirstOrDefault(node => node.name == name);

                var solid0 = Node("_solide_LOD0");
                var solid1 = Node("_solide_LOD1");
                var solid2 = Node("_solide_LOD2");
                var water = Node("_eau");
                var foam = Node("_ecume");
                if (solid0 == null || water == null)
                    throw new InvalidOperationException($"{module.ModelPath} ne contient pas les couches _solide_LOD0 et _eau.");

                // Collision : sol, berges et roches uniquement. L'eau et l'écume restent traversables.
                var collider = solid0.gameObject.AddComponent<MeshCollider>();
                collider.sharedMesh = solid0.GetComponent<MeshFilter>().sharedMesh;
                var footstep = solid0.gameObject.AddComponent<FootstepSurface>();
                footstep.Bind(FootstepMaterial.Gravel);

                var waterRenderer = water.GetComponent<MeshRenderer>();
                var foamRenderer = foam != null ? foam.GetComponent<MeshRenderer>() : null;
                foreach (var renderer in new Renderer[] { waterRenderer, foamRenderer }.Where(renderer => renderer != null))
                {
                    renderer.shadowCastingMode = ShadowCastingMode.Off;
                    renderer.receiveShadows = true;
                }

                var lodGroup = instance.GetComponent<LODGroup>();
                if (lodGroup == null)
                    lodGroup = instance.AddComponent<LODGroup>();
                Renderer[] Level(params Transform[] parts) =>
                    parts.Where(part => part != null).Select(part => part.GetComponent<Renderer>())
                        .Where(renderer => renderer != null).ToArray();
                lodGroup.SetLODs(new[]
                {
                    new LOD(.30f, Level(solid0, water, foam)),
                    new LOD(.10f, Level(solid1 ?? solid0, water, foam)),
                    new LOD(.012f, Level(solid2 ?? solid1 ?? solid0, water))
                });
                lodGroup.RecalculateBounds();

                ConfigureFlow(instance, module, waterRenderer, palette);
                ConfigureEffects(module, Empty, palette, nodes);

                PrefabUtility.SaveAsPrefabAsset(instance, module.PrefabPath);
            }
            finally
            {
                Object.DestroyImmediate(instance);
            }
        }

        private static void ConfigureFlow(GameObject instance, Module module, MeshRenderer water, Palette palette)
        {
            var layers = new List<WaterModuleFlow.FlowLayer>();
            var walkable = new List<int>();
            var materials = water.sharedMaterials;
            for (int i = 0; i < materials.Length; i++)
            {
                var material = materials[i];
                if (material == palette.Stream)
                {
                    layers.Add(Layer(water, i, module.StreamSpeed, new Vector2(.5f, .35f), new Vector2(1.6f, 1.1f), 1.6f * module.StreamSpeed));
                    walkable.Add(i);
                }
                else if (material == palette.Pool)
                {
                    layers.Add(Layer(water, i, .04f, new Vector2(.35f, .35f), new Vector2(1.2f, 1.2f), .07f));
                    walkable.Add(i);
                }
                else if (material == palette.Sheet)
                {
                    // Vitesse moyenne de la lame entre 1,5 m/s au rebord et ~8,7 m/s à l'impact.
                    layers.Add(Layer(water, i, 3.2f, new Vector2(.7f, .45f), new Vector2(2f, 1.4f), 4.5f));
                }
                else if (material == palette.Aerated)
                {
                    layers.Add(Layer(water, i, 3.8f, new Vector2(1.2f, .6f), new Vector2(2f, 1.4f), 5f));
                }
            }

            var flow = instance.AddComponent<WaterModuleFlow>();
            flow.Configure(layers.ToArray(), water.GetComponent<MeshFilter>(), walkable.ToArray());
        }

        private static WaterModuleFlow.FlowLayer Layer(Renderer renderer, int index, float speed, Vector2 tiling,
            Vector2 detailTiling, float detailSpeed) => new()
        {
            renderer = renderer,
            materialIndex = index,
            speed = speed,
            tiling = tiling,
            detailTiling = detailTiling,
            detailSpeed = detailSpeed
        };

        private static void ConfigureEffects(Module module, Func<string, Transform> empty, Palette palette, Transform[] nodes)
        {
            bool tall = module.Id is "73" or "76";

            var mist = empty("emetteur_brume_pied");
            if (mist != null)
                AddMist(mist, palette.MistMask);

            foreach (var emitter in nodes.Where(node => node.name.StartsWith("emetteur_embruns", StringComparison.Ordinal)))
                AddSpray(emitter, palette.Spray, tall);

            var source = empty("source_son_cascade");
            if (source != null)
            {
                string clip = tall ? "son_pied_cascade.wav" : "son_cascade_gradins.wav";
                AddAudio(source.gameObject, $"{AudioFolder}/{clip}", tall ? .85f : .7f, tall ? 4f : 2.5f, tall ? 70f : 40f);
            }
            else
            {
                // Tronçons et bassin : ambiance de ruisseau atténuée avec la distance (stream-and-waterfall.md).
                var upstream = empty("raccord_amont");
                var downstream = empty("raccord_aval");
                if (upstream != null && downstream != null)
                {
                    var ambience = new GameObject("Stream ambience");
                    ambience.transform.SetParent(upstream.parent, false);
                    ambience.transform.position = (upstream.position + downstream.position) * .5f + Vector3.up * .2f;
                    bool riffle = module.Id == "71";
                    AddAudio(ambience, StreamAmbience, riffle ? .45f : .28f, 2f, riffle ? 24f : 18f);
                }
            }
        }

        private static void AddMist(Transform emitter, Texture3D mask)
        {
            var go = new GameObject("Mist volume");
            go.transform.SetParent(emitter, false);
            go.transform.rotation = Quaternion.identity;
            var fog = go.AddComponent<LocalVolumetricFog>();
            var parameters = fog.parameters;
            parameters.albedo = new Color(.93f, .96f, .97f);
            parameters.meanFreePath = 6f;
            parameters.size = new Vector3(5f, 3.2f, 5f);
            parameters.volumeMask = mask;
            parameters.textureTiling = new Vector3(.5f, .5f, .5f);
            parameters.textureScrollingSpeed = new Vector3(.02f, .22f, .06f);
            parameters.falloffMode = LocalVolumetricFogFalloffMode.Exponential;
            parameters.distanceFadeStart = 45f;
            parameters.distanceFadeEnd = 90f;
            fog.parameters = parameters;

            var serialized = new SerializedObject(fog);
            var fade = new Vector3(.4f, .45f, .4f);
            foreach (string property in new[] { "positiveFade", "negativeFade", "m_EditorPositiveFade", "m_EditorNegativeFade" })
            {
                var field = serialized.FindProperty("parameters." + property);
                if (field != null)
                    field.vector3Value = fade;
            }
            var advanced = serialized.FindProperty("parameters.m_EditorAdvancedFade");
            if (advanced != null)
                advanced.boolValue = true;
            serialized.ApplyModifiedPropertiesWithoutUndo();
        }

        private static void AddSpray(Transform emitter, Material material, bool tall)
        {
            var go = new GameObject("Spray");
            go.transform.SetParent(emitter, false);
            go.transform.rotation = Quaternion.identity;
            var particles = go.AddComponent<ParticleSystem>();
            particles.Stop(true, ParticleSystemStopBehavior.StopEmittingAndClear);

            var main = particles.main;
            main.loop = true;
            main.playOnAwake = true;
            main.duration = 4f;
            main.startLifetime = new ParticleSystem.MinMaxCurve(.35f, tall ? .85f : .55f);
            main.startSpeed = tall ? new ParticleSystem.MinMaxCurve(1.8f, 4.2f) : new ParticleSystem.MinMaxCurve(.9f, 2.2f);
            main.startSize = new ParticleSystem.MinMaxCurve(.012f, .035f);
            main.gravityModifier = 1f;
            main.simulationSpace = ParticleSystemSimulationSpace.World;
            main.scalingMode = ParticleSystemScalingMode.Hierarchy;
            main.maxParticles = tall ? 600 : 160;

            var emission = particles.emission;
            emission.rateOverTime = tall ? 150f : 45f;

            var shape = particles.shape;
            shape.shapeType = ParticleSystemShapeType.Cone;
            shape.angle = tall ? 52f : 45f;
            shape.radius = tall ? .7f : .35f;
            shape.rotation = new Vector3(-90f, 0f, 0f);        // axe du cône vers le haut

            var size = particles.sizeOverLifetime;
            size.enabled = true;
            size.size = new ParticleSystem.MinMaxCurve(1f, AnimationCurve.Linear(0f, 1f, 1f, 0f));

            var renderer = go.GetComponent<ParticleSystemRenderer>();
            renderer.renderMode = ParticleSystemRenderMode.Billboard;
            renderer.sharedMaterial = material;
            renderer.shadowCastingMode = ShadowCastingMode.Off;
        }

        private static void AddAudio(GameObject target, string clipPath, float volume, float minDistance, float maxDistance)
        {
            var clip = AssetDatabase.LoadAssetAtPath<AudioClip>(clipPath);
            if (clip == null)
            {
                Debug.LogWarning($"[EVORIA] Son introuvable : {clipPath}. Lancez git lfs pull.");
                return;
            }
            var audio = target.AddComponent<AudioSource>();
            audio.clip = clip;
            audio.loop = true;
            audio.playOnAwake = true;
            audio.volume = volume;
            audio.spatialBlend = 1f;
            audio.rolloffMode = AudioRolloffMode.Logarithmic;
            audio.minDistance = minDistance;
            audio.maxDistance = maxDistance;
            audio.dopplerLevel = 0f;
            audio.spread = 90f;
            audio.priority = 96;
        }

        // ------------------------------------------------------------------------------------------------
        // Laboratoire et captures
        // ------------------------------------------------------------------------------------------------
        internal static void CreateLaboratory()
        {
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

            var sun = AssetDatabase.LoadAssetAtPath<GameObject>(SunPrefab);
            if (sun != null)
                PrefabUtility.InstantiatePrefab(sun, scene);
            var profile = AssetDatabase.LoadAssetAtPath<VolumeProfile>(LaboratoryProfile);
            if (profile != null)
            {
                var volume = new GameObject("Water laboratory HDRP volume").AddComponent<Volume>();
                volume.isGlobal = true;
                volume.sharedProfile = profile;
            }

            var catalogue = new GameObject("Water modules");
            float cursor = 0f;
            var flows = new List<LocomotionWater>();
            foreach (var module in All)
            {
                var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(module.PrefabPath);
                var instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
                instance.transform.SetParent(catalogue.transform, false);
                Bounds bounds = RendererBounds(instance);
                instance.transform.position = new Vector3(cursor - bounds.min.x, 0f, -bounds.center.z);
                cursor += bounds.size.x + 5f;
                flows.AddRange(instance.GetComponentsInChildren<WaterModuleFlow>());
            }

            var ground = BuildLaboratoryGround(catalogue, new Rect(-40f, -60f, cursor + 80f, 120f));

            var rigPrefab = AssetDatabase.LoadAssetAtPath<GameObject>(RigPrefab);
            if (rigPrefab != null)
            {
                var rig = (GameObject)PrefabUtility.InstantiatePrefab(rigPrefab, scene);
                rig.transform.SetPositionAndRotation(new Vector3(4.5f, .1f, -28f), Quaternion.identity);
                var groundCollider = ground.GetComponent<MeshCollider>();
                var explorer = rig.GetComponent<ExplorationCamera>();
                try
                {
                    // Même locomotion que The First Valley (pas, nage, sons), branchée sur l'eau des modules.
                    if (explorer != null)
                        FirstValleyLocomotionSetup.Bind(scene, explorer, catalogue, groundCollider);
                }
                catch (InvalidOperationException error)
                {
                    Debug.LogWarning($"[EVORIA] Locomotion du laboratoire sans sons : {error.Message}");
                }
                var locomotion = rig.GetComponent<ImmersiveLocomotion>();
                if (locomotion != null)
                {
                    locomotion.Bind(groundCollider, flows.ToArray());
                    EditorUtility.SetDirty(locomotion);
                }
            }

            if (!EditorSceneManager.SaveScene(scene, LaboratoryPath))
                throw new InvalidOperationException($"Impossible d'enregistrer {LaboratoryPath}.");
            Debug.Log($"[EVORIA] Laboratoire de l'eau enregistré dans {LaboratoryPath}.");
        }

        /// <summary>
        /// Sol du laboratoire au niveau des hauts de berge, troué à l'emprise de chaque module pour laisser voir
        /// les chenaux, cuvettes et bassins. Les emprises non rectangulaires (virage) sont complétées par lancer de rayons.
        /// </summary>
        private static GameObject BuildLaboratoryGround(GameObject catalogue, Rect area)
        {
            const float level = -.04f, coarse = 2f, fine = .2f;
            Physics.SyncTransforms();
            var footprints = new List<(Rect Rect, Collider Collider)>();
            foreach (Transform module in catalogue.transform)
            {
                Bounds b = RendererBounds(module.gameObject);
                footprints.Add((Rect.MinMaxRect(b.min.x, b.min.z, b.max.x, b.max.z), module.GetComponentInChildren<MeshCollider>()));
            }

            List<float> Breaks(float min, float max, IEnumerable<float> edges)
            {
                var values = new SortedSet<float>(edges.Where(edge => edge > min && edge < max)) { min, max };
                var result = new List<float>();
                float previous = float.NaN;
                foreach (float value in values)
                {
                    if (!float.IsNaN(previous))
                    {
                        int steps = Mathf.Max(1, Mathf.CeilToInt((value - previous) / coarse));
                        for (int i = 1; i < steps; i++)
                            result.Add(previous + (value - previous) * i / steps);
                    }
                    result.Add(value);
                    previous = value;
                }
                return result;
            }

            var xs = Breaks(area.xMin, area.xMax, footprints.SelectMany(f => new[] { f.Rect.xMin, f.Rect.xMax }));
            var zs = Breaks(area.yMin, area.yMax, footprints.SelectMany(f => new[] { f.Rect.yMin, f.Rect.yMax }));
            var vertices = new List<Vector3>();
            var triangles = new List<int>();

            void Quad(float x0, float z0, float x1, float z1)
            {
                int start = vertices.Count;
                vertices.Add(new Vector3(x0, level, z0));
                vertices.Add(new Vector3(x0, level, z1));
                vertices.Add(new Vector3(x1, level, z1));
                vertices.Add(new Vector3(x1, level, z0));
                triangles.AddRange(new[] { start, start + 1, start + 2, start, start + 2, start + 3 });
            }

            bool Covered(float x, float z, Collider collider) =>
                collider != null && collider.Raycast(new Ray(new Vector3(x, 60f, z), Vector3.down), out _, 120f);

            for (int i = 0; i + 1 < xs.Count; i++)
                for (int j = 0; j + 1 < zs.Count; j++)
                {
                    var centre = new Vector2((xs[i] + xs[i + 1]) * .5f, (zs[j] + zs[j + 1]) * .5f);
                    if (!footprints.Any(f => f.Rect.Contains(centre)))
                        Quad(xs[i], zs[j], xs[i + 1], zs[j + 1]);
                }

            foreach (var (rect, collider) in footprints)
            {
                // Emprise rectangulaire couverte par le module : rien à compléter.
                float inset = .05f;
                if (Covered(rect.xMin + inset, rect.yMin + inset, collider) && Covered(rect.xMax - inset, rect.yMin + inset, collider) &&
                    Covered(rect.xMin + inset, rect.yMax - inset, collider) && Covered(rect.xMax - inset, rect.yMax - inset, collider))
                    continue;
                for (float x = rect.xMin; x < rect.xMax - 1e-3f; x += fine)
                    for (float z = rect.yMin; z < rect.yMax - 1e-3f; z += fine)
                    {
                        float x1 = Mathf.Min(rect.xMax, x + fine), z1 = Mathf.Min(rect.yMax, z + fine);
                        if (!Covered((x + x1) * .5f, (z + z1) * .5f, collider))
                            Quad(x, z, x1, z1);
                    }
            }

            var mesh = new Mesh { name = "Water laboratory ground", indexFormat = IndexFormat.UInt32 };
            mesh.SetVertices(vertices);
            mesh.SetTriangles(triangles, 0);
            mesh.SetUVs(0, vertices.Select(v => new Vector2(v.x, v.z) * .5f).ToList());
            mesh.RecalculateNormals();
            mesh.RecalculateTangents();
            mesh.RecalculateBounds();

            var ground = new GameObject("Laboratory ground");
            ground.AddComponent<MeshFilter>().sharedMesh = mesh;
            var renderer = ground.AddComponent<MeshRenderer>();
            var grass = AssetDatabase.LoadAssetAtPath<Material>(FirstValleyUnity + "/M_Moss.mat");
            if (grass != null)
                renderer.sharedMaterial = grass;
            ground.AddComponent<MeshCollider>().sharedMesh = mesh;
            ground.AddComponent<FootstepSurface>().Bind(FootstepMaterial.Grass);
            return ground;
        }

        internal static void CaptureLaboratory()
        {
            var scene = EditorSceneManager.OpenScene(LaboratoryPath, OpenSceneMode.Single);
            foreach (var particles in scene.GetRootGameObjects().SelectMany(root => root.GetComponentsInChildren<ParticleSystem>()))
                particles.Simulate(2f, true, true);

            var modules = scene.GetRootGameObjects().Single(root => root.name == "Water modules").transform;
            GameObject Find(string id) => modules.Cast<Transform>().Single(child => child.name.StartsWith($"Water_{id}_", StringComparison.Ordinal)).gameObject;

            var waterfall = Find("73");
            var mist = waterfall.GetComponentsInChildren<Transform>().Single(node => node.name == "emetteur_brume_pied");
            var upstream = waterfall.GetComponentsInChildren<Transform>().Single(node => node.name == "raccord_amont").position;
            var downstream = waterfall.GetComponentsInChildren<Transform>().Single(node => node.name == "raccord_aval").position;
            var flow = Vector3.ProjectOnPlane(downstream - upstream, Vector3.up).normalized;
            var side = Vector3.Cross(Vector3.up, flow);
            Vector3 lip = mist.position + Vector3.up * 2.2f;
            Capture("water-waterfall-4m.png", lip + flow * 11f + side * 3.5f + Vector3.up * .6f, lip - Vector3.up * .8f, 55f);

            var section = Find("76");
            Bounds bounds = RendererBounds(section);
            var sectionStart = section.GetComponentsInChildren<Transform>().Single(node => node.name == "raccord_aval").position;
            Capture("water-section-stream-waterfall-pool.png", sectionStart + flow * 6f - side * 10f + Vector3.up * 9f,
                bounds.center, 50f);
            Capture("water-section-plan.png", bounds.center + Vector3.up * 46f + flow * .01f, bounds.center, 50f);

            Bounds all = RendererBounds(modules.gameObject);
            Capture("water-laboratory-overview.png", all.center + flow * 34f + Vector3.up * 26f - side * 6f, all.center, 50f);
        }

        private static void Capture(string file, Vector3 position, Vector3 target, float fieldOfView)
        {
            const int width = 1600, height = 900;
            var go = new GameObject("Water capture camera");
            var camera = go.AddComponent<Camera>();
            go.AddComponent<HDAdditionalCameraData>();
            camera.fieldOfView = fieldOfView;
            camera.nearClipPlane = .05f;
            camera.farClipPlane = 1500f;
            go.transform.SetPositionAndRotation(position, Quaternion.LookRotation(target - position, Vector3.up));
            var texture = new RenderTexture(width, height, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB);
            var image = new Texture2D(width, height, TextureFormat.RGB24, false);
            var previous = RenderTexture.active;
            try
            {
                camera.targetTexture = texture;
                for (int i = 0; i < 24; i++)                     // historique TAA, exposition et volumétrie
                    camera.Render();
                RenderTexture.active = texture;
                image.ReadPixels(new Rect(0, 0, width, height), 0, 0);
                image.Apply();
                string folder = SystemPath(CaptureFolder);
                Directory.CreateDirectory(folder);
                File.WriteAllBytes(Path.Combine(folder, file), image.EncodeToPNG());
                Debug.Log($"[EVORIA] Capture {CaptureFolder}/{file}");
            }
            finally
            {
                RenderTexture.active = previous;
                camera.targetTexture = null;
                Object.DestroyImmediate(texture);
                Object.DestroyImmediate(image);
                Object.DestroyImmediate(go);
            }
        }

        private static Bounds RendererBounds(GameObject root)
        {
            var renderers = root.GetComponentsInChildren<MeshRenderer>();
            if (renderers.Length == 0)
                return new Bounds(root.transform.position, Vector3.zero);
            Bounds bounds = renderers[0].bounds;
            foreach (var renderer in renderers.Skip(1))
                bounds.Encapsulate(renderer.bounds);
            return bounds;
        }

        // ------------------------------------------------------------------------------------------------
        // Textures procédurales (périodiques)
        // ------------------------------------------------------------------------------------------------
        private static Texture2D GeneratedTexture(string file, int size, bool linear, Func<float, float, Color> pixel,
            Action<TextureImporter> setup)
        {
            string path = $"{TexturesFolder}/{file}";
            var existing = AssetDatabase.LoadAssetAtPath<Texture2D>(path);
            if (existing != null)
                return existing;

            var texture = new Texture2D(size, size, TextureFormat.RGBA32, false, linear);
            var pixels = new Color[size * size];
            for (int y = 0; y < size; y++)
                for (int x = 0; x < size; x++)
                    pixels[y * size + x] = pixel((x + .5f) / size, (y + .5f) / size);
            texture.SetPixels(pixels);
            texture.Apply();
            File.WriteAllBytes(SystemPath(path), texture.EncodeToPNG());
            Object.DestroyImmediate(texture);

            AssetDatabase.ImportAsset(path, ImportAssetOptions.ForceSynchronousImport);
            var importer = (TextureImporter)AssetImporter.GetAtPath(path);
            importer.wrapMode = TextureWrapMode.Repeat;
            importer.mipmapEnabled = true;
            importer.sRGBTexture = !linear;
            setup?.Invoke(importer);
            importer.SaveAndReimport();
            return AssetDatabase.LoadAssetAtPath<Texture2D>(path);
        }

        // Rides allongées dans le sens du courant : fréquences entières (texture périodique), plus fortes en travers (U).
        private static readonly (int U, int V, float Amplitude, float Phase)[] Ripples =
        {
            (2, 1, .060f, .3f), (3, -1, .045f, 1.7f), (5, 2, .030f, 2.9f), (7, -2, .022f, .8f), (11, 3, .014f, 4.1f),
            (13, -4, .010f, 5.3f), (17, 5, .007f, 2.2f), (4, 7, .012f, 3.6f), (19, -6, .005f, 1.1f)
        };

        private static Vector3 RippleNormal(float u, float v, (int U, int V, float Amplitude, float Phase)[] waves, float strength)
        {
            float du = 0f, dv = 0f;
            foreach (var wave in waves)
            {
                float k = 2f * Mathf.PI;
                float c = Mathf.Cos(k * (wave.U * u + wave.V * v) + wave.Phase);
                du += wave.Amplitude * k * wave.U * c;
                dv += wave.Amplitude * k * wave.V * c;
            }
            return new Vector3(-du * strength, -dv * strength, 1f).normalized;
        }

        private static Texture2D FlowNormalTexture() => GeneratedTexture("T_Water_FlowNormal.png", 512, true,
            (u, v) =>
            {
                var n = RippleNormal(u, v, Ripples, .35f);
                return new Color(n.x * .5f + .5f, n.y * .5f + .5f, n.z * .5f + .5f, 1f);
            },
            importer => importer.textureType = TextureImporterType.NormalMap);

        private static readonly (int U, int V, float Amplitude, float Phase)[] DetailRipples =
        {
            (6, 2, .02f, .9f), (9, -3, .016f, 2.4f), (14, 5, .011f, .2f), (21, -7, .008f, 3.3f), (27, 4, .006f, 5.1f),
            (5, 11, .007f, 1.8f), (33, -9, .004f, 4.4f)
        };

        // Carte de détail HDRP : R albédo neutre, G normale Y, B lissé neutre, A normale X.
        private static Texture2D FlowDetailTexture() => GeneratedTexture("T_Water_FlowDetail.png", 256, true,
            (u, v) =>
            {
                var n = RippleNormal(u, v, DetailRipples, .45f);
                return new Color(.5f, n.y * .5f + .5f, .5f, n.x * .5f + .5f);
            }, null);

        private static Texture2D FoamTexture() => GeneratedTexture("T_Water_Foam.png", 256, false,
            (u, v) =>
            {
                const int cells = 7;
                float px = u * cells, py = v * cells;
                int cx = Mathf.FloorToInt(px), cy = Mathf.FloorToInt(py);
                float f1 = 9f, f2 = 9f;
                for (int dy = -1; dy <= 1; dy++)
                    for (int dx = -1; dx <= 1; dx++)
                    {
                        int gx = cx + dx, gy = cy + dy;
                        int wx = (gx % cells + cells) % cells, wy = (gy % cells + cells) % cells;
                        float fx = gx + Hash(wx, wy, 0, 11), fy = gy + Hash(wx, wy, 1, 11);
                        float d = Mathf.Sqrt((fx - px) * (fx - px) + (fy - py) * (fy - py));
                        if (d < f1) { f2 = f1; f1 = d; }
                        else if (d < f2) f2 = d;
                    }
                float walls = 1f - Mathf.SmoothStep(0f, .12f, f2 - f1);
                float patch = ValueNoise(u * 4f, v * 4f, 0f, 4, 5);
                float alpha = Mathf.Clamp01(.18f + .8f * walls + .35f * (patch - .5f));
                return new Color(.93f, .97f, .96f, alpha);
            },
            importer => importer.alphaIsTransparency = true);

        private static Texture2D DropletTexture() => GeneratedTexture("T_Water_Droplet.png", 64, false,
            (u, v) =>
            {
                float d = Mathf.Sqrt((u - .5f) * (u - .5f) + (v - .5f) * (v - .5f)) * 2f;
                float alpha = 1f - Mathf.SmoothStep(.7f, 1f, d);
                float light = 1f - .25f * Mathf.Clamp01(d) + .2f * Mathf.Exp(-((u - .38f) * (u - .38f) + (v - .62f) * (v - .62f)) * 90f);
                return new Color(light, light, light, alpha);
            },
            importer =>
            {
                importer.alphaIsTransparency = true;
                importer.wrapMode = TextureWrapMode.Clamp;
            });

        private static Texture3D MistMaskTexture()
        {
            string path = $"{TexturesFolder}/T_Water_MistMask.asset";
            var existing = AssetDatabase.LoadAssetAtPath<Texture3D>(path);
            if (existing != null)
                return existing;

            const int size = 32;
            var texture = new Texture3D(size, size, size, TextureFormat.RGBA32, false)
            {
                name = "T_Water_MistMask",
                wrapMode = TextureWrapMode.Repeat,
                filterMode = FilterMode.Bilinear
            };
            var colors = new Color[size * size * size];
            for (int z = 0; z < size; z++)
                for (int y = 0; y < size; y++)
                    for (int x = 0; x < size; x++)
                    {
                        float fx = x / (float)size, fy = y / (float)size, fz = z / (float)size;
                        float n = .6f * ValueNoise(fx * 4f, fy * 4f, fz * 4f, 4, 21) + .4f * ValueNoise(fx * 8f, fy * 8f, fz * 8f, 8, 22);
                        float density = Mathf.Clamp01((n - .28f) * 1.8f);
                        colors[(z * size + y) * size + x] = new Color(density, density, density, density);
                    }
            texture.SetPixels(colors);
            texture.Apply();
            AssetDatabase.CreateAsset(texture, path);
            return texture;
        }

        private static float Hash(int x, int y, int z, int seed)
        {
            unchecked
            {
                uint h = (uint)(x * 374761393 + y * 668265263 + z * 1440662683 + seed * 2246822519u);
                h = (h ^ (h >> 13)) * 1274126177u;
                h ^= h >> 16;
                return (h & 0xFFFFFF) / 16777215f;
            }
        }

        private static float ValueNoise(float x, float y, float z, int period, int seed)
        {
            int x0 = Mathf.FloorToInt(x), y0 = Mathf.FloorToInt(y), z0 = Mathf.FloorToInt(z);
            float tx = x - x0, ty = y - y0, tz = z - z0;
            tx = tx * tx * (3f - 2f * tx);
            ty = ty * ty * (3f - 2f * ty);
            tz = tz * tz * (3f - 2f * tz);
            int W(int i) => (i % period + period) % period;
            float C(int dx, int dy, int dz) => Hash(W(x0 + dx), W(y0 + dy), W(z0 + dz), seed);
            float x00 = Mathf.Lerp(C(0, 0, 0), C(1, 0, 0), tx), x10 = Mathf.Lerp(C(0, 1, 0), C(1, 1, 0), tx);
            float x01 = Mathf.Lerp(C(0, 0, 1), C(1, 0, 1), tx), x11 = Mathf.Lerp(C(0, 1, 1), C(1, 1, 1), tx);
            return Mathf.Lerp(Mathf.Lerp(x00, x10, ty), Mathf.Lerp(x01, x11, ty), tz);
        }
    }
}
