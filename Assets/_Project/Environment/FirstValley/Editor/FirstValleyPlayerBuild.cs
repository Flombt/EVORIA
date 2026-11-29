using System;
using System.IO;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace Evoria.Environment.Editor
{
    public static class FirstValleyPlayerBuild
    {
        private const string Menu = "EVORIA/First Valley/Build playable valley";

        [MenuItem(Menu, true)]
        private static bool CanBuild() => !EditorApplication.isPlayingOrWillChangePlaymode &&
                                          !EditorApplication.isCompiling;

        [MenuItem(Menu)]
        public static void Build()
        {
            BuildTarget target = EditorUserBuildSettings.activeBuildTarget;
            string path = target switch
            {
                BuildTarget.StandaloneWindows64 => "Builds/Windows/Evoria.exe",
                BuildTarget.StandaloneOSX => "Builds/macOS/Evoria.app",
                _ => throw new InvalidOperationException("Select Windows x64 or macOS in Build Profiles first.")
            };
            if (!BuildPipeline.IsBuildTargetSupported(BuildTargetGroup.Standalone, target))
                throw new InvalidOperationException($"Install the Unity build support module for {target}.");

            string output = Path.GetFullPath(path);
            Directory.CreateDirectory(Path.GetDirectoryName(output));
            if (!Application.isBatchMode)
            {
                output = EditorUtility.SaveFilePanel("Build playable First Valley",
                    Path.GetDirectoryName(output), Path.GetFileNameWithoutExtension(output), Path.GetExtension(output).TrimStart('.'));
                if (string.IsNullOrEmpty(output))
                    return;
            }

            var valley = FirstValleySetup.PrepareScene();
            if (!valley.isLoaded)
                return;
            if (valley.isDirty &&
                (!EditorSceneManager.SaveModifiedScenesIfUserWantsTo(new[] { valley }) || valley.isDirty))
                return;

            var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
            {
                scenes = new[] { FirstValleySetup.ScenePath },
                locationPathName = output,
                target = target,
                targetGroup = BuildTargetGroup.Standalone,
                options = BuildOptions.None
            });
            if (report.summary.result != BuildResult.Succeeded || !File.Exists(output) && !Directory.Exists(output))
                throw new InvalidOperationException($"First Valley build result: {report.summary.result}. Check the Editor log.");

            Debug.Log($"Playable First Valley built for {target} at {output}.");
        }
    }
}
