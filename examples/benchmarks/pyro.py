import json
import sys
import time
import timeit
from io import BytesIO
from resource import RUSAGE_SELF, getrusage

s = time.perf_counter_ns()
from pyrogram import raw  # noqa: E402 - include this import in the startup timer

probe = raw.functions.help.GetConfig().write()
ms = (time.perf_counter_ns() - s) / 1e6
mem = getrusage(RUSAGE_SELF).ru_maxrss / (1024**2 if sys.platform == "darwin" else 1024)
assert probe == bytes.fromhex("6b18f9c4")
history = raw.functions.messages.GetHistory(
    peer=raw.types.InputPeerChannel(channel_id=123, access_hash=456),
    offset_id=51,
    offset_date=0,
    add_offset=0,
    limit=100,
    max_id=0,
    min_id=0,
    hash=0,
)
part = raw.functions.upload.SaveFilePart(file_id=42, file_part=3, bytes=b"a" * 524288)
h = raw.types.FileHash(offset=0, limit=524288, hash=b"b" * 32).write()
d = raw.types.upload.CdnFile(bytes=b"c" * 524288).write()
reader = raw.core.TLObject
if "--verify" in sys.argv:
    sys.stdout.buffer.write(
        history.write() + part.write() + reader.read(BytesIO(h)).write() + reader.read(BytesIO(d)).write()
    )
else:
    a = []
    for op, n in zip(
        ["history.write()", "part.write()", "reader.read(BytesIO(h))", "reader.read(BytesIO(d))"],
        [100000, 2048, 100000, 2048],
        strict=True,
    ):
        t = timeit.Timer(op, globals=globals())
        t.timeit(n // 10)
        a.append(t.timeit(n) * 1e9 / n)
    print(json.dumps([*a, ms, mem]))
