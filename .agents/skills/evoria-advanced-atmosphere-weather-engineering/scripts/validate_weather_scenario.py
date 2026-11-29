#!/usr/bin/env python3
"""Check the version 1 liquid-column weather example and its water integral."""

import argparse
import json
import math
import re
import sys
from datetime import datetime
from pathlib import Path


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"clé JSON en double : {key}")
        result[key] = value
    return result


def require_object(value, label):
    if not isinstance(value, dict):
        raise ValueError(f"{label} doit être un objet")
    return value


def require_number(value, label, minimum=None, maximum=None):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f"{label} doit être un nombre fini")
    if minimum is not None and value < minimum:
        raise ValueError(f"{label} doit être supérieur ou égal à {minimum:g}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{label} doit être inférieur ou égal à {maximum:g}")
    return value


def require_vector(value, label):
    if not isinstance(value, list) or len(value) != 3:
        raise ValueError(f"{label} doit contenir trois composantes")
    for index, component in enumerate(value):
        require_number(component, f"{label}[{index}]")


def validate_start(instant):
    if not isinstance(instant, str) or not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", instant
    ):
        raise ValueError("startUtc doit suivre YYYY-MM-DDTHH:MM:SSZ")
    try:
        datetime.fromisoformat(instant[:-1] + "+00:00")
    except ValueError as error:
        raise ValueError(f"startUtc contient une date ou une heure invalide ({error})") from error


def rainfall_integral(keyframes):
    if not isinstance(keyframes, list) or len(keyframes) < 2:
        raise ValueError("keyframes doit contenir au moins deux clés")
    previous_time = None
    previous_ground = 0
    increments = []

    for index, entry in enumerate(keyframes):
        label = f"keyframes[{index}]"
        keyframe = require_object(entry, label)
        time = require_number(keyframe.get("timeSeconds"), f"{label}.timeSeconds", 0)
        if previous_time is None and time != 0:
            raise ValueError("la première clé doit commencer à t=0")
        if previous_time is not None and time <= previous_time:
            raise ValueError(f"{label}.timeSeconds doit être strictement croissant")

        require_number(keyframe.get("airTemperatureC"), f"{label}.airTemperatureC", -273.15)
        require_number(keyframe.get("relativeHumidityPct"), f"{label}.relativeHumidityPct", 0, 100)
        require_number(keyframe.get("cloudCover01"), f"{label}.cloudCover01", 0, 1)
        require_vector(keyframe.get("windMps"), f"{label}.windMps")
        aloft = require_number(keyframe.get("rainAloftMmPerHour"), f"{label}.rainAloftMmPerHour", 0)
        ground = require_number(
            keyframe.get("rainAtGroundMmPerHour"), f"{label}.rainAtGroundMmPerHour", 0, aloft
        )
        if previous_time is not None:
            mean_rate = 0.5 * previous_ground + 0.5 * ground
            increments.append(mean_rate * ((time - previous_time) / 3600))
        previous_time = time
        previous_ground = ground

    return math.fsum(increments), previous_time


def validate(data):
    scenario = require_object(data, "scénario")
    version = scenario.get("schemaVersion")
    if type(version) is not int or version != 1:
        raise ValueError("schemaVersion doit être l’entier 1")
    case_id = scenario.get("caseId")
    if not isinstance(case_id, str) or not case_id.strip():
        raise ValueError("caseId doit être renseigné")
    seed = scenario.get("seed")
    if type(seed) is not int or not 0 <= seed <= 2**32 - 1:
        raise ValueError("seed doit être un entier entre 0 et 2³²−1")
    validate_start(scenario.get("startUtc"))

    site = require_object(scenario.get("site"), "site")
    require_number(site.get("latitudeDeg"), "site.latitudeDeg", -90, 90)
    require_number(site.get("longitudeDeg"), "site.longitudeDeg", -180, 180)
    require_number(site.get("altitudeM"), "site.altitudeM")

    camera = require_object(scenario.get("camera"), "camera")
    require_vector(camera.get("positionM"), "camera.positionM")
    require_number(camera.get("yawDeg"), "camera.yawDeg")
    require_number(camera.get("pitchDeg"), "camera.pitchDeg", -90, 90)
    fov = require_number(camera.get("verticalFovDeg"), "camera.verticalFovDeg")
    if not 0 < fov < 180:
        raise ValueError("camera.verticalFovDeg doit être entre 0 et 180° (exclus)")

    rainfall_mm, duration = rainfall_integral(scenario.get("keyframes"))
    step = require_number(scenario.get("weatherStepSeconds"), "weatherStepSeconds", maximum=duration)
    if step <= 0:
        raise ValueError("weatherStepSeconds doit être strictement positif")
    expected_mm = require_number(scenario.get("expectedGroundRainMm"), "expectedGroundRainMm", 0)
    if not math.isclose(rainfall_mm, expected_mm, rel_tol=0, abs_tol=1e-6):
        raise ValueError(f"lame d’eau calculée {rainfall_mm:.9g} mm, attendue {expected_mm:.9g} mm")
    return case_id, duration, rainfall_mm


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", type=Path)
    args = parser.parse_args()

    try:
        with args.scenario.open(encoding="utf-8") as stream:
            data = json.load(stream, object_pairs_hook=unique_object)
        case_id, duration, rainfall_mm = validate(data)
    except (OSError, ValueError, OverflowError) as error:
        print(f"{args.scenario} : {error}", file=sys.stderr)
        return 1

    print(f"{case_id} : {duration:g} s, {rainfall_mm:g} mm au sol")
    return 0


if __name__ == "__main__":
    sys.exit(main())
