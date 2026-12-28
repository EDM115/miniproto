"""Reproduce the published client comparisons from a miniproto checkout."""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path

SOURCE = Path(__file__).resolve().parent
PROJECT = Path(os.environ.get("MINIPROTO_CHECKOUT", Path.cwd())).resolve()
# Keep separate clients, compilers and results outside the tracked example directory
KIT = PROJECT / ".tmp/benchmark-work" if SOURCE == PROJECT / "examples/benchmarks" else SOURCE
PY = sys.executable
RESULTS = KIT / "results"
NETWORK = ["miniproto", "pyroblack", "telethon", "auragram_armv8", "mtcute", "grammers"]
NETWORK_CLIENTS = [name.removesuffix("_armv8") for name in NETWORK]
PYTHON_CLIENTS = ["miniproto", "telethon", "pyroblack", "kurigram"]


def execute(*command, cwd=KIT, output=None, extra=None):
    env = os.environ.copy()
    # Do not expose Telegram credentials to the offline child processes
    if "live.py" not in command:
        for key in list(env):
            if key.startswith("MINIPROTO_"):
                env.pop(key)
    env.update(PROJECT=str(PROJECT), PYTHONPATH=os.pathsep.join(map(str, [PROJECT, KIT / "observer"])))
    if extra:
        env.update(extra)
    print("+", " ".join(str(x) for x in command), flush=True)
    if output:
        with (RESULTS / output).open("w") as log:
            subprocess.run(command, env=env, cwd=cwd, check=True, stdout=log)  # noqa: S603 - fixed task commands
    else:
        subprocess.run(command, env=env, cwd=cwd, check=True)  # noqa: S603 - fixed task commands


def client_versions(source: Path, project: Path) -> dict[str, str]:
    """Read the exact client pins used by each adapter, including shared dependencies"""
    versions = json.loads((source / "versions.json").read_text())
    versions["miniproto"] = tomllib.loads((project / "pyproject.toml").read_text())["project"]["version"]
    for client, folders in (("auragram", ("auragram", "loop")), ("grammers", ("grammers", "netgram"))):
        pins = set()
        for folder in folders:
            deps = tomllib.loads((source / folder / "Cargo.toml").read_text())["dependencies"]
            pins.update(pin for name, pin in deps.items() if name == client or name.startswith(client + "-"))
        if len(pins) != 1 or not next(iter(pins)).startswith("="):
            raise ValueError(f"Pin {client} to the same exact release in both {folders} manifests")
        versions[client] = pins.pop()[1:]
    js = json.loads((source / "js/package.json").read_text())["dependencies"]
    if len({js[name] for name in ("@mtcute/core", "@mtcute/node", "@mtcute/tl-runtime")}) != 1:
        raise ValueError("Pin all three mtcute packages to the same release")
    versions.update(mtcute=js["@mtcute/node"], mtkruto=js["@mtkruto/node"], teleproto=js["teleproto"])
    module = (source / "gotd/go.mod").read_text()
    gotd = re.search(r"^\s*(?:require\s+)?github\.com/gotd/td\s+v(\S+)", module, re.MULTILINE)
    if not gotd:
        raise ValueError("Missing github.com/gotd/td requirement")
    versions["gotd"] = gotd[1]
    csproj = ET.parse(source / "dotnet/dotnet.csproj")  # noqa: S314 - local project manifest
    package = csproj.find(".//PackageReference[@Include='WTelegramClient']")
    if package is None:
        raise ValueError("Missing WTelegramClient package reference")
    versions["wtelegram"] = package.attrib["Version"]
    return versions


def setup(python_only, versions):
    execute("uv", "pip", "install", "--target", KIT / "observer", "--python", PY, "psutil==7.2.2")
    for folder, packages in {
        "python": [
            f"Telethon=={versions['telethon']}",
            "cryptg==0.6.1",
            f"pyroblack=={versions['pyroblack']}",
            "TgCrypto-pyroblack==1.3.0",
            "uvloop==0.24.0",
        ],
        "kuri": [f"Kurigram=={versions['kurigram']}"],
        "netkuri": [f"Kurigram=={versions['kurigram']}", "TgCrypto-pyroblack==1.3.0", "uvloop==0.24.0"],
    }.items():
        venv = KIT / folder / ".venv"
        if not (venv / "bin/python").is_file():
            execute("uv", "venv", "--no-project", "--python", PY, venv)
        execute("uv", "pip", "install", "--python", venv / "bin/python", *packages)
    if python_only:
        return
    execute("npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund", cwd=KIT / "js")
    for name in ("grammers", "auragram", "loop", "netgram"):
        flags = {}
        if name == "loop":
            flags["CARGO_TARGET_DIR"] = str(KIT / name / "target-armv8")
            if platform.machine().lower() in {"aarch64", "arm64"}:
                flags["RUSTFLAGS"] = "--cfg aes_armv8"
        else:
            flags["CARGO_TARGET_DIR"] = str(KIT / name / "target")
        execute("cargo", "build", "--locked", "--release", "--bins", cwd=KIT / name, extra=flags)
    execute("go", "build", "-o", "bench", "./main.go", cwd=KIT / "gotd")
    execute("go", "build", "-o", "replay", "./cmd/replay", cwd=KIT / "gotd")
    execute("dotnet", "build", "-c", "Release", cwd=KIT / "dotnet")


