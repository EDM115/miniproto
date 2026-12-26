import json
import statistics
import subprocess
import sys
import time
from pathlib import Path

py = Path(sys.executable)
cmds = {
    "miniproto": [str(py), "codec.py", "--client", "miniproto"],
    "telethon": ["python/.venv/bin/python", "codec.py", "--client", "telethon"],
    "pyroblack": ["python/.venv/bin/python", "pyro.py"],
    "kurigram": ["kuri/.venv/bin/python", "pyro.py"],
    "grammers": ["grammers/target/release/miniproto-bench-grammers"],
    "auragram": ["auragram/target/release/bench-auragram"],
    "gotd": ["gotd/bench"],
    "wtelegram": ["dotnet", "dotnet/bin/Release/net11.0/dotnet.dll"],
    **{i: ["node", "js/probe.mjs", i] for i in ("mtcute", "mtkruto", "teleproto")},
}
expected = subprocess.check_output([*cmds["miniproto"], "--verify"])  # noqa: S603 - fixed commands in cmds
Path("fixtures.bin").write_bytes(expected)
assert len(expected) == 1048712
for name, cmd in cmds.items():
    p = subprocess.run([*cmd, "--verify"], capture_output=True, timeout=45, check=True)  # noqa: S603 - fixed commands in cmds
    print(name, p.returncode, len(p.stdout), p.stdout == expected, p.stderr.decode(errors="replace")[:231], flush=True)
    if p.stdout != expected:
        print(
            "mismatch",
            next(((j, x, y) for j, (x, y) in enumerate(zip(expected, p.stdout, strict=False)) if x != y), None),
            flush=True,
        )
        if "--check" not in sys.argv:
            sys.exit(1)
if "--check" in sys.argv:
    sys.exit(0)
n = int(sys.argv[1])
names = list(cmds)
samples = {name: [] for name in names}
for turn in range(n):
    t = time.time()
    for name in names[turn % len(names) :] + names[: turn % len(names)]:
        p = subprocess.run(cmds[name], capture_output=True, check=True, timeout=55)  # noqa: S603 - fixed commands in cmds
        row = json.loads(p.stdout)
        assert len(row) in (4, 6) and all(0 < a < 1e10 for a in row)
        samples[name].append(row)
        Path("results/multi-run.json" if n != 1 else "results/multi-smoke.json").write_text(
            json.dumps(samples, indent=2)
        )
    print(turn, round(time.time() - t, 1), flush=True)
for k, v in samples.items():
    print(k, *[round(statistics.median(col), 3) for col in zip(*v, strict=True)])
