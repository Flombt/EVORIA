"""Windows power state and sampled GPU, memory and disk telemetry."""

import ctypes
import shutil
import subprocess
from ctypes import wintypes

import psutil

from common import ROOT, timestamp

GIB = 1024 ** 3
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


class PowerStatus(ctypes.Structure):
    _fields_ = [
        ("ac", wintypes.BYTE),
        ("battery_flag", wintypes.BYTE),
        ("battery_percent", wintypes.BYTE),
        ("system_flag", wintypes.BYTE),
        ("battery_life", wintypes.DWORD),
        ("battery_full_life", wintypes.DWORD),
    ]


def ac_online():
    status = PowerStatus()
    if ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(status)):
        return {0: False, 1: True}.get(status.ac)
    return None


def sleep_guard(active):
    continuous, system_required = 0x80000000, 0x00000001
    return bool(ctypes.windll.kernel32.SetThreadExecutionState(
        continuous | (system_required if active else 0)
    ))


def _numeric(value):
    try:
        return float(value)
    except ValueError:
        return None


def sample():
    command = ["nvidia-smi", "--query-gpu=name,driver_version,temperature.gpu,"
               "memory.used,memory.total,utilization.gpu,power.draw",
               "--format=csv,noheader,nounits"]
    gpu = dict.fromkeys(("gpu", "driver", "temp_c", "vram_mib", "vram_total_mib", "gpu_pct", "gpu_w"))
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True,
                                timeout=4, creationflags=NO_WINDOW)
        name, driver, *values = [part.strip() for part in result.stdout.splitlines()[0].split(",")]
        gpu.update(gpu=name, driver=driver, **dict(zip(
            ("temp_c", "vram_mib", "vram_total_mib", "gpu_pct", "gpu_w"), map(_numeric, values)
        )))
    except (OSError, subprocess.SubprocessError, IndexError, ValueError):
        pass
    ram = psutil.virtual_memory()
    return {**gpu, "time": timestamp(), "ac": ac_online(),
            "ram_used_gib": round((ram.total - ram.available) / GIB, 2),
            "ram_available_gib": round(ram.available / GIB, 2),
            "disk_free_gib": round(shutil.disk_usage(ROOT).free / GIB, 2)}