def record_versions(task, versions, clients):
    """Keep only the versions that produced the current samples for each workload"""
    path = RESULTS / "versions.json"
    measured = json.loads(path.read_text()) if path.exists() else {}
    measured.setdefault(task, {}).update({name: versions[name] for name in clients})
    path.write_text(json.dumps(measured, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "task",
        choices=[
            "versions",
            "setup",
            "smoke",
            "replay",
            "events",
            "codecs",
            "storage",
            "network",
            "latency",
            "offline",
            "live",
            "report",
        ],
    )
    parser.add_argument(
        "--python-only", action="store_true", help="Install or use Python clients only for setup, smoke or replay"
    )
    parser.add_argument("--live", action="store_true", help="Allow the explicit live task to contact Telegram")
    parser.add_argument("--jobs", default=1, type=int, help="Number of replay clients to run side by side")
    parser.add_argument(
        "--stock-pyroblack",
        action="store_true",
        help="Run the events task with only the default PyroBlack cache writer",
    )
    args = parser.parse_args()
    if args.stock_pyroblack and args.task != "events":
        parser.error("--stock-pyroblack requires events")
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        parser.error("Use a Python interpreter with assertions enabled")
    if not (PROJECT / "tools/bench/benchmark_delivery.py").is_file():
        parser.error("Run from the root of a miniproto checkout")
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    if args.python_only and args.task not in {"setup", "smoke", "replay", "events"}:
        parser.error("--python-only supports setup, smoke, events and replay")
    manifest = SOURCE / "versions.json"
    try:
        versions = client_versions(SOURCE, PROJECT)
    except ValueError as exc:
        parser.error(str(exc))
    if args.task == "versions":
        manifest.write_text(json.dumps(versions, indent=2) + "\n")
        print(manifest.read_text(), end="")
        return
    if versions != json.loads(manifest.read_text()):
        parser.error("Client pins changed. Run the versions task before setup.")
    if KIT != SOURCE:
        for name in json.loads((SOURCE / "files.json").read_text()):
            path = Path(name)
            if path.is_absolute() or ".." in path.parts:
                parser.error("Invalid source path in files.json")
            target = KIT / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / path, target)
    RESULTS.mkdir(exist_ok=True)
    print(f"Benchmark directory: {KIT}", flush=True)
    installed = KIT / "installed.json"
    pins = json.loads(installed.read_text()) if installed.exists() else {}
    if args.task == "setup":
        setup(args.python_only, versions)
        pins.update({name: versions[name] for name in PYTHON_CLIENTS} if args.python_only else versions)
        installed.write_text(json.dumps(pins, indent=2) + "\n")
        return
    if args.task == "live":
        if not args.live:
            parser.error("The live task requires --live")
        execute(PY, "live.py", "--live", output="live.json")
        record_versions("live", versions, ["miniproto"])
        return
    smoke = args.task == "smoke"
    full = args.task == "offline"
    if args.task == "report":
        execute(PY, "report.py")
        return
    clients = PYTHON_CLIENTS if args.python_only or args.task == "events" else versions
    if args.task in {"network", "latency"}:
        clients = NETWORK_CLIENTS
    if args.task != "storage" and any(pins.get(name) != versions[name] for name in clients):
        parser.error("Run setup for the selected client versions first.")
    if smoke or full or args.task == "replay":
        scope = PYTHON_CLIENTS if args.python_only else []
        execute(PY, "replay.py", *scope, "--jobs", str(args.jobs), *(["--smoke"] if smoke else []))
        if not smoke:
            record_versions("replay", versions, clients)
    if smoke or full or args.task == "events":
        execute(PY, "events_run.py", *(["pyroblack"] if args.stock_pyroblack else []), *(["--smoke"] if smoke else []))
        if not smoke and not args.stock_pyroblack:
            record_versions("events", versions, PYTHON_CLIENTS)
    if smoke and args.python_only:
        return
    if smoke or full or args.task == "codecs":
        execute(PY, "compare.py", "1" if smoke else "11")
        if not smoke:
            record_versions("codecs", versions, versions)
    for task in ("network", "latency"):
        if smoke or full or args.task == task:
            execute(
                PY,
                "loop/benchmark.py",
                task,
                "smoke" if smoke else "rpc",
                "1" if smoke else "6",
                *NETWORK,
                output=task + ("-smoke" if smoke else "") + ".jsonl",
            )
            if not smoke:
                record_versions(task, versions, NETWORK_CLIENTS)
    if args.task == "storage" or full:
        for n in (100, 10000):
            execute(
                PY,
                "-m",
                "tools.bench.benchmark_session_storage",
                "--mode",
                "full",
                "--peers",
                str(n),
                "--runs",
                "11",
                "--no-memory",
                "--json",
                RESULTS / f"storage-{n}.json",
                cwd=PROJECT,
            )
        record_versions("storage", versions, ["miniproto"])
    if full:
        execute(PY, "report.py")


if __name__ == "__main__":
    main()
