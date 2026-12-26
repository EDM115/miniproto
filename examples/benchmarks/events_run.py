"""Use the same server, schedule, fixture and checks as the original full client run."""

import asyncio
import json
import sys
import time
from itertools import groupby
from pathlib import Path

import psutil
import uvloop
from replay import schedule
from tools.bench.benchmark_delivery import _DeliveryServer

ROOT = Path(__file__).parent.resolve()
clock = time.perf_counter
small = "--smoke" in sys.argv
seconds, plan, digest = schedule(small)
data = [(t, b[4:]) for t, tag, b in plan if tag > 0]

bursts = [(t, [b for _, b in x]) for t, x in groupby(data, lambda item: item[0])]
count = len(data) * 10


async def run(client, delay, output):
    print("Starting", client, "pause", delay, flush=True)
    target = output / f"events-{client}-{delay}-{seconds}.json"
    exe = ROOT / ("netkuri" if client == "kurigram" else "python") / ".venv/bin/python"
    if client == "miniproto":
        exe = Path(sys.executable)
    stats = []
    sent = []
    server = _DeliveryServer(10000)
    async with server:
        server.prepare_history(50)
        proc = await asyncio.create_subprocess_exec(
            str(exe),
            str(ROOT / "events.py"),
            client,
            str(server.endpoint.port),
            str(delay),
            str(seconds),
            str(count),
            str(target),
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
        )
        assert proc.stdin is not None and proc.stdout is not None
        try:
            assert (await asyncio.wait_for(proc.stdout.readline(), 12)).strip() == b"READY"
            assert server.initialized
            watched = psutil.Process(proc.pid)
            start = clock() + 0.5
            proc.stdin.write(f"{start}\n".encode())
            await proc.stdin.drain()

            async def monitor():
                for i in range(4 * seconds + 1):
                    await asyncio.sleep(max(0, start + i * 0.25 - clock()))
                    cpu = watched.cpu_times()
                    stats.append([clock() - start, watched.memory_info().rss / 2**20, cpu.user + cpu.system])

            async def produce():
                for due, bodies in bursts:
                    if proc.returncode is not None:
                        raise RuntimeError("client exited")
                    await asyncio.sleep(max(0, start + due - clock()))
                    packets = b"".join(server.frame(b) for b in bodies)
                    now = clock() - start
                    assert server.writer is not None
                    server.writer.write(packets)
                    sent.extend([now] * (10 * len(bodies)))
                    await server.writer.drain()

            await asyncio.gather(monitor(), produce())
            print((await asyncio.wait_for(proc.stdout.read(), 25)).decode(), flush=True)
            assert await proc.wait() == 0
            assert (
                server.connections_accepted == 1 and not server.errors and server.history_requests == 10 + 4 * seconds
            )
            result = json.loads(target.read_text())
            result.update(sent=sent, history_requests=server.history_requests, connections=1, stats=stats)
            target.write_text(json.dumps(result))
        finally:
            if proc.returncode is None:
                proc.kill()
                await proc.wait()
            for err in server.errors[:2]:
                print(type(err).__name__, repr(err)[:160], file=sys.stderr)


async def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    parser.add_argument("clients", nargs="*", default=["miniproto", "telethon", "kurigram", "pyroblack-eager"])
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for delay in (0, 2):
        for client in args.clients:
            await run(client, delay, args.output)


uvloop.run(main())
