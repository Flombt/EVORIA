"""Read system RAM and NVIDIA VRAM once before a costly Blender operation."""

import argparse
import ctypes
from ctypes import wintypes
import math
import subprocess
import sys


GIB = 1024**3
MIB = 1024**2
WATCH = 10
PAUSE = 11
UNKNOWN = 12


class MemoryStatus(ctypes.Structure):
    """Windows MEMORYSTATUSEX layout."""

    _fields_ = [
        ("length", wintypes.DWORD),
        ("load", wintypes.DWORD),
        ("total_physical", ctypes.c_uint64),
        ("available_physical", ctypes.c_uint64),
        ("total_page_file", ctypes.c_uint64),
        ("available_page_file", ctypes.c_uint64),
        ("total_virtual", ctypes.c_uint64),
        ("available_virtual", ctypes.c_uint64),
        ("available_extended_virtual", ctypes.c_uint64),
    ]


def physical_memory():
    if sys.platform != "win32":
        return None

    status = MemoryStatus()
    status.length = ctypes.sizeof(status)
    read_memory = ctypes.WinDLL("kernel32").GlobalMemoryStatusEx
    read_memory.argtypes = [ctypes.POINTER(MemoryStatus)]
    read_memory.restype = wintypes.BOOL
    if not read_memory(ctypes.byref(status)):
        return None

    total = status.total_physical
    if total > 0 and status.available_physical <= total:
        return total - status.available_physical, total
    return None


def nvidia_memory(gpu_index):
    command = [
        "nvidia-smi",
        "--query-gpu=memory.used,memory.total",
        "--format=csv,noheader,nounits",
    ]
    if gpu_index is not None:
        command.append(f"--id={gpu_index}")

    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=5, check=True)
        rows = result.stdout.strip().splitlines()
        if len(rows) == 1:
            used, total = (int(value) for value in rows[0].split(","))
            if 0 <= used <= total and total > 0:
                return used * MIB, total * MIB
    except (OSError, subprocess.SubprocessError, ValueError):
        return None
    return None


def report(label, usage, extra_gib, warn_percent, pause_percent):
    if usage is None:
        print(f"{label} · mesure inconnue")
        return UNKNOWN

    used, total = usage
    observed_percent = 100 * used / total
    expected_percent = observed_percent
    projection = "projection non renseignée"
    if extra_gib is not None:
        expected_percent += 100 * extra_gib / (total / GIB)
        projection = f"projection {expected_percent:.1f} %"

    code, status = 0, "SOUS LES SEUILS"
    if expected_percent >= pause_percent:
        code, status = PAUSE, "PAUSE"
    elif expected_percent >= warn_percent:
        code, status = WATCH, "À SURVEILLER"
    print(f"{label} · {used / GIB:.2f}/{total / GIB:.2f} GiB "
          f"({observed_percent:.1f} %) · {projection} · {status}")
    return code


def main(args=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gpu-index", type=int, help="Index NVIDIA du GPU utilisé par Blender.")
    parser.add_argument("--extra-ram-gib", type=float, help="Hausse estimée de la RAM physique au pic.")
    parser.add_argument("--extra-vram-gib", type=float, help="Hausse estimée de la VRAM dédiée au pic.")
    parser.add_argument("--warn-percent", type=float, default=75)
    parser.add_argument("--pause-percent", type=float, default=85)
    options = parser.parse_args(args)
    if not 0 < options.warn_percent < options.pause_percent <= 100:
        parser.error("Les seuils doivent vérifier 0 < avertissement < pause <= 100.")
    for extra in (options.extra_ram_gib, options.extra_vram_gib):
        if extra is not None and (not math.isfinite(extra) or extra < 0):
            parser.error("Les hausses estimées doivent être finies et positives ou nulles.")
    if options.gpu_index is not None and options.gpu_index < 0:
        parser.error("L’index NVIDIA doit être positif ou nul.")

    states = (
        report("RAM physique Windows", physical_memory(), options.extra_ram_gib,
               options.warn_percent, options.pause_percent),
        report("VRAM NVIDIA dédiée", nvidia_memory(options.gpu_index), options.extra_vram_gib,
               options.warn_percent, options.pause_percent),
    )
    return next(code for code in (PAUSE, UNKNOWN, WATCH, 0) if code in states)


if __name__ == "__main__":
    sys.exit(main())
