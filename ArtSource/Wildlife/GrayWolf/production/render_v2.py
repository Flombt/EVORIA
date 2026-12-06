from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reproduction import work_directory

import bpy, os
from mathutils import Vector

scene=bpy.context.scene
scene.render.resolution_percentage=int(os.environ.get('WOLF_RES','52'))
scene.cycles.samples=int(os.environ.get('WOLF_SAMPLES','15'))
scene.render.image_settings.file_format='PNG'
if hasattr(scene.render,'use_motion_blur'):
    scene.render.use_motion_blur=os.environ.get('WOLF_BLUR','0')=='1'
frames=os.environ.get('WOLF_FRAMES','14,26,72,137').split(',')
for source in frames:
    if source=='tete':
        scene.frame_set(26)
        camera=scene.camera
        camera.animation_data_clear()
        camera.location=(.69,-1.815,1.08)
        point=Vector((.025,-1.031,.754))
        camera.rotation_euler=(point-camera.location).to_track_quat('-Z','Y').to_euler()
        camera.data.lens=64
    else:
        scene.frame_set(int(source))
    scene.render.filepath=str(work_directory() / f'v2_{source}.png')
    bpy.ops.render.render(write_still=True)
