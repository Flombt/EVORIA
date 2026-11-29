# -*- coding: utf-8 -*-
"""
EVORIA - Generateur automatique des 63 fichiers .blend (et .fbx)
Peut etre lance :
  1) En double-cliquant sur GENERER_LES_63_FICHIERS_BLEND_MAC.command (macOS)
  2) En ligne de commande : blender --background --python generer_tous_les_blend.py
  3) Depuis Blender -> onglet Scripting -> Open -> Run Script
"""
import os
import sys
import importlib.util

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    scripts = []
    for root, dirs, files in os.walk(ROOT_DIR):
        dirs.sort()
        for fn in sorted(files):
            if fn.startswith("creer_") and fn.endswith("_blend.py"):
                scripts.append(os.path.join(root, fn))

    total = len(scripts)
    print(f"=== EVORIA : Generation de {total} fichiers .blend natifs ===")
    for i, sp in enumerate(scripts, 1):
        folder = os.path.dirname(sp)
        spec = importlib.util.spec_from_file_location(f"evoria_mod_{i}", sp)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        print(f"[{i:02d}/{total:02d}] Creation de {mod.ASSET_NAME}.blend ...")
        mod.build_blend(folder_dir=folder, export_fbx=True)

    print("=============================================================")
    print(f"TERMINE ! Les {total} fichiers .blend sont prets dans leurs dossiers !")
    print("=============================================================")

if __name__ == "__main__":
    main()
