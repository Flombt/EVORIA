from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reproduction import work_directory

import bpy

scene = bpy.context.scene
groom = [obj for obj in scene.objects if obj.type == 'CURVES' and not obj.hide_render]
assert len(groom) == 3
assert sum(len(obj.data.curves) for obj in groom) == 290_050
assert all(im.packed_file for im in bpy.data.images if im.source == 'FILE')
scene.frame_set(26)
scene.render.engine = 'CYCLES'
scene.cycles.samples = 64
scene.cycles.adaptive_threshold = 0.015
scene.cycles.use_denoising = True
scene.render.use_motion_blur = False
scene.render.resolution_x = 1920
scene.render.resolution_y = 1228
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.render.image_settings.color_depth = '8'
scene.render.filepath = str(work_directory() / 'wolf-gray-yellowstone-render.png')
print('Pelage au rendu :', [(o.name, len(o.data.curves)) for o in groom], flush=True)
bpy.ops.render.render(write_still=True)
