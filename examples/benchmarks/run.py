"""Reproduce the published client comparisons from a miniproto checkout."""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent
PROJECT = Path(os.environ.get("MINIPROTO_CHECKOUT", Path.cwd())).resolve()
# Keep separate clients, compilers and results outside the tracked example directory
KIT = PROJECT / ".tmp/benchmark-work" if SOURCE == PROJECT / "examples/benchmarks" else SOURCE
PY = sys.executable
RESULTS = KIT / "results"
NETWORK = ["miniproto", "pyroblack", "telethon", "auragram_armv8", "mtcute", "grammers"]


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


def setup(python_only):
    execute("uv", "pip", "install", "--target", KIT / "observer", "--python", PY, "psutil==7.2.2")
    for folder, packages in {
        "python": [
            "Telethon==1.46.0",
            "cryptg==0.6.1",
            "pyroblack==3.1.0",
            "TgCrypto-pyroblack==1.3.0",
            "uvloop==0.24.0",
        ],
        "kuri": ["Kurigram==2.2.28"],
        "netkuri": ["Kurigram==2.2.28", "TgCrypto-pyroblack==1.3.0", "uvloop==0.24.0"],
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "task",
        choices=[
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
        parser.error("Run from the root of a miniproto 0.3.0 checkout")
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    if args.python_only and args.task not in {"setup", "smoke", "replay", "events"}:
        parser.error("--python-only supports setup, smoke, events and replay")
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
    if args.task == "setup":
        setup(args.python_only)
        return
    if args.task == "live":
        if not args.live:
            parser.error("The live task requires --live")
        execute(PY, "live.py", "--live", output="live.json")
        return
    smoke = args.task == "smoke"
    full = args.task == "offline"
    if args.task == "report":
        execute(PY, "report.py")
        return
    if smoke or full or args.task == "replay":
        scope = ["miniproto", "telethon", "pyroblack", "kurigram"] if args.python_only else []
        execute(PY, "replay.py", *scope, "--jobs", str(args.jobs), *(["--smoke"] if smoke else []))
    if smoke or full or args.task == "events":
        execute(PY, "events_run.py", *(["pyroblack"] if args.stock_pyroblack else []), *(["--smoke"] if smoke else []))
    if smoke and args.python_only:
        return
    if smoke or full or args.task == "codecs":
        execute(PY, "compare.py", "1" if smoke else "11")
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
    if full:
        execute(PY, "report.py")


if __name__ == "__main__":
    main()
