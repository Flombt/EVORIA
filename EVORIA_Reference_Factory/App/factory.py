"""CLI used by the Windows launchers."""

import argparse
import json
import logging
import os
import sys
import time
import webbrowser
from pathlib import Path

from catalog import import_profiles
from comfy import detached
from common import ROOT, LocalError, config, http
from storage import Store, night_plan, rebalance_night

PORT = config()["dashboard_port"]
URL = f"http://127.0.0.1:{PORT}"


def api(route, data=None, timeout=10):
    return http(PORT, route, data, timeout)


def health():
    try:
        response = api("/api/health", timeout=1)
    except LocalError:
        return None
    if response.get("app") != "evoria-reference-factory":
        raise RuntimeError(f"Le port {PORT} est déjà occupé par une autre application.")
    return response


def boot():
    ready = health()
    if ready is not None:
        return ready
    child = detached([sys.executable, "-u", str(Path(__file__).resolve()), "serve"],
                     ROOT / "Logs" / "factory.log")
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        ready = health()
        if ready is not None:
            return ready
        if child.poll() is not None:
            break
        time.sleep(0.4)
    raise RuntimeError("Interface locale indisponible. Consulter Logs/factory.log.")


def control(action, campaign="night", confirm=False):
    result = api("/api/control", {"action": action, "campaign": campaign, "confirm_night": confirm}, timeout=30)
    print(json.dumps(result, ensure_ascii=False))
    return result


def overview():
    print(json.dumps(api("/api/snapshot"), ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(prog="EVORIA Reference Factory")
    parser.add_argument("command", choices=("serve", "open", "gallery", "night", "pause", "resume",
                                             "stop", "benchmark", "export", "status", "plan-night", "rebalance-night", "import"))
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--campaign")
    parser.add_argument("--project", type=Path)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    cmd = args.command
    if cmd == "serve":
        from dashboard import serve
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
        serve()
        return
    if cmd == "import":
        if args.project is None:
            parser.error("--project est requis pour l’import botanique.")
        profiles = import_profiles(args.project.resolve(), args.archive)
        print(f"{len(profiles)} profils importés dans {ROOT / 'Species'}.")
        return
    if cmd == "plan-night":
        print(night_plan(Store(), config(), args.refresh))
        return
    if cmd == "rebalance-night":
        print(json.dumps(rebalance_night(Store(), config()), ensure_ascii=False))
        return
    if cmd in {"pause", "stop"} and not health():
        print("La Factory est arrêtée.")
        return
    boot()
    if cmd in {"open", "gallery"}:
        webbrowser.open(URL + ("/#galerie" if cmd == "gallery" else "/"))
        print(URL)
    elif cmd == "night":
        cfg = config()
        store = Store()
        plan, count = night_plan(store, cfg)
        from worker import preflight, validated_limits
        limits = validated_limits(cfg)
        preflight(store, cfg, plan, limits)
        pending = Store().totals(plan)["remaining"]
        print(f"NIGHT_PRODUCTION · {pending}/{count} tâches restantes")
        mode = ("En continu jusqu’à la fin de la file" if limits["continuous"] else
                f"{limits['hours']:g} h · {limits['max_images']} images")
        print(f"{mode} · {limits['max_gib']:g} Gio · secteur requis")
        if args.yes or input("Démarrer NIGHT_PRODUCTION ? [o/N] ").strip().lower() in {"o", "oui"}:
            control("start", plan, confirm=True)
        else:
            print("La file est prête.")
    elif cmd == "pause":
        control("pause")
    elif cmd == "resume":
        snapshot = api("/api/snapshot")
        remaining = {row["id"] for row in snapshot["campaigns"] if row["remaining"]}
        sid = next((row for row in api("/api/sessions") if row["campaign"] in remaining), None)
        campaign = args.campaign or (sid["campaign"] if sid else "night")
        if campaign != "night" or args.yes or input("Reprendre NIGHT_PRODUCTION ? [o/N] ").strip().lower() in {"o", "oui"}:
            control("resume", campaign, confirm=campaign == "night")
    elif cmd == "stop":
        control("shutdown")
        print("Arrêt demandé. Les services se ferment après l’image en cours.")
    elif cmd == "benchmark":
        result = api("/api/benchmark", {}, timeout=40)
        print(f"Benchmark lancé · {result['count']} images · {result['session']}")
        webbrowser.open(URL + "/#performances")
    elif cmd == "export":
        result = api("/api/export", {}, timeout=180)
        print(result["path"])
        os.startfile(result["path"])
    elif cmd == "status":
        overview()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"EVORIA · {exc}", file=sys.stderr)
        sys.exit(1)
