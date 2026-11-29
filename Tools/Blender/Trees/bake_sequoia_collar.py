"""Transfer the detailed giant sequoia collar to a uniquely unwrapped runtime sample."""

import argparse
from pathlib import Path
import sys

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import bake_collar


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--height", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--study", type=Path, required=True)
    parser.add_argument("--size", type=int, default=1024)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    source = bpy.data.objects["Sequoia_ContinuousWood"]
    sculpt = bake_collar.collar_copy(source, "Sequoia_Collar_Detailed", bpy.context.scene, -0.43, 3.38)
    subdivision = sculpt.modifiers.new("Tessellate bark relief before transfer", "SUBSURF")
    subdivision.subdivision_type = "SIMPLE"
    subdivision.levels = 1
    subdivision.render_levels = 1
    image = bpy.data.images.load(str(args.height.resolve()), check_existing=True)
    image.colorspace_settings.name = "Non-Color"
    texture = bpy.data.textures.new("Sequoia close-range bark heights", type="IMAGE")
    texture.image = image
    displacement = sculpt.modifiers.new("Authoring height in metres", "DISPLACE")
    displacement.texture = texture
    displacement.texture_coords = "UV"
    displacement.uv_layer = "SurfaceUV"
    displacement.strength = 0.018
    displacement.mid_level = 0.46
    bake_collar.COLLARS["sequoia"] = ("Sequoia", "Sequoia_LOD0_FusedWood", sculpt.name, 0.087, 0.19, 0.023)
    bake_collar.generate(Path(bpy.data.filepath).name, args.output, args.study, args.size, "sequoia")


if __name__ == "__main__":
    main()
