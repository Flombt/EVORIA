"""One real oak frame and one real sm_120 tensor calculation."""

import sys
import time
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "App"))

import torch
from PIL import Image

from comfy import Comfy
from common import ROOT, config, write_json
from hardware import sample

a = torch.arange(16, device="cuda", dtype=torch.float32).reshape(4, 4)
assert (a @ a.T)[0, 0].item() == 14.0
print("CUDA", torch.__version__, torch.version.cuda, torch.cuda.get_device_name(),
      torch.cuda.get_device_capability(), torch.cuda.get_arch_list(), flush=True)
del a
torch.cuda.empty_cache()
cfg = config()
cfg["defaults"]["timeout_seconds"] = 360
comfy = Comfy(cfg)
started = time.monotonic()
stats = comfy.start()
print("Démarrage ComfyUI", round(time.monotonic() - started, 2), "s", flush=True)
write_json(ROOT / "Benchmarks" / "system_stats.json", stats)
job = {
    "model": "z-nvfp4", "actual_width": 832, "actual_height": 1216, "seed": 292026,
    "steps": 8, "prompt_id": str(uuid.uuid4()), "stage_prefix": "oak-probe",
    "prompt": (
        "Natural history field photograph of one mature pedunculate oak (Quercus robur) "
        "at the edge of a damp lowland woodland in western Europe. Full tree from root flare to top "
        "with clear margins. Massive deeply fissured grey-brown trunk, low spreading unequal "
        "scaffold limbs, broad irregular domed crown and fine gray twigs through open gaps. "
        "Clusters of rounded-lobed leaves with natural varied olive greens. Real leaf litter and "
        "short meadow grass on softly sloping ground. Documentary 42 mm portrait frame from "
        "human eye level, bright overcast summer daylight, restrained color and realistic bark, "
        "quiet background, no text or overlaid graphics."
    ),
}
last = 0
samples = []


def record():
    global last
    if time.monotonic() - last >= 2:
        samples.append(sample())
        last = time.monotonic()


path, duration, graph = comfy.generate(job, lambda: None, record)
with Image.open(path) as image:
    image.load()
    assert image.size == (832, 1216)
target = ROOT / "Benchmarks" / "OAK_GPU_SMOKE.png"
path.replace(target)
write_json(target.with_suffix(".json"), dict(job, comfy_seconds=duration, graph=graph, samples=samples))
print("Image", target, "ComfyUI", duration, "s", flush=True)
