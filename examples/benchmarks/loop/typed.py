import asyncio
import collections
import logging
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import uvloop

mode, port_arg, name, width_arg, samples, warm = sys.argv[1:]
width, n, warmup, port = map(int, (width_arg, samples, warm, port_arg))
key = bytes(range(256))
salt = 0x1111222233334444
payload = Path("part.bin").read_bytes()
query = Path(name + ".query").read_bytes()


async def main():
    if mode == "miniproto":
        from miniproto.config import TransportConfig
        from miniproto.connection.sender import MTProtoSender
        from miniproto.connection.transport import ConnectionEndpoint
        from miniproto.mtproto.state import MTProtoState
        from miniproto.raw import functions, types

        sender = MTProtoSender(
            ConnectionEndpoint("127.0.0.1", port),
            TransportConfig(mode="tcp_intermediate"),
            MTProtoState(auth_key=key, server_salt=salt),
        )
        await sender.connect()
        close = sender.disconnect
        req = {
            "state": functions.UpdatesGetState,
            "upload": functions.UploadSaveFilePart,
            "download": functions.UploadGetFile,
        }[name].deserialize(query)
        assert req.serialize() == query

        async def invoke():
            r = await sender.request(req, request_timeout=8)
            assert isinstance(r, bytes | memoryview)
            if name == "state":
                return types.UpdatesState.deserialize(r)
            if name == "download":
                return types.UploadFile.deserialize(r)
            return types.BoolTrue.deserialize(r) is not None
    elif mode == "telethon":
        from telethon.crypto import AuthKey
        from telethon.network.connection.tcpintermediate import ConnectionTcpIntermediate
        from telethon.network.mtprotosender import MTProtoSender
        from telethon.tl import functions, types

        log = collections.defaultdict(lambda: logging.getLogger("test"))
        sender = MTProtoSender(AuthKey(key), loggers=log, retries=1, auto_reconnect=False)
        sender._state.salt = salt
        await sender.connect(ConnectionTcpIntermediate("127.0.0.1", port, 2, loggers=log))
        close = sender.disconnect
        req = {
            "state": functions.updates.GetStateRequest(),
            "upload": functions.upload.SaveFilePartRequest(33, 0, payload),
            "download": functions.upload.GetFileRequest(
                types.InputDocumentFileLocation(100, 200, b"", ""), offset=0, limit=len(payload)
            ),
        }[name]
        assert bytes(req) == query

        async def invoke():
            return await sender.send(req)
    else:
        from pyrogram import raw
        from pyrogram.connection.connection import Connection
        from pyrogram.connection.transport.tcp.tcp_intermediate import TCPIntermediate
        from pyrogram.session import Session

        client = SimpleNamespace(loop=asyncio.get_running_loop(), disconnect_handler=None)
        sender = Session(client, 2, key, False, is_media=True)
        close = sender.stop
        sender.salt = salt
        conn = Connection(
            2,
            False,
            False,
            None,
            media=True,
            loop=client.loop,
            protocol_factory=TCPIntermediate,
            server_address="127.0.0.1",
            port=port,
        )
        await conn.connect()
        sender.connection = conn
        sender.network_task = client.loop.create_task(sender.network_worker())
        sender.is_started.set()
        req = {
            "state": raw.functions.updates.GetState(),
            "upload": raw.functions.upload.SaveFilePart(file_id=33, file_part=0, bytes=payload),
            "download": raw.functions.upload.GetFile(
                location=raw.types.InputDocumentFileLocation(
                    id=100, access_hash=200, file_reference=b"", thumb_size=""
                ),
                offset=0,
                limit=len(payload),
            ),
        }[name]
        assert req.write() == query

        async def invoke():
            return await sender.send(req, timeout=8)

    async def worker(count):
        for _ in range(count):
            out = await invoke()
            if name == "state":
                assert (out.pts, out.qts, out.seq, out.unread_count) == (111, 55, 3, 5)
            elif name == "download":
                assert out.bytes == payload
            else:
                assert out is True

    async def batch(count):
        await asyncio.gather(*(worker(count) for _ in range(width)))

    try:
        await batch(warmup)
        cpu = time.process_time_ns()
        start = time.perf_counter_ns()
        await batch(n)
        print(time.perf_counter_ns() - start, time.process_time_ns() - cpu, flush=True)
    finally:
        await close()


uvloop.run(main())
