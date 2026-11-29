"""Install or verify exact official weight files without another model cache."""

import argparse
import hashlib
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "App"))

from common import ROOT, config, timestamp


def install(spec, verify_only=False):
    target = ROOT / "Models" / spec["path"]
    target.parent.mkdir(parents=True, exist_ok=True)
    part = target.with_suffix(target.suffix + ".part")
    t0 = time.monotonic()
    downloaded = False
    if not target.is_file():
        if verify_only:
            raise FileNotFoundError(target)
        if not part.is_file() or part.stat().st_size != spec["bytes"]:
            subprocess.run(["curl.exe", "--location", "--fail", "--silent", "--show-error",
                            "--retry", "3", "--connect-timeout", "20", "--max-time", "1800",
                            "--continue-at", "-", "--output", str(part), spec["url"]], check=True)
        check_path = part
        downloaded = True
    else:
        check_path = target
    payload_s = time.monotonic() - t0
    with check_path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    size = check_path.stat().st_size
    if size != spec["bytes"] or digest != spec["sha256"]:
        raise ValueError(f"Taille ou SHA-256 inattendu pour {check_path}.")
    if downloaded:
        part.replace(target)
    line = (f"{timestamp()} OK {spec['path']} {size} octets "
            f"acquisition={payload_s:.1f}s vérification={time.monotonic() - t0 - payload_s:.1f}s sha256={digest}")
    with (ROOT / "Logs" / "downloads.log").open("a", encoding="utf-8") as stream:
        stream.write(line + "\n")
    print(line, flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", default="")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    weights = [spec for spec in config()["weights"] if args.only in spec["path"]]
    if not weights:
        parser.error("Aucun poids ne correspond au filtre.")
    for spec in weights:
        install(spec, args.verify)


if __name__ == "__main__":
    main()
