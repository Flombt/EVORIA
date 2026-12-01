"""Export just the two original fixture collections for the Unity review scene."""
from pathlib import Path
import sys
import bpy

dest=Path(sys.argv[sys.argv.index('--')+1])
scene=next(s for s in bpy.data.scenes if s.name.startswith('02'))
bpy.context.window.scene=scene
bpy.ops.object.select_all(action='DESELECT')
allowed=[o for c in scene.collection.children if c.name.startswith(('SUPPORTS_LAB','CONTEXTE')) for o in c.objects if o.type=='MESH']
for obj in allowed:
    obj.select_set(True)
bpy.context.view_layer.objects.active=allowed[0]
dest.parent.mkdir(parents=True,exist_ok=True)
bpy.ops.export_scene.fbx(filepath=str(dest),use_selection=True,object_types={'MESH'},
                         axis_forward='-Z',axis_up='Y',apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',
                         use_mesh_modifiers=True,bake_anim=False,path_mode='STRIP')
print('FIXTURE Fbx objects:',len(allowed))
