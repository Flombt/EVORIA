import bpy
import json
import time
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reproduction import work_directory

records=[]
active=False
first=15


def tick(scene, _=None):
    if active and (not records or records[-1][1]!=scene.frame_current):
        records.append((time.monotonic(),scene.frame_current))


def finish():
    global active
    active=False
    elapsed=records[-1][0]-records[0][0] if len(records)>1 else 0.
    fps=(len(records)-1)/elapsed if elapsed>0 else 0.
    speed=(records[-1][1]-records[0][1])/elapsed if elapsed>0 else 0.
    info={'mesures':len(records),'images_par_seconde_observees':fps,'vitesse_de_timeline':speed}
    (work_directory() / 'viewport-v2.json').write_text(json.dumps(info))
    print(info,flush=True)
    bpy.ops.wm.quit_blender('EXEC_DEFAULT')
    return None


def play():
    global active
    win=bpy.context.window_manager.windows[0]
    window_view=next(a for a in win.screen.areas if a.type=='VIEW_3D')
    bpy.context.scene.frame_set(first)
    active=True
    bpy.app.handlers.frame_change_post.append(tick)
    with bpy.context.temp_override(window=win,area=window_view):
        bpy.ops.screen.animation_play()
    bpy.app.timers.register(finish,first_interval=3.1)
    return None


bpy.app.timers.register(play,first_interval=2.2)
