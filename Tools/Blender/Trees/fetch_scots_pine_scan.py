"""Fetch and verify the registered 2K Poly Haven Pine Bark scan (CC0)."""

import argparse
import hashlib
from pathlib import Path
import tempfile
from urllib.request import Request, urlopen


SHA256 = {
    "arm": "34b678403ce3d069d590c407b2bef54ab5b0da1a55a8a7b64f420861b3986e2b",
    "diff": "741f333ab9f8a0996d8a53905b5ac792fab77d7ccb8cac5fbaed8c99b9f6abd5",
    "disp": "066b021e6192eb49019bde474bf55323d7f0f13706f32c308d96ac1dbcba7c3c",
    "nor_gl": "e91d024441a698523472ef2001be2eade2f73005d798466c7acd3ec5d585667f",
}
BASE = "https://dl.polyhaven.org/file/ph-assets/Textures/jpg/2k/pine_bark/"


def checksum(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    location = parser.parse_args().directory.resolve()
    location.mkdir(parents=True, exist_ok=True)
    for channel, expected in SHA256.items():
        target = location / f"pine_bark_{channel}_2k.jpg"
        if target.is_file() and checksum(target) == expected:
            print(f"Verified {target}")
            continue
        if target.exists():
            raise ValueError(f"Existing scan has changed: {target}")
        with tempfile.TemporaryDirectory(prefix="pine-scan-", dir=location) as temporary:
            scratch = Path(temporary) / target.name
            request = Request(BASE + target.name, headers={"User-Agent": "Evoria-Asset-Pipeline/1.0"})
            with urlopen(request, timeout=60) as response:
                scratch.write_bytes(response.read())
            if checksum(scratch) != expected:
                raise ValueError(f"Unexpected data for {target.name}")
            scratch.rename(target)
        print(f"Fetched and verified {target}")


if __name__ == "__main__":
    main()
