"""Measure equivalent generated TL operations in fresh Python processes and a Rust binary."""

from __future__ import annotations

import argparse
import json
import sys
import time
import timeit
from typing import Any

_ITERATIONS = (100_000, 2048, 100_000, 2048)


def _fixtures(library: str) -> tuple[tuple[float, float], list[tuple[str, dict[str, Any]]], list[bytes]]:
    """Import one Python library, serialize its first request and prepare four matched operations.

    Args:
        library: Python implementation requested in this child process.

    Returns:
        First-call milliseconds and peak RSS in MiB, timing expressions with their globals and complete serialized results.
    """
    from resource import RUSAGE_SELF, getrusage

    started = time.perf_counter_ns()
    if library == "miniproto":
        from miniproto.raw import functions, types

        probe = functions.HelpGetConfig().serialize()
    else:
        from telethon.tl import functions as tele_functions
        from telethon.tl import types as tele_types

        probe = bytes(tele_functions.help.GetConfigRequest())
    cold = (time.perf_counter_ns() - started) / 1e6
    memory = getrusage(RUSAGE_SELF).ru_maxrss / (1024**2 if sys.platform == "darwin" else 1024)
    if probe != bytes.fromhex("6b18f9c4"):
        raise ValueError("Unexpected help.getConfig wire ID")

    size = 524_288
    if library == "miniproto":
        from miniproto.crypto.native import native_available

        if not native_available():
            raise RuntimeError("Build the release extension for the published comparison")
        history = functions.MessagesGetHistory(
            peer=types.InputPeerChannel(channel_id=123, access_hash=456),
            offset_id=51,
            offset_date=0,
            add_offset=0,
            limit=100,
            max_id=0,
            min_id=0,
            hash=0,
        )
        part = functions.UploadSaveFilePart(file_id=42, file_part=3, bytes=b"a" * size)
        digest = types.FileHash(offset=0, limit=size, hash=b"b" * 32).serialize()
        cdn = types.UploadCdnFile(bytes=b"c" * size).serialize()
        jobs = [
            ("request.serialize()", {"request": history}),
            ("request.serialize()", {"request": part}),
            ("reply.deserialize(payload)", {"reply": types.FileHash, "payload": digest}),
            ("reply.deserialize(payload)", {"reply": types.UploadCdnFile, "payload": cdn}),
        ]
        wire = [
            history.serialize(),
            part.serialize(),
            types.FileHash.deserialize(digest).serialize(),
            types.UploadCdnFile.deserialize(cdn).serialize(),
        ]
    else:
        from telethon.extensions import BinaryReader

        request = tele_functions.messages.GetHistoryRequest(
            tele_types.InputPeerChannel(123, 456), 51, None, 0, 100, 0, 0, 0
        )
        upload = tele_functions.upload.SaveFilePartRequest(42, 3, b"a" * size)
        digest = bytes(tele_types.FileHash(0, size, b"b" * 32))
        cdn = bytes(tele_types.upload.CdnFile(b"c" * size))
        jobs = [
            ("bytes(request)", {"request": request}),
            ("bytes(request)", {"request": upload}),
            ("reader(payload).tgread_object()", {"reader": BinaryReader, "payload": digest}),
            ("reader(payload).tgread_object()", {"reader": BinaryReader, "payload": cdn}),
        ]
        wire = [
            bytes(request),
            bytes(upload),
            bytes(BinaryReader(digest).tgread_object()),
            bytes(BinaryReader(cdn).tgread_object()),
        ]
    return (cold, memory), jobs, wire


def _child(library: str, verify: bool) -> None:
    """Write either the round-tripped bytes or timing data to the parent.

    Args:
        library: One of the Python client names.
        verify: Skip timing and output the complete fixture bytes.
    """
    (first, rss), jobs, wire = _fixtures(library)
    if verify:
        sys.stdout.buffer.write(b"".join(wire))
        return
    times = []
    for (expression, scope), count in zip(jobs, _ITERATIONS, strict=True):
        timer = timeit.Timer(expression, globals=scope)
        timer.timeit(count // 10)
        times.append(timer.timeit(count) * 1e9 / count)
    print(json.dumps([*times, first, rss]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=("miniproto", "telethon"), required=True)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    _child(args.client, args.verify)
