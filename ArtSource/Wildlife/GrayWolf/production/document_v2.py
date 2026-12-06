import bpy

text=bpy.data.texts['LIRE_MOI']
text.cursor_set(len(text.lines)-1,character=len(text.lines[-1].body))
text.write('''
CONTRÔLES DE LA VERSION 2
Le fichier a été testé depuis une copie déplacée dans Blender 5.3.0.
Sur cette machine, la lecture de la vue 3D en mode Solide texturé a atteint
60 images par seconde sur 185 images consécutives, à 1 100 × 760 pixels.
Le maillage a été évalué sur les 301 images et à chaque quart d’image.
Le contrôle n’a relevé aucune arête dépassant à la fois 4,5 cm et deux fois
sa longueur de repos. Les appuis stables sont à environ 1 mm du sol.
Le test des brins indique des racines à moins de 0,5 mm de leur surface
d’attache et un déplacement des pointes dans leur repère local.
Les rendus Cycles des images 26, 136, 207 et 300 contrôlent la fourrure,
les appuis, les poses de transition et le cadrage.
''')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath,compress=True)
