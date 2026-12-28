"""Compare encrypted senders on loopback with an optional 25 ms delay in each direction."""

import asyncio
import collections
import json
import os
import random
import statistics
import struct
import sys
from pathlib import Path

import uvloop
from delay import tunnel
from tools.bench.fake_mtproto import FakeMTProtoServer

from miniproto.config import TransportConfig
from miniproto.crypto.native import native_available
from miniproto.mtproto.codec import MsgsAck, Pong, RpcResult, decode_message_body

assert native_available()
os.chdir(Path(__file__).resolve().parent)
SIZE = 512 * 1024

part = random.Random(331).randbytes(SIZE)  # noqa: S311 - identical synthetic payload for every client
Path("part.bin").write_bytes(part)
data = struct.pack("<I", (SIZE << 8) | 254) + part
cases = {
    "state": (struct.pack("<I", 0xEDD4882A), struct.pack("<Iiiiii", 0xA56C2A3E, 111, 55, 1700000000, 3, 5)),
    "download": (
        struct.pack("<IIIqqIIqi", 0xBE5335BE, 0, 0xBAD07584, 100, 200, 0, 0, 0, SIZE),
        struct.pack("<IIi", 0x096A18D5, 0xAA963B05, 1700000000) + data,
    ),
    "upload": (struct.pack("<Iqi", 0xB304A621, 33, 0) + data, struct.pack("<I", 0x997275B5)),
}
for name, (query, expected) in cases.items():
    Path(name + ".query").write_bytes(query)
    Path(name + ".result").write_bytes(expected)

counter = collections.Counter()
by_id = {q[:4]: (name, q, r) for name, (q, r) in cases.items()}


def handler(msg):
    raw = bytes(msg.body)
    if raw[:4] in by_id:
        name, query, result = by_id[raw[:4]]
        assert raw == query
        counter[name] += 1
        return RpcResult(req_msg_id=msg.msg_id, result=result)
    if raw[:4] == bytes.fromhex("04bd21b9"):
        import time

        from miniproto.mtproto.codec import FutureSalt, FutureSalts

        now = int(time.time())
        return FutureSalts(
            msg.msg_id,
            now,
            tuple(FutureSalt(now - 1 + i * 1800, now + 1800 + i * 1800, msg.server_salt + i) for i in range(4)),
        )
    if not msg.seq_no % 2:
        from tools.bench.fake_mtproto import benchmark_service_reply

        return benchmark_service_reply(msg)
    if isinstance(decode_message_body(raw), MsgsAck):
        return None
    if raw[:4] == struct.pack("<I", 0xF3427B8C):
        return Pong(msg_id=msg.msg_id, ping_id=struct.unpack_from("<q", raw, 4)[0])
    raise ValueError(f"Unknown request {raw[:8].hex()}")


rust = {"auragram": "target/release/loop-client", "auragram_armv8": "target-armv8/release/loop-client"}
task, kind, rounds, *modes = sys.argv[1:]


async def trial(srv, mode, name, width, n, warmup):
    command = (
        [rust[mode]]
        if mode in rust
        else [
            sys.executable if mode == "miniproto" else str(Path.cwd().parent / "python/.venv/bin/python"),
            "typed.py",
            mode,
        ]
    )
    if mode == "mtcute":
        command = ["node", "../js/network.mjs"]
    if mode == "grammers":
        command = ["../netgram/target/release/bench-netgram"]
    before = counter[name]
    connections = srv.connections_accepted
    port = srv.endpoint.port
    proxy = None
    if task == "latency":
        proxy = await asyncio.start_server(lambda r, w: tunnel(r, w, srv.endpoint.port), "127.0.0.1", 0)
        port = proxy.sockets[0].getsockname()[1]
    proc = await asyncio.create_subprocess_exec(
        *command,
        *map(str, (port, name, width, n, warmup)),
        stdout=asyncio.subprocess.PIPE,
        stdin=asyncio.subprocess.PIPE,
    )
    assert proc.stdin is not None and proc.stdout is not None
    try:
        line = await asyncio.wait_for(proc.stdout.readline(), 12)
        elapsed, cpu = map(int, line.split())
        values = {
            "us_per_rpc": elapsed / (n * width * 1000),
            "cpu_us_per_rpc": cpu / (n * width * 1000),
            "rpcs_s": n * width * 1e9 / elapsed,
        }
        if name != "state":
            values["MiB_s"] = values["rpcs_s"] * SIZE / (1024 * 1024)
    except BaseException:
        if proc.returncode is None:
            proc.kill()
        raise
    finally:
        proc.stdin.close()
        if proxy:
            proxy.close()
        status = await asyncio.wait_for(proc.wait(), 10)
        if srv.errors:
            raise srv.errors[0]
    assert status == 0, status
    assert srv.connections_accepted - connections == 1
    assert counter[name] - before == width * (n + warmup), (counter, before)
    return values


async def main():
    if kind == "smoke":
        work = [("state", 1, 16, 2), ("state", 16, 4, 2), ("download", 1, 3, 1), ("upload", 1, 3, 1)]
        if task == "latency":
            work.extend([("download", 4, 2, 1), ("upload", 4, 2, 1)])
    elif task == "network":
        work = [("state", 1, 1500, 256), ("state", 16, 192, 24), ("download", 1, 96, 12), ("upload", 1, 96, 12)]
    else:
        work = [
            ("state", 1, 16, 3),
            ("state", 16, 15, 2),
            ("download", 1, 20, 3),
            ("download", 4, 18, 3),
            ("upload", 1, 20, 3),
            ("upload", 4, 18, 3),
        ]
    samples = collections.defaultdict(list)
    accepted = 0
    failed = []
    for iteration in range(int(rounds)):
        for name, width, count, warm in work:
            for i in range(len(modes)):
                mode = modes[(i + iteration) % len(modes)]
                if mode == "grammers" and width > 1:
                    continue
                key = f"{mode}_{name}_{width}"
                async with FakeMTProtoServer(
                    bytes(range(256)), TransportConfig(mode="tcp_intermediate"), handler
                ) as srv:
                    try:
                        values = await trial(srv, mode, name, width, count, warm)
                        print(json.dumps(dict(sample=iteration, key=key, n=count * width, **values)), flush=True)
                        samples[key].append(values)
                    except Exception as exc:
                        print(json.dumps({"sample": iteration, "key": key, "failed": str(exc)}), flush=True)
                        failed.append((key, iteration, str(exc)))
                    accepted += srv.connections_accepted
    for key, rows in samples.items():
        medians = {k: round(statistics.median(r[k] for r in rows), 3) for k in rows[0]}
        print(json.dumps(dict(median=key, **medians)), flush=True)
    print(json.dumps({"validated_requests": counter, "accepted": accepted, "errors": failed}), flush=True)

    if failed:
        raise SystemExit("Some samples failed. See the JSONL file.")


uvloop.run(main())
