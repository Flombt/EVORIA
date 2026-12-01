# -*- coding: utf-8 -*-
import os, importlib.util

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    scripts = []
    for root, dirs, files in os.walk(ROOT_DIR):
        dirs.sort()
        for fn in sorted(files):
            if fn.startswith("creer_") and fn.endswith("_blend.py"):
                scripts.append(os.path.join(root, fn))
    total = len(scripts)
    print(f"=== EVORIA : Generation des {total} fichiers .blend (avec LOD0/LOD1/LOD2) ===")
    for i, sp in enumerate(scripts, 1):
        spec = importlib.util.spec_from_file_location(f"evoria_m_{i}", sp)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        print(f"[{i:02d}/{total:02d}] {mod.ASSET_NAME}.blend ...")
        mod.build_blend(folder_dir=os.path.dirname(sp), export_fbx_flag=True, generate_lods=True)
    print(f"TERMINE : {total} fichiers .blend et .fbx multi-LOD prets !")

if __name__ == "__main__":
    main()
