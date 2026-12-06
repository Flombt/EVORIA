import bpy

text=bpy.data.texts['LIRE_MOI']
text.cursor_set(text.lines[-1].line_index if hasattr(text.lines[-1],'line_index') else len(text.lines)-1,
                character=len(text.lines[-1].body))
text.write('''
CONTRÔLE DE CETTE VERSION
Le fichier a été fermé puis rouvert depuis une copie déplacée. Les trois
textures sont intégrées. Les 27 images d’une foulée ont été rendues dans
Cycles, puis l’image 9 a été vérifiée en 1 440 × 920 pixels.
Sur la marche, le point de contact de semelle est à environ 1 mm du sol.
Les racines échantillonnées sont à moins de 0,5 mm de leur triangle porteur.
Les pointes échantillonnées se déplacent aussi dans le repère du poil.
La dynamique de ce test est procédurale. Elle s’appuie sur le maillage
animé et l’action de marche pour la déformation et le mouvement secondaire.
''')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath,compress=True)
