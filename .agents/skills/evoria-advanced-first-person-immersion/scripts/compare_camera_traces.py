"""Compare camera replay snapshots at the same scripted markers."""

import argparse
import csv
import math
import sys
from dataclasses import dataclass
from pathlib import Path


FIELDS = (
    "marker", "time_s", "x_m", "y_m", "z_m", "qx", "qy", "qz", "qw",
    "fov_vertical_deg", "step_count",
)
TIME_TOLERANCE_S = 1e-6
QUATERNION_NORM_TOLERANCE = 1e-3


@dataclass(frozen=True)
class Sample:
    marker: str
    time: float
    position: tuple[float, float, float]
    rotation: tuple[float, float, float, float]
    fov: float
    steps: int


def parse_sample(row, line_number):
    if len(row) != len(FIELDS) or not row[0].strip():
        raise ValueError(f"Ligne {line_number} — repère ou nombre de colonnes incorrect.")
    try:
        time, x, y, z, qx, qy, qz, qw, fov = (float(raw) for raw in row[1:10])
        steps = int(row[10])
    except ValueError as error:
        raise ValueError(f"Ligne {line_number} — temps, pose, FOV et compteur doivent être numériques.") from error

    if not all(math.isfinite(value) for value in (time, x, y, z, qx, qy, qz, qw, fov)):
        raise ValueError(f"Ligne {line_number} — toutes les valeurs doivent être finies.")
    if time < 0 or steps < 0 or not 0 < fov < 180:
        raise ValueError(f"Ligne {line_number} — temps, nombre de pas ou FOV hors limites.")

    rotation = (qx, qy, qz, qw)
    norm = math.hypot(*rotation)
    if abs(norm - 1.0) > QUATERNION_NORM_TOLERANCE:
        raise ValueError(f"Ligne {line_number} — le quaternion doit être unitaire.")
    unit_rotation = tuple(component / norm for component in rotation)
    return Sample(row[0], time, (x, y, z), unit_rotation, fov, steps)


def load_trace(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        if tuple(next(reader, ())) != FIELDS:
            raise ValueError(f"L’en-tête de {path.name} doit être {','.join(FIELDS)}.")
        samples = []
        markers = set()
        for row in reader:
            sample = parse_sample(row, reader.line_num)
            if sample.marker in markers:
                raise ValueError(f"{path.name} contient le repère répété {sample.marker!r}.")
            if samples and sample.time <= samples[-1].time:
                raise ValueError(f"{path.name} doit présenter des temps strictement croissants.")
            if samples and sample.steps < samples[-1].steps:
                raise ValueError(f"{path.name} contient un compteur de pas qui diminue.")
            samples.append(sample)
            markers.add(sample.marker)

    if len(samples) < 2:
        raise ValueError(f"{path.name} doit contenir au moins deux repères.")
    return samples


def angle_between_degrees(a, b):
    # The closest point on the quaternion sphere can be b or -b.
    alignment = sum(left * right for left, right in zip(a, b))
    sign = -1 if alignment < 0 else 1
    chord = math.hypot(*(left - sign * right for left, right in zip(a, b)))
    return math.degrees(4.0 * math.asin(min(1.0, chord / 2.0)))


def compare(reference, variant, position_limit, rotation_limit, fov_limit):
    if len(reference) != len(variant):
        raise ValueError("Les traces doivent avoir le même nombre de repères.")

    max_position = max_rotation = max_fov = 0.0
    first_mismatch = None
    for base, candidate in zip(reference, variant):
        if base.marker != candidate.marker:
            raise ValueError(f"Ordre des repères différent à partir de {base.marker!r}.")
        if abs(base.time - candidate.time) > TIME_TOLERANCE_S:
            raise ValueError(f"Temps différents au repère {base.marker!r}.")

        distance = math.dist(base.position, candidate.position)
        rotation = angle_between_degrees(base.rotation, candidate.rotation)
        fov = abs(base.fov - candidate.fov)
        steps = candidate.steps - base.steps
        max_position = max(max_position, distance)
        max_rotation = max(max_rotation, rotation)
        max_fov = max(max_fov, fov)
        diverges = distance > position_limit or rotation > rotation_limit or fov > fov_limit or steps != 0
        if first_mismatch is None and diverges:
            first_mismatch = (base.marker, distance, rotation, fov, steps)

    print(f"{len(reference)} repères comparés.")
    print(f"Écarts maximaux de {max_position:.6g} m, {max_rotation:.6g}° en rotation et {max_fov:.6g}° de FOV.")
    if first_mismatch is not None:
        marker, distance, rotation, fov, steps = first_mismatch
        print(
            f"Hors tolérance au repère {marker!r} "
            f"({distance:.6g} m, {rotation:.6g}°, FOV {fov:.6g}°, écart de pas {steps:+d}).",
            file=sys.stderr,
        )
        return 1
    return 0


def nonnegative_number(raw):
    try:
        value = float(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError("Un nombre est requis.") from error
    if not math.isfinite(value) or value < 0:
        raise argparse.ArgumentTypeError("Un nombre fini positif ou nul est requis.")
    return value


def main():
    parser = argparse.ArgumentParser(description="Comparer deux traces de caméra aux mêmes repères.")
    parser.add_argument("reference", type=Path, help="trace CSV de référence")
    parser.add_argument("variant", type=Path, help="trace CSV à comparer")
    parser.add_argument("--position-m", type=nonnegative_number, required=True, help="écart autorisé en mètres")
    parser.add_argument("--rotation-deg", type=nonnegative_number, required=True, help="écart de rotation en degrés")
    parser.add_argument("--fov-deg", type=nonnegative_number, required=True, help="écart de FOV vertical en degrés")
    args = parser.parse_args()

    try:
        reference = load_trace(args.reference)
        variant = load_trace(args.variant)
        return compare(reference, variant, args.position_m, args.rotation_deg, args.fov_deg)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Trace invalide — {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
