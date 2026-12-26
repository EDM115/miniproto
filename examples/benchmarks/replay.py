"""Play one timed stream through independent TL readers and serial handlers."""

import argparse
import asyncio
import hashlib
import json
import math
import statistics
import struct
import sys
import time
from pathlib import Path

import psutil
from tools.bench.benchmark_delivery import _DeliveryServer, _push

ROOT = Path(__file__).resolve().parent
PROGRAMS = {
    "miniproto": [sys.executable, "read.py", "miniproto"],
    "telethon": ["python/.venv/bin/python", "read.py", "telethon"],
    "pyroblack": ["python/.venv/bin/python", "read.py", "pyroblack"],
    "kurigram": ["kuri/.venv/bin/python", "read.py", "kurigram"],
    "mtcute": ["node", "js/read.mjs", "mtcute"],
    "mtkruto": ["node", "js/read.mjs", "mtkruto"],
    "teleproto": ["node", "js/read.mjs", "teleproto"],
    "grammers": ["grammers/target/release/replay-grammers"],
    "auragram": ["auragram/target/release/replay-auragram"],
    "gotd": ["gotd/replay"],
    "wtelegram": ["dotnet", "dotnet/bin/Release/net11.0/dotnet.dll", "--replay"],
}


def schedule(smoke):
    server = _DeliveryServer(10000)
    server.prepare_history(50)

    def frame(b):
        return struct.pack("<I", len(b)) + b

    pages = [frame(server.pages[i, 50]) for i in (51, 101)]
    duration = 4 if smoke else 120
    plan = []
    for second in range(duration):
        for j in range(4):
            plan.append((second + 0.1 + 0.25 * j, -(50 + 50 * (j % 2)), pages[j % 2]))
        rate = (0, 30, 200, 0)[second] if smoke else (30 if 10 <= second < 40 else 200 if 40 <= second < 70 else 0)
        for j in range(rate):
            plan.append((second + (j + 0.1) / rate, 1, None))
        if (smoke and second == 3) or (not smoke and 70 <= second < 100 and (second - 70) % 3 == 0):
            plan.extend([(second + 0.08, 1, None)] * 200)
    packets = []
    count = 0
    digest = hashlib.sha256()
    for due, tag, frame_data in sorted(plan, key=lambda x: x[0]):
        if tag > 0:
            frame_data = frame(_push(server.user, 10, count)[1])
            count += 1
            tag = 1 + count * 10
        assert frame_data is not None
        packets.append((due, tag, frame_data))
        digest.update(frame_data)
    assert count == (430 if smoke else 8900)
    return duration, packets, digest.hexdigest()


def aggregate(trace):
    sent, done, stats = trace["sent"], trace["done"], trace["stats"]
    result = {k: [] for k in ("cpu", "rss", "p95", "pending", "history")}
    n = trace["seconds"]
    from bisect import bisect_right

    pushes = [(s, r) for s, r, tag in zip(sent, done, trace["tags"], strict=True) if tag > 0]
    history = [(s, r) for s, r, tag in zip(sent, done, trace["tags"], strict=True) if tag < 0]
    ends = [r for s, r in pushes]
    bursts = []
    for sec in range(n):
        start, end = stats[4 * sec], stats[4 * (sec + 1)]
        result["cpu"].append(round(100 * (end[2] - start[2]) / (end[0] - start[0]), 2))
        result["rss"].append(round(end[1], 2))
        current = [(i, s, r) for i, (s, r) in enumerate(pushes) if sec <= s < sec + 1]
        lats = sorted((r - s) * 1000 for i, s, r in current)
        result["p95"].append(round(lats[math.ceil(0.95 * len(lats)) - 1], 3) if lats else None)
        result["pending"].append(max([10 * (i + 1 - bisect_right(ends, s)) for i, s, r in current] + [0]))
        result["history"].append(round(max([(r - s) * 1000 for s, r in history if sec <= s < sec + 1] + [0]), 3))
        if (n == 120 and 70 <= sec < 100 and (sec - 70) % 3 == 0) or (n == 4 and sec == 3):
            assert len(current) == 200
            bursts.append((current[-1][2] - current[0][1]) * 1000)
    return {
        "series": result,
        "bursts": [round(x, 3) for x in bursts],
        "median": round(statistics.median(bursts), 3),
        "cpu": round(statistics.mean(result["cpu"][40:70] or result["cpu"]), 2),
        "memory": round(max(x[1] for x in stats), 2),
        "initial": round(stats[0][1], 2),
        "final": round(stats[-1][1], 2),
    }


