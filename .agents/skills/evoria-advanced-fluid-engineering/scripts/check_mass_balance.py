"""Check cumulative mass balance recorded by a quantitative fluid simulation."""

import argparse
import csv
import math
import sys
from pathlib import Path


FIELDS = ("time_s", "mass_kg", "in_kg", "out_kg")


def nonnegative_float(raw):
    try:
        value = float(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError("Un nombre positif ou nul est attendu.") from error
    if not math.isfinite(value) or value < 0:
        raise argparse.ArgumentTypeError("Un nombre fini positif ou nul est attendu.")
    return value


def parse_sample(row, line_number):
    if len(row) != len(FIELDS):
        raise ValueError(f"Ligne {line_number} — quatre colonnes sont attendues.")
    try:
        values = tuple(float(value) for value in row)
    except ValueError as error:
        raise ValueError(f"Ligne {line_number} — chaque colonne doit être numérique.") from error
    if any(not math.isfinite(value) or value < 0 for value in values):
        raise ValueError(f"Ligne {line_number} — les nombres doivent être finis et positifs ou nuls.")
    return values


def check_file(path, absolute_kg, relative):
    with path.open(encoding="utf-8-sig", newline="") as data:
        rows = csv.reader(data, strict=True)
        if tuple(next(rows, ())) != FIELDS:
            raise ValueError(f"L’en-tête doit être {','.join(FIELDS)}.")
        initial = next(rows, None)
        if initial is None:
            raise ValueError("L’état initial est manquant.")
        previous_time, initial_mass, previous_in, previous_out = parse_sample(initial, rows.line_num)
        if previous_in != 0 or previous_out != 0:
            raise ValueError("Les compteurs cumulés doivent commencer à zéro.")

        sample_count = 1
        max_error = 0.0
        max_error_time = previous_time
        first_failure = None
        for row in rows:
            time, mass, incoming, outgoing = parse_sample(row, rows.line_num)
            if time <= previous_time:
                raise ValueError(f"Ligne {rows.line_num} — les temps doivent croître strictement.")
            if incoming < previous_in or outgoing < previous_out:
                raise ValueError(f"Ligne {rows.line_num} — un compteur cumulé a diminué.")

            residual = math.fsum((mass, -initial_mass, -incoming, outgoing))
            limit = absolute_kg + relative * max(initial_mass, incoming)
            if not math.isfinite(limit):
                raise ValueError(f"Ligne {rows.line_num} — la tolérance calculée dépasse la plage numérique.")
            if abs(residual) > max_error:
                max_error, max_error_time = abs(residual), time
            if first_failure is None and abs(residual) > limit:
                first_failure = (time, residual, limit)

            previous_time, previous_in, previous_out = time, incoming, outgoing
            sample_count += 1

    if sample_count < 2:
        raise ValueError("Il faut l’état initial et au moins un relevé ultérieur.")
    print(f"{sample_count} relevés, écart absolu maximal {max_error:.6g} kg à t={max_error_time:.6g} s.")
    if first_failure is not None:
        time, residual, limit = first_failure
        print(
            f"Bilan hors tolérance à t={time:.6g} s — résidu {residual:.6g} kg, seuil {limit:.6g} kg.",
            file=sys.stderr,
        )
        return 1

    print("Bilan dans les tolérances pour chaque relevé.")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Contrôler le bilan cumulé de masse d’un export CSV.")
    parser.add_argument("samples", type=Path, help="chemin du CSV")
    parser.add_argument("--absolute-kg", required=True, type=nonnegative_float, help="tolérance absolue en kg")
    parser.add_argument("--relative", required=True, type=nonnegative_float, help="tolérance relative en fraction")
    args = parser.parse_args()

    try:
        return check_file(args.samples, args.absolute_kg, args.relative)
    except (OSError, ValueError, OverflowError, csv.Error) as error:
        print(f"Bilan invalide — {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
