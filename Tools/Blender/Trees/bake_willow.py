"""Bake the carved and displaced Salix alba collar onto its runtime mesh."""

import argparse
from pathlib import Path
import sys

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bake_collar import COLLARS, generate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--study", type=Path, required=True)
    parser.add_argument("--size", type=int, default=1024)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    COLLARS["willow"] = ("Willow", "WillowWood_LOD0", "WillowBarkSculpt_High", 0.046, 0.105)
    generate(Path(bpy.data.filepath), args.output, args.study, args.size, "willow")


if __name__ == "__main__":
    main()