async def run(name, delay, config, output, stagger=0):
    await asyncio.sleep(stagger)
    duration, plan, sha = config
    proc = await asyncio.create_subprocess_exec(
        *PROGRAMS[name], str(delay), cwd=ROOT, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE
    )
    reader, writer = proc.stdout, proc.stdin
    assert reader is not None and writer is not None
    try:
        assert (await asyncio.wait_for(reader.readline(), 30)).strip() == b"0", name
        watched = psutil.Process(proc.pid)
        # Allow a complete burst to queue without delaying the next scheduled history page
        writer.transport.set_write_buffer_limits(high=1024**2)
        stats = []
        sent = []
        done = []
        tags = []
        drift = []
        start = time.perf_counter() + 0.35

        async def sample():
            for i in range(4 * duration + 1):
                await asyncio.sleep(max(0, start + i / 4 - time.perf_counter()))
                now = time.perf_counter() - start
                cpu = watched.cpu_times()
                stats.append([now, watched.memory_info().rss / (2**20), cpu.user + cpu.system])

        async def write():
            from itertools import groupby

            for due, group in groupby(plan, key=lambda e: e[0]):
                entries = list(group)
                block = b"".join(line[2] for line in entries)
                await asyncio.sleep(max(0, start + due - time.perf_counter()))
                when = time.perf_counter() - start
                sent.extend([when] * len(entries))
                tags.extend(x[1] for x in entries)
                drift.append(when - due)
                writer.write(block)
                await writer.drain()

        async def read():
            for _, expected, _ in plan:
                line = await reader.readline()
                done.append(time.perf_counter() - start)
                if line.strip() != str(expected).encode():
                    raise RuntimeError(
                        f"{name} expected {expected} after {len(done) - 1} acknowledgments, got {line!r}"
                    )

        await asyncio.wait_for(asyncio.gather(write(), read(), sample()), duration + 12)
        writer.close()
        assert await asyncio.wait_for(proc.wait(), 10) == 0
        assert not await reader.read()
        assert len(done) == len(sent) == len(tags) == len(plan)
        assert all(r >= s for s, r in zip(sent, done, strict=True))
        assert max(drift) < 0.09 and max(abs(row[0] - i / 4) for i, row in enumerate(stats)) < 0.09
        trace = {
            "client": name,
            "pause": delay,
            "seconds": duration,
            "sha256": sha,
            "sent": sent,
            "tags": tags,
            "done": done,
            "stats": stats,
            "schedule_error_ms": round(max(drift) * 1000, 3),
        }
        out = aggregate(trace)
        key = f"{name}-{delay}-{duration}"
        (output / (key + ".json")).write_text(json.dumps(trace) + "\n")
        (output / (key + "-summary.json")).write_text(json.dumps(out, indent=2) + "\n")
        print(
            key,
            {k: v for k, v in out.items() if k not in ("series", "bursts")},
            "jitter",
            trace["schedule_error_ms"],
            flush=True,
        )
    finally:
        if proc.returncode is None:
            proc.kill()
            await proc.wait()


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clients", nargs="*", default=list(PROGRAMS))
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--pause", type=int, nargs="+", default=[0, 2], choices=(0, 2))
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    config = schedule(args.smoke)
    print("Stream", config[2], flush=True)
    assert args.jobs > 0 and all(c in PROGRAMS for c in args.clients)
    for delay in args.pause:
        for i in range(0, len(args.clients), args.jobs):
            await asyncio.gather(
                *(run(c, delay, config, args.output, 0.67 * j) for j, c in enumerate(args.clients[i : i + args.jobs]))
            )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Disable Python optimization so validation runs")
    asyncio.run(main())
