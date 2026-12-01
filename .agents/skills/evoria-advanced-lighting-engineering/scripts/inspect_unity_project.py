"""Read the Unity, package and serialized pipeline configuration without opening Unity."""

import argparse
import json
import re
import sys
from pathlib import Path

PACKAGES = (
    "com.unity.render-pipelines.high-definition",
    "com.unity.render-pipelines.core",
    "com.unity.shadergraph",
    "com.unity.visualeffectgraph",
)
HDRP_FIELDS = (
    "supportSSR", "supportSSRTransparent", "supportSSGI", "supportWater",
    "supportVolumetrics", "supportVolumetricClouds", "supportSubsurfaceScattering",
    "supportContactShadows", "supportScreenSpaceShadows", "supportRayTracing",
    "lightProbeSystem", "supportProbeVolumeScenarios", "supportProbeVolumeScenarioBlending",
    "probeVolumeMemoryBudget", "supportProbeVolumeGPUStreaming", "supportProbeVolumeDiskStreaming",
)
GRAPHICS_APIS = {2: "Direct3D11", 16: "Metal", 17: "OpenGLCore", 18: "Direct3D12", 21: "Vulkan"}


def read_text(path):
    return path.read_text(encoding="utf-8-sig")


def field(data, name):
    match = re.search(rf"^[ \t]*{re.escape(name)}:[ \t]*(.*)$", data, re.M)
    return match[1].strip() if match else None


def reference_guid(reference):
    match = re.search(r"\bguid: ([0-9a-f]{32})", reference or "", re.I)
    return match[1] if match else None


def package_configuration(root):
    requested = json.loads(read_text(root / "Packages/manifest.json"))["dependencies"]
    locked = json.loads(read_text(root / "Packages/packages-lock.json"))["dependencies"]
    cache = root / "Library/PackageCache"
    packages = {}
    findings = []
    for package in PACKAGES:
        lock_entry = locked.get(package, {})
        cached = [json.loads(read_text(item))["version"] for item in sorted(cache.glob(f"{package}@*/package.json"))]
        entry = {"declared": requested.get(package), "locked": lock_entry.get("version"), "cached": cached}
        packages[package] = entry
        if entry["declared"] and entry["declared"] != entry["locked"]:
            findings.append(f"{package}: le manifest et le lock divergent, vérifier la résolution Unity.")
        if entry["locked"] and entry["locked"] not in cached:
            findings.append(f"{package}: version du lock absente du cache inspecté.")
    return packages, findings


def target_graphics_apis(settings):
    entries = []
    pattern = r"m_BuildTarget: (\S+)\s+m_APIs: ([0-9a-fA-F]*)\s+m_Automatic: ([01])"
    for target, serialized, automatic in re.findall(pattern, settings):
        raw = bytes.fromhex(serialized)
        values = [int.from_bytes(raw[i:i + 4], "little") for i in range(0, len(raw), 4)]
        names = [GRAPHICS_APIS.get(number, f"enum:{number}") for number in values] if len(raw) % 4 == 0 else None
        entries.append({"target": target, "automatic": automatic == "1", "serialized": serialized, "apis": names})
    return entries


def inspect(root):
    version = read_text(root / "ProjectSettings/ProjectVersion.txt")
    graphics = read_text(root / "ProjectSettings/GraphicsSettings.asset")
    player = read_text(root / "ProjectSettings/ProjectSettings.asset")
    quality = read_text(root / "ProjectSettings/QualitySettings.asset")
    packages, findings = package_configuration(root)
    default_guid = reference_guid(field(graphics, "m_CustomRenderPipeline"))
    global_guid = reference_guid(field(graphics, "UnityEngine.Rendering.HighDefinition.HDRenderPipeline"))
    levels = []
    for name, body in re.findall(r"^    name: ([^\n]+)\n(.*?)(?=^    name: |^  m_PerPlatformDefaultQuality:|\Z)",
                                 quality, re.M | re.S):
        levels.append({"name": name, "overrideGuid": reference_guid(field(body, "customRenderPipeline"))})

    assets = {}
    pending = {guid for guid in (default_guid, global_guid, *(level["overrideGuid"] for level in levels)) if guid}
    for meta in (root / "Assets").rglob("*.asset.meta"):
        if not pending:
            break
        guid = field(read_text(meta), "guid")
        if guid in pending:
            asset = meta.with_suffix("")
            if asset.is_file():
                assets[guid] = asset
                pending.remove(guid)
    if pending:
        findings.append(f"Assets référencés absents d'Assets/: {', '.join(sorted(pending))}.")

    pipelines = {}
    for guid in sorted({default_guid, *(level["overrideGuid"] for level in levels)} - {None}):
        if guid in assets:
            asset = assets[guid]
            data = read_text(asset)
            pipelines[guid] = {
                "asset": asset.relative_to(root).as_posix(),
                "serializedCapabilities": {name: field(data, name) for name in HDRP_FIELDS},
            }
    scene_dir = root / "Assets/_Project/Scenes"
    return {
        "project": str(root),
        "editor": field(version, "m_EditorVersionWithRevision") or field(version, "m_EditorVersion"),
        "packages": packages,
        "colorSpaceEnum": field(player, "m_ActiveColorSpace"),
        "targetGraphicsApis": target_graphics_apis(player),
        "defaultPipelineGuid": default_guid,
        "globalSettingsAsset": assets[global_guid].relative_to(root).as_posix() if global_guid in assets else None,
        "currentQualityIndexOnDisk": field(quality, "m_CurrentQuality"),
        "standaloneQualityIndexOnDisk": field(quality, "Standalone"),
        "qualityLevels": levels,
        "pipelineAssets": pipelines,
        "scenes": sorted(item.relative_to(root).as_posix() for item in scene_dir.rglob("*.unity")),
        "findings": findings,
        "evidence": "Relevé de fichiers. Vérifier la résolution, la caméra, les passes et le Player séparément.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Racine Unity contenant ProjectSettings/ et Packages/")
    args = parser.parse_args()
    try:
        report = inspect(args.project.resolve())
    except (OSError, ValueError, KeyError) as error:
        print(f"Erreur de relevé: {error}", file=sys.stderr)
        return 1
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
