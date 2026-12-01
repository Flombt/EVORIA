#if UNITY_EDITOR
using System.IO;
using UnityEditor;
using UnityEngine;

/// <summary>
/// Script d'automatisation Unity pour EVORIA.
/// Placez ce fichier dans : Assets/Editor/EVORIA_UnityAssetPostprocessor.cs
/// 1) Configure automatiquement l'import des modeles 3D (.fbx et .blend) d'EVORIA :
///    echelle 1:1 en metres, conversion d'axes cuite, sans cameras ni lumieres parasites.
/// 2) Ajoute le menu "EVORIA > Generer tous les Prefabs 3D (avec Colliders)" dans Unity.
/// </summary>
public class EVORIA_UnityAssetPostprocessor : AssetPostprocessor
{
    private void OnPreprocessModel()
    {
        if (!assetPath.Contains("EVORIA")) return;

        ModelImporter importer = (ModelImporter)assetImporter;
        importer.globalScale = 1.0f;
        importer.useFileUnits = true;
        importer.bakeAxisConversion = true;
        importer.importCameras = false;
        importer.importLights = false;
        importer.importVisibility = false;
        importer.materialImportMode = ModelImporterMaterialImportMode.ImportStandard;
    }

    [MenuItem("EVORIA/Generer tous les Prefabs 3D (avec Colliders)")]
    public static void GenerateAllEvoriaPrefabs()
    {
        string[] guids = AssetDatabase.FindAssets("t:Model");
        string outRoot = "Assets/EVORIA_Prefabs";
        if (!AssetDatabase.IsValidFolder(outRoot))
        {
            AssetDatabase.CreateFolder("Assets", "EVORIA_Prefabs");
        }

        int count = 0;
        foreach (string guid in guids)
        {
            string path = AssetDatabase.GUIDToAssetPath(guid);
            if (!path.Contains("EVORIA")) continue;
            string ext = Path.GetExtension(path).ToLowerInvariant();
            if (ext != ".fbx" && ext != ".blend") continue;

            // Si .fbx et .blend coexistent dans le meme dossier, on privilegie .fbx pour le Prefab
            if (ext == ".blend")
            {
                string siblingFbx = Path.ChangeExtension(path, ".fbx");
                if (File.Exists(siblingFbx)) continue;
            }

            GameObject modelAsset = AssetDatabase.LoadAssetAtPath<GameObject>(path);
            if (modelAsset == null) continue;

            GameObject instance = (GameObject)PrefabUtility.InstantiatePrefab(modelAsset);
            instance.name = modelAsset.name;

            // 06_Eau_Rivieres_et_Cascades : MeshCollider sur la couche "_solide" (LOD0) uniquement.
            // Les couches "_eau" et "_ecume" restent traversables et ne projettent pas d'ombre.
            if (path.Contains("06_Eau"))
            {
                foreach (MeshRenderer mr in instance.GetComponentsInChildren<MeshRenderer>())
                {
                    string n = mr.gameObject.name;
                    if (n.EndsWith("_eau") || n.EndsWith("_ecume"))
                    {
                        mr.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
                        continue;
                    }
                    bool lodSecondaire = n.EndsWith("_LOD1") || n.EndsWith("_LOD2");
                    if (n.Contains("_solide") && !lodSecondaire && mr.GetComponent<Collider>() == null)
                    {
                        mr.gameObject.AddComponent<MeshCollider>();
                    }
                }
                PrefabUtility.SaveAsPrefabAsset(instance, $"{outRoot}/{modelAsset.name}.prefab");
                Object.DestroyImmediate(instance);
                count++;
                continue;
            }

            bool useMeshCollider = path.Contains("04_Rochers") || path.Contains("05_Ruines")
                                   || path.Contains("tronc") || path.Contains("souche") || path.Contains("racines");

            if (useMeshCollider)
            {
                foreach (MeshFilter mf in instance.GetComponentsInChildren<MeshFilter>())
                {
                    if (mf.gameObject.GetComponent<Collider>() == null)
                    {
                        mf.gameObject.AddComponent<MeshCollider>();
                    }
                }
            }
            else
            {
                Renderer[] renderers = instance.GetComponentsInChildren<Renderer>();
                if (renderers.Length > 0)
                {
                    Bounds b = renderers[0].bounds;
                    for (int i = 1; i < renderers.Length; i++) b.Encapsulate(renderers[i].bounds);
                    BoxCollider box = instance.AddComponent<BoxCollider>();
                    box.center = instance.transform.InverseTransformPoint(b.center);
                    box.size = b.size;
                }
            }

            string prefabPath = $"{outRoot}/{modelAsset.name}.prefab";
            PrefabUtility.SaveAsPrefabAsset(instance, prefabPath);
            Object.DestroyImmediate(instance);
            count++;
        }

        AssetDatabase.SaveAssets();
        AssetDatabase.Refresh();
        Debug.Log($"[EVORIA] {count} Prefabs 3D generes avec succes dans {outRoot} !");
    }
}
#endif
