using System;
using System.Linq;
using Evoria.Wildlife;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace Evoria.EditorTools
{
    internal static class WildlifeLaboratoryBuilder
    {
        private const string ValleyPath = "Assets/_Project/Scenes/L_FirstValley.unity";
        // Scene the laboratory was first copied from. It was removed from main and is only needed to re-provision the laboratory.
        private const string TemplatePath = "Assets/_Project/Scenes/L_PrototypeValley.unity";
        private const string LabPath = "Assets/_Project/Scenes/WildlifeLaboratory.unity";
        private const string WildlifePath = "Assets/_Project/Wildlife";
        private const string OakPath = "Assets/_Project/Environment/Trees/TREE_OAK_HERO_01.prefab";

        [MenuItem("Evoria/Wildlife/Open Laboratory")]
        private static void OpenLaboratory()
        {
            if (EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
                EditorSceneManager.OpenScene(LabPath);
        }

        [MenuItem("Evoria/Wildlife/Link Valley to Laboratory")]
        public static void LinkValley()
        {
            if (!Application.isBatchMode && !EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
                return;

            Scene valley = EditorSceneManager.OpenScene(ValleyPath, OpenSceneMode.Single);
            GameObject valleyRig = valley.GetRootGameObjects().Single(root => root.name == "Exploration Rig");
            if (valleyRig.GetComponent<WildlifeLaboratory>() == null)
            {
                valleyRig.AddComponent<WildlifeLaboratory>();
                EditorSceneManager.SaveScene(valley);
            }

            if (EditorBuildSettings.scenes.All(entry => entry.path != LabPath))
            {
                EditorBuildSettings.scenes = EditorBuildSettings.scenes
                    .Append(new EditorBuildSettingsScene(LabPath, true)).ToArray();
                AssetDatabase.SaveAssets();
            }
        }

        public static void CreateLaboratory()
        {
            // This command provisions the initial scene. Subsequent layout edits are made in Unity.
            if (AssetDatabase.LoadAssetAtPath<SceneAsset>(LabPath) != null)
                throw new InvalidOperationException($"A scene already exists at {LabPath}.");
            if (AssetDatabase.LoadAssetAtPath<SceneAsset>(TemplatePath) == null)
                throw new InvalidOperationException($"{TemplatePath} is required to provision the laboratory. Restore it from the Git history.");

            Shader lit = Shader.Find("HDRP/Lit");
            if (lit == null)
                throw new InvalidOperationException("HDRP/Lit must be available to create the laboratory.");

            string materials = $"{WildlifePath}/Materials";
            if (!AssetDatabase.IsValidFolder(materials))
                AssetDatabase.CreateFolder(WildlifePath, "Materials");

            Material coat = MaterialAt(materials, "Roe Coat", lit, "#865137");
            Material underside = MaterialAt(materials, "Roe Underside", lit, "#C29C79");
            Material rump = MaterialAt(materials, "Roe Rump", lit, "#DDCCB0");
            Material dark = MaterialAt(materials, "Roe Eyes and Hooves", lit, "#332722", 0.31f);
            Material terrain = MaterialAt(materials, "Laboratory Ground", lit, "#4B5335");
            Material rock = MaterialAt(materials, "Laboratory Stone", lit, "#65635B");
            Material pool = MaterialAt(materials, "Laboratory Water", lit, "#315D59", 0.86f);
            Material leaf = MaterialAt(materials, "Laboratory Leaves", lit, "#5E733C");

            Scene template = EditorSceneManager.OpenScene(TemplatePath, OpenSceneMode.Single);
            if (!EditorSceneManager.SaveScene(template, LabPath, true))
                throw new InvalidOperationException($"Could not create {LabPath}.");

            Scene lab = EditorSceneManager.OpenScene(LabPath, OpenSceneMode.Single);
            GameObject[] roots = lab.GetRootGameObjects();
            GameObject environment = roots.Single(root => root.name == "Environment");
            Transform ground = environment.transform.Find("Ground");
            ground.GetComponent<Renderer>().sharedMaterial = terrain;
            foreach (string prop in new[] { "Ramp", "Center Obstacle", "East Platform", "West Obstacle" })
                Object.DestroyImmediate(environment.transform.Find(prop).gameObject);

            Transform habitat = Node("Wildlife Habitat", environment.transform, Vector3.zero);
            Transform forage = Node("Forage", habitat, new Vector3(0, 0, 1.8f));
            forage.localRotation = Quaternion.Euler(0, 70f, 0);
            Transform water = Node("Water Bank", habitat, new Vector3(-5.30f, 0, 0.2f));
            water.localRotation = Quaternion.Euler(0, -90f, 0);
            Transform bedding = Node("Bedding", habitat, new Vector3(4.7f, 0, 4.8f));
            Transform west = Node("West Cover", habitat, new Vector3(-5.2f, 0, 9.4f));
            Transform east = Node("East Cover", habitat, new Vector3(5.2f, 0, 9.4f));
            Transform north = Node("North Cover", habitat, new Vector3(0, 0, 12.2f));

            Part(habitat, "Shallow Pool", pool, new Vector3(-6.9f, 0.01f, 0.2f), new Vector3(3.05f, 0.16f, 3.75f));
            Part(habitat, "West Shelter Rock", rock, new Vector3(-1.6f, 0.65f, 7.3f), new Vector3(2.2f, 1.9f, 2.3f), true);
            Part(habitat, "East Shelter Rock", rock, new Vector3(1.6f, 0.7f, 7.3f), new Vector3(2.2f, 2.0f, 2.2f), true);
            Part(habitat, "North Boulder", rock, new Vector3(0.7f, 0.65f, 9.65f), new Vector3(1.15f, 1.75f, 1.75f), true);

            var groundDetails = new System.Random(6330);
            for (int i = 0; i < 17; i++)
            {
                float angle = i * 0.37f;
                Vector3 stone = new(-6.9f + Mathf.Cos(angle) * 1.57f, 0.045f, 0.2f + Mathf.Sin(angle) * 1.91f);
                Part(habitat, $"Bank Stone {i + 1}", rock, stone, new Vector3(0.25f + (float)groundDetails.NextDouble() * 0.26f, 0.14f, 0.32f));
            }

            for (int i = 0; i < 24; i++)
            {
                float x = (float)groundDetails.NextDouble() * 1.95f - 0.55f;
                float z = 1.35f + (float)groundDetails.NextDouble() * 1.25f;
                float height = 0.10f + (float)groundDetails.NextDouble() * 0.14f;
                Transform shoot = Part(habitat, $"Browse {i + 1}", leaf, new Vector3(x, height * 0.35f, z), new Vector3(0.11f, height, 0.05f));
                shoot.localRotation = Quaternion.Euler(12f, i * 43f, i % 2 == 0 ? -24f : 22f);
            }

            GameObject oak = AssetDatabase.LoadAssetAtPath<GameObject>(OakPath);
            if (oak != null)
            {
                PlaceTree(oak, habitat, new Vector3(-9.2f, 0, 9.2f), 0.70f, 27f);
                PlaceTree(oak, habitat, new Vector3(8.4f, 0, 10.1f), 0.78f, 148f);
                PlaceTree(oak, habitat, new Vector3(-0.6f, 0, 14.1f), 0.92f, 216f);
            }

            Transform rig = roots.Single(root => root.name == "Exploration Rig").transform;
            rig.position = new Vector3(0, 0.05f, -7.8f);
            Transform observer = rig.GetComponentInChildren<Camera>().transform;
            DeerAgent deer = BuildDeer(habitat, forage, coat, underside, rump, dark);
            SetReferences(deer, ("observer", observer), ("forage", forage), ("water", water), ("bedding", bedding));
            var agentData = new SerializedObject(deer);
            SetArray(agentData.FindProperty("covers"), new Object[] { west, east, north });
            agentData.FindProperty("obstacles").intValue = 1 << 0;
            agentData.ApplyModifiedPropertiesWithoutUndo();
            WildlifeLaboratory labLink = rig.GetComponent<WildlifeLaboratory>() ?? rig.gameObject.AddComponent<WildlifeLaboratory>();
            SetReferences(labLink, ("observer", observer), ("deer", deer));
            EditorSceneManager.SaveScene(lab);
            LinkValley();
        }

        private static DeerAgent BuildDeer(Transform parent, Transform forage, Material coat, Material underside, Material rump, Material dark)
        {
            Transform deer = Node("Roe Deer", parent, forage.localPosition);
            deer.localRotation = forage.localRotation;
            deer.gameObject.layer = 2;
            var controller = deer.gameObject.AddComponent<CharacterController>();
            controller.radius = 0.29f;
            controller.height = 0.91f;
            controller.center = Vector3.up * 0.455f;
            controller.stepOffset = 0.19f;
            controller.slopeLimit = 39f;
            controller.skinWidth = 0.035f;
            var agent = deer.gameObject.AddComponent<DeerAgent>();
            DeerPose pose = deer.GetComponent<DeerPose>();
            Transform body = Node("Body", deer, new Vector3(0, 0.675f, 0));
            Transform chest = Node("Thorax", body, new Vector3(0, 0, 0.18f));
            Part(body, "Back and Belly", coat, new Vector3(0, 0.015f, -0.075f), new Vector3(0.35f, 0.33f, 0.82f));
            Part(body, "Flanks", underside, new Vector3(0, -0.074f, -0.035f), new Vector3(0.247f, 0.20f, 0.68f));
            Part(chest, "Shoulders", coat, new Vector3(0, 0.005f, 0.065f), new Vector3(0.33f, 0.36f, 0.39f));
            Part(body, "Rump Patch", rump, new Vector3(0, -0.03f, -0.41f), new Vector3(0.28f, 0.24f, 0.19f));
            Transform tail = Node("Tail", body, new Vector3(0, 0.02f, -0.48f));
            Part(tail, "Tail Fur", coat, new Vector3(0, -0.016f, -0.037f), new Vector3(0.058f, 0.068f, 0.13f));

            Transform neck = Node("Neck", body, new Vector3(0, 0.007f, 0.284f));
            Transform crest = Part(neck, "Neck Fur", coat, new Vector3(0, 0.133f, 0.105f), new Vector3(0.205f, 0.385f, 0.216f));
            crest.localRotation = Quaternion.Euler(37f, 0, 0);
            Transform throat = Part(neck, "Throat", underside, new Vector3(0, 0.115f, 0.163f), new Vector3(0.137f, 0.29f, 0.153f));
            throat.localRotation = crest.localRotation;
            Transform head = Node("Head", neck, new Vector3(0, 0.268f, 0.213f));
            Part(head, "Skull", coat, new Vector3(0, 0.018f, 0.013f), new Vector3(0.194f, 0.191f, 0.24f));
            Part(head, "Snout", coat, new Vector3(0, -0.035f, 0.14f), new Vector3(0.143f, 0.132f, 0.208f));
            Part(head, "Nose", dark, new Vector3(0, -0.023f, 0.237f), new Vector3(0.10f, 0.070f, 0.069f));
            Transform jaw = Node("Jaw", head, new Vector3(0, -0.051f, 0.045f));
            Part(jaw, "Lower Lip", underside, new Vector3(0, -0.028f, 0.095f), new Vector3(0.108f, 0.056f, 0.19f));
            Transform leftEye = Part(head, "Left Eye", dark, new Vector3(-0.084f, 0.048f, 0.063f), new Vector3(0.045f, 0.044f, 0.06f));
            Transform rightEye = Part(head, "Right Eye", dark, new Vector3(0.084f, 0.048f, 0.063f), leftEye.localScale);
            Transform leftEar = MakeEar(head, "Left Ear", -1f, coat, underside);
            Transform rightEar = MakeEar(head, "Right Ear", 1f, coat, underside);

            SetReferences(pose, ("body", body), ("chest", chest), ("neck", neck), ("head", head), ("jaw", jaw),
                ("leftEar", leftEar), ("rightEar", rightEar), ("leftEye", leftEye), ("rightEye", rightEye), ("tail", tail));

            var serialized = new SerializedObject(pose);
            SerializedProperty legs = serialized.FindProperty("legs");
            legs.arraySize = 4;
            for (int i = 0; i < legs.arraySize; i++)
                MakeLeg(body, legs.GetArrayElementAtIndex(i), i, coat, dark);
            serialized.ApplyModifiedPropertiesWithoutUndo();
            return agent;
        }

        private static Transform MakeEar(Transform head, string name, float side, Material coat, Material inner)
        {
            Transform ear = Node(name, head, new Vector3(side * 0.07f, 0.082f, -0.038f));
            ear.localRotation = Quaternion.Euler(5f, 0, -side * 49f);
            Part(ear, "Outer Ear", coat, new Vector3(0, 0.103f, 0), new Vector3(0.10f, 0.225f, 0.058f));
            Part(ear, "Inner Ear", inner, new Vector3(0, 0.105f, 0.023f), new Vector3(0.065f, 0.169f, 0.025f));
            return ear;
        }

        private static void MakeLeg(Transform body, SerializedProperty data, int index, Material coat, Material dark)
        {
            bool fore = index < 2;
            bool left = index % 2 == 0;
            float side = left ? -1f : 1f;
            float upperLength = fore ? 0.333f : 0.315f;
            float lowerLength = fore ? 0.337f : 0.376f;
            string name = (left ? "Left " : "Right ") + (fore ? "Foreleg" : "Hindleg");
            Transform upper = Node(name, body, new Vector3(0.114f * side, fore ? -0.012f : -0.015f, fore ? 0.23f : -0.32f));
            Part(upper, "Upper Limb", coat, new Vector3(0, -0.085f, 0), new Vector3(fore ? 0.142f : 0.19f, 0.29f, fore ? 0.15f : 0.22f));
            Part(upper, "Upper Tendon", coat, new Vector3(0, -upperLength * 0.58f, 0), new Vector3(0.075f, upperLength * 0.97f, 0.081f));
            Transform lower = Node("Lower Leg", upper, Vector3.down * upperLength);
            Part(lower, "Shin", coat, Vector3.down * (lowerLength * 0.5f), new Vector3(0.049f, lowerLength + 0.035f, 0.062f));
            Transform hoof = Node("Hoof", lower, Vector3.down * lowerLength);
            Part(hoof, "Left Toe", dark, new Vector3(-0.015f, 0, 0.011f), new Vector3(0.036f, 0.067f, 0.093f));
            Part(hoof, "Right Toe", dark, new Vector3(0.016f, 0, 0.011f), new Vector3(0.036f, 0.067f, 0.093f));
            data.FindPropertyRelative("upper").objectReferenceValue = upper;
            data.FindPropertyRelative("lower").objectReferenceValue = lower;
            data.FindPropertyRelative("hoof").objectReferenceValue = hoof;
            data.FindPropertyRelative("upperLength").floatValue = upperLength;
            data.FindPropertyRelative("lowerLength").floatValue = lowerLength;
            data.FindPropertyRelative("fore").boolValue = fore;
            data.FindPropertyRelative("phaseOffset").floatValue = fore ? (left ? 0f : 0.50f) : (left ? 0.70f : 0.20f);
        }

        private static void PlaceTree(GameObject prefab, Transform parent, Vector3 position, float scale, float yaw)
        {
            var tree = (GameObject)PrefabUtility.InstantiatePrefab(prefab, parent);
            tree.transform.SetLocalPositionAndRotation(position, Quaternion.Euler(0f, yaw, 0f));
            tree.transform.localScale = Vector3.one * scale;
        }

        private static Material MaterialAt(string folder, string name, Shader shader, string hex, float smoothness = 0.25f)
        {
            string path = $"{folder}/{name.Replace(' ', '_')}.mat";
            Material material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material != null)
                return material;

            ColorUtility.TryParseHtmlString(hex, out Color color);
            material = new Material(shader) { name = name };
            material.SetColor("_BaseColor", color);
            material.SetFloat("_Smoothness", smoothness);
            AssetDatabase.CreateAsset(material, path);
            return material;
        }

        private static Transform Node(string name, Transform parent, Vector3 position)
        {
            var node = new GameObject(name);
            node.transform.SetParent(parent, false);
            node.transform.localPosition = position;
            return node.transform;
        }

        private static Transform Part(Transform parent, string name, Material material, Vector3 position, Vector3 scale, bool solid = false)
        {
            GameObject part = GameObject.CreatePrimitive(PrimitiveType.Sphere);
            part.name = name;
            part.transform.SetParent(parent, false);
            part.transform.localPosition = position;
            part.transform.localScale = scale;
            part.GetComponent<MeshRenderer>().sharedMaterial = material;
            if (!solid)
                Object.DestroyImmediate(part.GetComponent<Collider>());
            return part.transform;
        }

        private static void SetReferences(Object item, params (string name, Object target)[] entries)
        {
            var data = new SerializedObject(item);
            foreach ((string name, Object target) in entries)
                data.FindProperty(name).objectReferenceValue = target;
            data.ApplyModifiedPropertiesWithoutUndo();
        }

        private static void SetArray(SerializedProperty array, Object[] references)
        {
            array.arraySize = references.Length;
            for (int i = 0; i < references.Length; i++)
                array.GetArrayElementAtIndex(i).objectReferenceValue = references[i];
        }
    }
}
