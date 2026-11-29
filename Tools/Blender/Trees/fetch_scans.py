"""Retrieve only the registered CC0 scans, with checksums from Poly Haven."""

import argparse
import hashlib
from pathlib import Path
import shutil
import urllib.request


FILES = (
    ("bark_color.jpg", "bark_brown_02", "diff", "4k", "6661ce5ba6acc2071f99d28b9bb8f1d6"),
    ("bark_normal.png", "bark_brown_02", "nor_gl", "2k", "24bbfca9cae988a4a753cb42123cab3f"),
    ("bark_arm.png", "bark_brown_02", "arm", "2k", "b56615d5f886b6fcc8fefc44d7994e45"),
    ("bark_height.png", "bark_brown_02", "disp", "2k", "8bc0ca06214c073060c7bafee313214d"),
    ("ground_color.jpg", "mud_forest", "diff", "2k", "e78c6eae192daae3d00a677a588d1739"),
    ("ground_normal.png", "mud_forest", "nor_gl", "1k", "759f50724c382c6313187e09d8893f29"),
    ("ground_arm.png", "mud_forest", "arm", "1k", "960df748c0b0e5f414cfa536dfa73fb3"),
)


def checksum(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "md5").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    for name, asset, kind, size, digest in FILES:
        target = args.directory / name
        if target.exists() and checksum(target) == digest:
            print(f"Verified {target}")
            continue
        extension = target.suffix.lstrip(".")
        url = f"https://dl.polyhaven.org/file/ph-assets/Textures/{extension}/{size}/{asset}/{asset}_{kind}_{size}.{extension}"
        scratch = target.with_suffix(".tmp")
        try:
            with urllib.request.urlopen(url, timeout=60) as source, scratch.open("wb") as stream:
                shutil.copyfileobj(source, stream)
            if checksum(scratch) != digest:
                raise ValueError(f"Checksum mismatch for {url}")
            scratch.replace(target)
            print(f"Downloaded {target}")
        finally:
            scratch.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
